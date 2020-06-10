from redbaron import RedBaron
import py
import os
import sys
import pickle

__all__ = [
    "flipside_instrument_function"
]


def _add_if_statement_ending_declaration(block, conditionaloperation_name):
    block.insert_after(f"{conditionaloperation_name}(self, end=True)")

    # The insert_after above should do the trick, but due to a bug in RedBaron's indentation logic,
    # the ending CO statement will show up one indentation level up from where it should if the
    # if statement is the last statement in an indented block (UNLESS the if statement is the last
    # statement in the indented block of the function definition itself)
    just_inserted_atomtrailers_node = block.parent.value[block.parent.value.index(block) + 1]
    extra_indentation = len(block.indentation) - len(just_inserted_atomtrailers_node.indentation)
    just_inserted_atomtrailers_node.increase_indentation(extra_indentation)


def _replace_if_test_condition_with_conditional_operations(ifblock, conditionaloperation_name):
    conditional_blocks = ifblock.value
    for i in range(len(conditional_blocks)):
        block = conditional_blocks[i]
        if block.type == "else":
            continue
        is_final_block = i == len(conditional_blocks) - 1
        if is_final_block:
            continuation = "None"
        else:
            next_block = conditional_blocks[i + 1]
            continuation = f"\"{next_block.type}\""

        # Make the new testing node, and replace the AEPOIJZXVIOJ_REPLACEME with the user-specified test
        new_testnode = RedBaron(
            f"{conditionaloperation_name}(self, AEPOIJZXVIOJ_REPLACEME, optype=\"{block.type}\", continuation={continuation})")
        new_testnode = new_testnode[0]
        new_testnode_call_node = new_testnode.value[1]
        new_testnode_second_call_argument_node = new_testnode_call_node.value[1]
        assert new_testnode_second_call_argument_node.value.value == "AEPOIJZXVIOJ_REPLACEME"
        new_testnode_second_call_argument_node.value = block.test

        # block.test.replace(new_testnode)
        block.test = new_testnode.dumps()


def _instrument_all_if_statements(func_red, conditionaloperation_name="ConditionalOperation"):
    ifs = func_red.findAll("ifelseblock")
    for ifblock in ifs:
        _replace_if_test_condition_with_conditional_operations(ifblock, conditionaloperation_name)
        _add_if_statement_ending_declaration(ifblock, conditionaloperation_name)

    # We also need to add ending declarations after all for or while loops that have else statements
    for forblock in func_red.findAll("for"):
        if getattr(forblock, "else") is not None:
            _add_if_statement_ending_declaration(forblock, conditionaloperation_name)
    for whileblock in func_red.findAll("while"):
        if getattr(whileblock, "else") is not None:
            _add_if_statement_ending_declaration(whileblock, conditionaloperation_name)


def _replace_all_local_variables_with_state_variables(func_red, statevar_name="_statevardict"):
    # This will hold a mapping of original local variable names to modified local variable names.
    changed_varnames = {}

    selfvarname, *vars_declared_in_arguments = [argument.target.value for argument in func_red[0].arguments]

    # We need to account for state for these argument variables too, because they are locally scoped variables
    for varname in vars_declared_in_arguments:
        changed_varnames[varname] = f"{selfvarname}.{statevar_name}[\"{varname}\"]"

    # Enumerates all AssignmentNode objects that are not of type AtomtrailersNode (to avoid assignments where the
    # LHS is already of the form "a[b] = ..." or "a.b = ..."), then adds the local variable names to changed_varnames.
    all_localvar_assignments = func_red.findAll(
        identifier="assignment",
        target=lambda target: target.type != "atomtrailers")
    for localvar_assignment in all_localvar_assignments:
        localvarname = localvar_assignment.target.value
        if localvarname == selfvarname:
            raise Exception(f"Assigning values to the instance-bound local variable {selfvarname} is disallowed.")
        if localvarname not in changed_varnames:
            newvarname = f"{selfvarname}.{statevar_name}[\"{localvarname}\"]"
            changed_varnames[localvarname] = newvarname

    # Enumerates all variables that are assigned to as the iteration variable in a for loop (e.g. "i" in "for i in l")
    all_forloops = func_red.findAll(identifier="for")
    all_forloop_namenodes = []
    for fornode in all_forloops:
        iterator = fornode.iterator
        if iterator.type == "tuple":
            all_forloop_namenodes.extend(iterator.value)
        else:
            all_forloop_namenodes.append(iterator)
    for namenode in all_forloop_namenodes:
        localvarname = namenode.value
        if localvarname not in changed_varnames:
            newvarname = f"{selfvarname}.{statevar_name}[\"{localvarname}\"]"
            changed_varnames[localvarname] = newvarname

    # enumerate all NameNode objects that reference one of the to-be-rewritten local variables, and add them to
    # changed_varnames. we do this findAll on func_red[0].value because we don't want the NameNode objects in
    # the arguments attribute of the DefNode.
    all_localvar_references = func_red[0].value.findAll(
        identifier="name",
        value=lambda value: value in changed_varnames.keys())
    for localvar_reference in all_localvar_references:
        localvar_reference.value = changed_varnames[localvar_reference.value]

    # this makes it so that the function adds all function arguments to the state variable dict before it does
    # anything else. we do this last so that the reference updating doesn't update the references on the RHS of
    # these assignments.
    for varname in reversed(vars_declared_in_arguments):
        newline_red = RedBaron(f"{changed_varnames[varname]} = {varname}")
        func_red[0].value.insert(0, newline_red)


def _instrument_all_loops(red, conditionaloperation_name="ConditionalOperation"):
    all_else_loops = []
    forloops = red.findAll("for")
    for loop in forloops:
        continuation = None if getattr(loop, "else") is None else "\"else\""
        if continuation:
            all_else_loops.append(loop)
        loop.target = f"{conditionaloperation_name}(self, {loop.target.dumps()}, optype=\"for\", continuation={continuation})"

    whileloops = red.findAll("while")
    for loop in whileloops:
        continuation = None if getattr(loop, "else") is None else "\"else\""
        if continuation:
            all_else_loops.append(loop)
        loop.test = f"{conditionaloperation_name}(self, {loop.test.dumps()}, optype=\"while\", continuation={continuation})"

    for loop in all_else_loops:
        loop.value[0].insert_before("if self._breakflag:\n    self._breakflag = False\n    break")


def flipside_instrument_function(func, print_funcstr=False, return_new_function=True):
    # import sys
    # import os
    # my_module = sys.modules[__name__]
    # my_folderpath = os.path.dirname(my_module.__file__)
    # my_foldername = os.path.basename(my_folderpath)
    #
    # # sanity check
    # if my_foldername != "Flipside":
    #     raise Exception("Do not run this script outside of the Flipside base directory!")
    #
    # exceptionsfile_filename = my_folderpath + "/Exceptions.py"

    # todo: get this caching working
    # my_folderpath = os.path.dirname(sys.modules[__name__].__file__)
    # cache_folder = my_folderpath+"/instrumentation_cache"
    # assert os.path.exists(cache_folder)
    # instrumented_cached_funcfile = cache_folder+f"/{func.__module__}_{func.__mpc_defined_in_class_name__}"
    # if os.path.exists(instrumented_cached_funcfile):
    #     cached_instrumented_function = pickle.load(instrumented_cached_funcfile)
    #     cached_funcstr = py.code.Source(cached_instrumented_function)
    #     if print_funcstr:
    #         print(cached_funcstr)
    #     if return_new_function:
    #         return cached_instrumented_function
    #     return cached_funcstr

    src = py.code.Source(func.__code__)
    red = RedBaron(str(src))

    _instrument_all_if_statements(red)
    _replace_all_local_variables_with_state_variables(red)
    _instrument_all_loops(red)

    new_funcstr = red.dumps()
    if print_funcstr:
        print(new_funcstr)
    d = {}
    exec(new_funcstr, d)
    new_func = d[func.__name__]

    # todo: get this caching working
    # with open(instrumented_cached_funcfile, "wb") as f:
    #     pickle.dump(new_func, f)

    if return_new_function:
        return new_func
    return new_funcstr





















