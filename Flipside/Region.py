from Flipside.Traversable import *
from Flipside.Stats import *
from Flipside.ParseManager import *
from Flipside.DependencyManager import *
from Flipside.ParsingEventLoop import *
from Flipside.Node import *
from Flipside.LoopSyntax import *
from Flipside.StateVariables import *
from redbaron import RedBaron
import py
import logging
import random

class RegionTraversable(Traversable):
    def _getdata(self):
        return self._data
    def _setdata(self,newval):
        assert newval is None or (isinstance(newval, Node) and not isinstance(newval,ThrowawayNodeWrapper))
        self._data = newval
    data = property(_getdata,_setdata)

    def deepcopy(self):
        ret = self.__class__(self.parent)
        ret.order = [token.deepcopy() for token in self.order]
        ret.token = None if self.token is None else self.token.deepcopy()
        ret.phantom = self.phantom
        ret.expired = self.expired
        if self.data is not None:
            ret.data = self.data.deepcopy()
        return ret


def replace_all_local_variables_with_state_variables(func, statevar_name):
    func_red = RedBaron(str(py.code.Source(func.__code__)))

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

    new_funcstr = func_red.dumps()
    d = {}
    exec(new_funcstr,d)
    return d[func.__name__]


class Region(ManagedParameterClass, globaltype=True):

    parse_mode = InstanceVariable(False,typing=[bool])
    flip_done = InstanceVariable(False,typing=[bool])
    staging_mode = InstanceVariable(False,typing=[bool])
    parsingeventloop = InstanceVariable(None,typing=[type(None),ParsingEventLoop])
    _statevardict = InstanceVariable(typing=[StateVariableDict])

    def __mpc_init__(self):
        self._statevardict = StateVariableDict(self)

    @staticmethod
    def __meta_new_callback__(mcs,name,bases,attrs,**kwargs):
        attrs["parsing_flip"] = replace_all_local_variables_with_state_variables(attrs["flip"],"_statevardict")

    def REPEAT_EXACTLY(self, count):
        return REPEAT_EXACTLY(self, count)
    def REPEAT(self, lower, upper, avgval=None):
        return REPEAT(self, lower, upper, avgval)
    def STAR(self, avgval=5):
        return STAR(self, avgval)
    def PLUS(self, avgval=5):
        return PLUS(self, avgval)
    def QMARK(self):
        return QMARK(self)
    def StateVariable(self, value):
        return StateVariable(self, value)






    #################################################################################






    def initialize_tree(self):
        self.solidified = [False]
        if self.__merge_predicate__ is not None:
            self.tree = self.__merge_predicate__
        else:
            self.tree = self.traversable_class()
        self.base = self.tree

    def _get_node_from_identifier(self, identifier, raise_on_negative_indices=False):
        trav = self.base.__getitem__(identifier, raise_on_negative_indices=raise_on_negative_indices)
        if trav.data is None:
            node = Node(trav, self)
            trav.data = node
        else:
            node = trav.data
        return node

    def _getitem_generation(self, identifier):
        ret = ThrowawayNodeWrapper(self, identifier)

        # If we're done running the flipfunction, then referencing content of this object can resolve negative-
        # indexed tokens, such as r["a:-1"].
        if self.flip_done:
            ret.data = self._get_node_from_identifier(identifier)
        else:
            # Otherwise, we want to lazily resolve the negative-indexed tokens. By passing raise_on_negative_indices=True
            # to _get_node_from_identifier, we ensure that if there is a negative-indexed token in this identifier,
            # a NegativeIndexException will be raised, and so our TNW will lean on its cached getter function for
            # the node resolution.
            try:
                ret.data = self._get_node_from_identifier(identifier, True)
            except NegativeIndexException:
                pass  # don't resolve the referenced node right now
        return ret

    def _getitem_staging(self, identifier):
        return ThrowawayNodeWrapper(self, identifier)

    def _getitem_parsing(self, identifier):
        ret = ThrowawayNodeWrapper(self, identifier)

        # If we're done running the flipfunction, then referencing content of this object can resolve negative-
        # indexed tokens, such as r["a:-1"].
        if self.flip_done:
            ret.data = self._get_node_from_identifier(identifier)
        else:
            # Otherwise, we want to lazily resolve the negative-indexed tokens. By passing raise_on_negative_indices=True
            # to _get_node_from_identifier, we ensure that if there is a negative-indexed token in this identifier,
            # a NegativeIndexException will be raised, and so our TNW will lean on its cached getter function for
            # the node resolution.
            try:
                ret.data = self._get_node_from_identifier(identifier, True)
            except NegativeIndexException:
                pass  # don't resolve the referenced node right now
        return ret

    def __getitem__(self, identifier):
        if self.parse_mode:
            if self.staging_mode:
                return self._getitem_staging(identifier)
            return self._getitem_parsing(identifier)
        return self._getitem_generation(identifier)

    def __setitem__(self, identifier, newvalue):
        trav = self.base.__getitem__(identifier, create_indeterminates=True)
        if trav.data is None:
            trav.data = Node(trav, self)

        # This call to __setitem__ may seem to do nothing, but
        # it actually adds the current node to the .order attribute
        # and allows various internal minutiae to be handled by
        # the Traversable class.
        trav.__setitem__("", trav.data)

        # Here we obtain the Node object that should end up containing
        # newvalue.
        node = trav.data

        if self.parse_mode:
            if node.solidified:
                raise NodeValueReassignmentInParsingModeException(
                    "Cannot reassign values of already-parsed nodes in parsing mode.")

        # If we are trying to incorporate a Node or an Op, there are a few edge cases that need to be accounted for.
        if isinstance(newvalue, Node) or isinstance(newvalue, Op):
            # This covers the case where the user attempts to assign
            # the value of the node to itself, for instance:
            #    self["a"] = self["a"]
            # Without this check, the line above deletes the "a" node's
            # data and causes it to be cylically dependent on itself.
            # We want it to behave like a no-op instead, so we return.
            if newvalue is node:
                return

            # # todo: look into replacing this with Node's .expire functionality
            # # Now, we need to recurse through this node and all of its
            # # dependencies, replacing references to the target node (the
            # # one being assigned a new value) with the previous value
            # # held by the target node. This covers the case where the
            # # new value of the node depends on the old value of the node,
            # # for instance:
            # #    self["a"] = UInt(8,0)
            # #    self["a"] += 1
            # # or, equivalently:
            # #    self["a"] = UInt(8,0)
            # #    self["a"] = self["a"] + 1
            # # this will result in an Op which will perform a delayed
            # # __add__ magic method on the "a" node. Without the line
            # # below, this would cause the "a" node to be cyclically
            # # dependent on itself. Instead, the expected behavior is
            # # for self["a"] to refer to the old node on the RHS of the
            # # statement, and to the new node on the LHS.
            # newvalue.replace_all(node,node._data)
            # # todo: might need to inform the dependency manager of this operation?

        if self.staging_mode:
            if isinstance(newvalue, Region):
                node.merge(newvalue)

            assignmentexpression = AssignmentExpression(self, identifier, newvalue)
            return self.parsingeventloop.register_assignment_expression(assignmentexpression)

        node.data = newvalue
        if isinstance(newvalue, Region):
            node.merge(newvalue)
        elif not isinstance(newvalue, LazyContainer):
            raise Exception("Values must either be a Region object or a LazyContainer object.")

        node.parse_mode = self.parse_mode

        if self.parse_mode:
            self.parsingeventloop.handle_new_node(node)

        return node

    def __delitem__(self, identifier):
        trav = self.base[identifier]
        node = trav.data
        if node is None:
            raise IndexError(f"Cannot delete nonexistent element \"{identifier}\"")
        trav.remove()
        return node

    def do_flip(self, mangle=False):
        self.flip_done = False
        self.flip(*self.flip_args, **self.flip_kwargs)
        self.flip_done = True
        if mangle:
            self.mangle()

    def do_generate(self):
        self.do_flip(True)

    def generate(self):
        self.do_generate()
        return self.dataobj

    def do_parse_staging(self):
        self.parse_mode = True
        self.staging_mode = True
        self.do_flip(True)
        self.staging_mode = False
        self.base = self.tree = self.base["/"]

    def do_parse(self):
        self.parsingeventloop.parse()

    def reset(self):
        self.__init__(*self.flip_args, **self.flip_kwargs)

    def give_parse_tree(self):
        ret = Traversable(transparent_referencing=True)
        for trav in self.base.traverse(True):
            print(trav.data)
            print(trav.data.value)
            ret[trav.full_name()] = trav.data.value
        return ret

    def parse(self, bytesobj):
        dataobj = Data()
        dataobj.add(bytesobj)
        if self.parsingeventloop is not None:
            self.reset()
        self.parsingeventloop = ParsingEventLoop(self)
        self.parsingeventloop.initialize(dataobj)
        self.do_parse_staging()
        self.do_parse()
        # todo: this line is inefficient, and can be removed for optimization. Eventually, Traversable will be coded in
        #       Cython so this won't be a problem.
        return self.give_parse_tree()

    def flip(self, *args, **kwargs):
        raise NotImplementedError()

    def __deepcopy__(self, memodict):
        return self

    # def match(self,bytesobj,topnode=None):
    #     d = Data()
    #     d.add(bytesobj)
    #
    #     if topnode is None:
    #         topnode = self["/"]
    #
    #     # enable forced matching mode on all Node objects in this tree
    #     for child in topnode.parent_traversable.traverse(True):
    #         node = child.data
    #         node._force_matching_mode = True
    #
    #     ret = topnode.match(d)
    #
    #     # disable forced matching mode on all Node objects in this tree
    #     for child in topnode.parent_traversable.traverse(True):
    #         node = child.data
    #         node._force_matching_mode = False
    #
    #     return ret

    # the do_match interface will need to be replaced with two functions, match_consume
    # and match_validate.
    #
    # match_consume will take a Data object and return the number of bits consumed.
    # match_validate will be called strictly after match_consume, and doesn't necessarily have to return anything.
    #
    # DataClass will also need a function to convert its value to the final tape value. This will allow for, for instance,
    # an AsciiHexNumber class that will take in something like "0a0b0c", let the user interact with it as though it were
    # the number 0x0a0b0c, and finally be written to the final tape as "0a0b0c".
    #
    # The reason for this is that forward references in matching mode
    # are a needed use case, e.g.:
    #
    #   class MySubRegion(Region):
    #       def flip(self):
    #           self["title"] = RandomAscii(5)
    #           self["blah"] = UInt(8)
    #   class MyRegion(Region):
    #       def flip(self):
    #           # todo: implement Count function
    #           self["count"] = UInt(8,5)
    #           # todo: implement this generator-based syntax element model
    #           for i in range(self["count"].value):
    #              self["subregion:"] = MySubRegion()
    #
    #   class MySubRegion(Region):
    #       def flip(self):
    #           self["title"] = RandomAscii(5)
    #           self["blah"] = UInt(8)
    #   class MyRegion(Region):
    #       def flip(self):
    #           # todo: implement Count function
    #           self["count"] = UInt(8,Count(self["subregion"]))
    #           # todo: implement this generator-based syntax element model
    #           #       - look into how to subclass generator objects
    #           #       - figure out how to make it behave differently in parsing vs generation mode
    #           for i in self.STAR(5):  # any number when parsing, about 5 when generating
    #              self["subregion:"] = MySubRegion()
    #           # todo: to percolate a parsing failure up to this syntax element and cancel the loop:
    #           #       - in the failed node, percolate up to the root node
    #           #       - in the root node, keep a stack of nonterminal syntax generators
    #           #       - signal the top generator to stop immediately, and remove it from the stack
    # todo: add this as a test case
    # If we are to consume 8 bits for the "count" element when parsing this structure, it
    # is evident that we need separate functions to consume the data and to validate the data.

    # in parsing mode, ONLY LazyClass-assignment statements are allowed. The following especially are disallowed:
    #    - statements that use the immediate value of a node to affect the flipfunction's control flow,
    #         such as if statements or for loops. The _REPEAT-derived syntax elements can be used in combination
    #         with while loops to interact with other nodes to affect the control flow, and the If and For
    #         classes can also be used.
    #    - instance variables that feed into parameters passed to LazyClass instances. It is impossible to know
    #         how backtracking will affect the values of these local variables.
    # There are two ways I can think of to resolve these issues:
    #    - For each backtrack, run the flipfunction again, skipping over everything until the backtrack point,
    #         then proceed again
    #    - the nuclear option - fork the Python interpreter and change the behavior for control flow statements.
    # Even if I implement one of those solutions, non-deterministic parsing behavior will always be disallowed.
    # def parse(self,bytesobj):
    #     matchresult = self.match(bytesobj)
    #     if matchresult.length is None:
    #         raise ParseFailedException("failed to parse data with this data model.")
    #     if matchresult.length != len(bytesobj)*8:
    #         raise ParseFailedException("incomplete match: length of match {} was different than length of input data {}".format(
    #             matchresult.length, len(bytesobj)*8
    #         ))
    #     self["/"]._transfer_match_result_recursive()
    #     return self["/"].value_tree()

    def __repr__(self):
        ret = self.__class__.__name__
        args = ",".join([repr(arg) for arg in self.flip_args])
        kwargs = ",".join([argname + "=" + repr(kwarg) for argname, kwarg in self.flip_kwargs])
        return ret + "({})".format(",".join(list(filter(None, [args, kwargs]))))

    # todo: move this to Node
    def mangle(self):
        return
        all_nodes = self.tree.traverse(True, True)
        if not len(all_nodes):
            return
        leaf_nodes = []
        body_nodes = []
        for trav in all_nodes:
            if trav.is_leaf():
                leaf_nodes.append(trav)
            else:
                body_nodes.append(trav)

        indices = ModificationIndices(len(all_nodes), Config.TREE_MANGLE_STRICTNESS)
        for index in indices:
            trav_index = index % len(all_nodes)
            trav = all_nodes[trav_index]
            op = self.config.TREE_MANGLE_OPERATIONS
            if op == "move_swap":
                logging.debug("move_swap")
                if len(all_nodes) == 1:
                    continue
                swap = trav
                while swap is trav:
                    swap = all_nodes[random.randint(0, len(all_nodes) - 1)]
                swap_parent = swap.parent
                trav_parent = trav.parent
                if swap_parent is None or trav_parent is None:
                    continue
                swap_order_index = swap_parent.order.index(swap.token)
                trav_order_index = trav_parent.order.index(trav.token)
                swap_parent.remove(swap)
                trav_parent.remove(trav)
                swap.token = Token(swap.token.tag + ":")  # +str(swap_order_index))
                trav.token = Token(trav.token.tag + ":")  # +str(trav_order_index))
                swap_parent[trav.token.tag + ":"] = trav
                trav_parent[swap.token.tag + ":"] = swap
                del swap_parent.order[swap_parent.order.index(trav.token)]
                del trav_parent.order[trav_parent.order.index(swap.token)]
                swap_parent.order.insert(swap_order_index, trav.token)
                trav_parent.order.insert(trav_order_index, swap.token)
                swap.parent = trav_parent
                trav.parent = swap_parent

            elif op == "move_randomly":
                logging.debug("move_randomly")
                if len(all_nodes) == 1:
                    continue
                trav_parent = trav.parent
                if trav_parent is None:
                    continue
                new_parent = body_nodes[random.randint(0, len(body_nodes) - 1)]
                new_index = random.randint(0, len(new_parent.order))
                trav_parent.remove(trav)
                new_parent[trav.token.tag + ":"] = trav
                if new_index != len(new_parent):
                    new_parent.order.insert(new_index, new_parent.order[-1])
                    del new_parent.order[-1]

            elif op == "duplicate_consecutive":
                logging.debug("duplicate_consecutive")
                trav_parent = trav.parent
                if trav_parent is None:
                    continue
                trav_index = trav_parent.order.index(trav.token)
                do_update = trav_index != len(trav_parent.order) - 1
                for i in range(UInt(4, lean=-1)):
                    newtrav = trav.deepcopy()
                    trav_parent[newtrav.token.tag + ":"] = newtrav
                    if do_update:
                        trav_parent.order.insert(trav_index, newtrav.token)
                        del trav_parent.order[-1]

            elif op == "duplicate_randomly":
                logging.debug("duplicate_randomly")
                if trav.parent is None:
                    continue
                for i in range(UInt(4, lean=-1)):
                    newtrav = trav.deepcopy()
                    new_parent = body_nodes[random.randint(0, len(body_nodes) - 1)]
                    new_index = random.randint(0, len(new_parent.order))
                    new_parent[newtrav.token.tag + ":"] = newtrav
                    if new_index != len(new_parent):
                        new_parent.order.insert(new_index, new_parent.order[-1])
                        del new_parent.order[-1]
            elif op == "remove_randomly":
                logging.debug("remove_randomly")
                if trav.parent is None:
                    continue
                trav.parent.remove(trav)
                del all_nodes[trav_index]
            else:
                raise NotImplementedError("Operation {} not yet implemented.".format(op))

    # The dataobj descriptor solidifies the node and returns the Data object
    # that contains the bytes, as generated by the rest of the tree under this
    # node.
    def _getdataobj(self, base=None):
        base = self.tree if base is None else base
        ret = Data()
        for travobj in base.traverse(True):
            node = travobj.data
            if travobj.is_leaf():
                ret.add(node)
        self.solidified[0] = True
        return ret

    dataobj = property(fget=_getdataobj)


class Xref(DataClass, inherit_parameters=False, globaltype=True):
    datatype = bytes

    region = Parameter(typing=[Region])

    def new_value(self):
        raise Exception()  # todo: This needs more thought.
        self.region.generate()
        return self.region.dataobj.tobytes()

    def match_consume(self, dataobj):
        if len(dataobj) < 8:
            return None
        return 8

    def match_validate(self, dataobj):
        j = dataobj.to_int()
        if j == (self.i + 5) % 10:
            return j
        return None

    def add_to_dataobj(self):
        ret = Data()
        ret.add(self.value, 8)
        return ret

    def bitlength(self):
        raise NotImplementedError()



class Region_old(Types.FlipsideObject, globaltype=True):
    traversable_class = RegionTraversable

    debug = False

    # If a merge is being performed, the current class should be subclassed,
    # overriding this variable with the path leading up to the place where the
    # Region is being merged into. For instance, let's say we're merging a
    # Region "d" into a node "/a/b/c" - then this would be set to "/a/b/c".
    # This way, the merging logic can initialize the flipfunction of "d" with
    # the right context, covering the edge case where "d" modifies nodes outside
    # its own scope, for instance self["../e"] = UInt(8) or a similar traversal.
    __merge_predicate__ = None

    def REPEAT_EXACTLY(self, count):
        return REPEAT_EXACTLY(self, count)

    def REPEAT(self, lower, upper, avgval=None):
        return REPEAT(self, lower, upper, avgval)

    def STAR(self, avgval=5):
        return STAR(self, avgval)

    def PLUS(self, avgval=5):
        return PLUS(self, avgval)

    def QMARK(self):
        return QMARK(self)

    def StateVariable(self, value):
        return StateVariable(self, value)

    def __init__(self, *args, **kwargs):
        self.flip_args = args
        self.flip_kwargs = kwargs
        self.initialize_tree()
        self.parse_mode = False
        self.flip_done = False
        self.staging_mode = False

        self.parsemanager = None
        self.dependencymanager = None
        self.parsingeventloop = None
        self.state = StateVariableDict(self)

        super().__init__()

    def initialize_tree(self):
        self.solidified = [False]
        if self.__merge_predicate__ is not None:
            self.tree = self.__merge_predicate__
        else:
            self.tree = self.traversable_class()
        self.base = self.tree

    def _get_node_from_identifier(self, identifier, raise_on_negative_indices=False):
        trav = self.base.__getitem__(identifier, raise_on_negative_indices=raise_on_negative_indices)
        if trav.data is None:
            node = Node(trav, self)
            trav.data = node
        else:
            node = trav.data
        return node

    def _getitem_generation(self, identifier):
        ret = ThrowawayNodeWrapper(self, identifier)

        # If we're done running the flipfunction, then referencing content of this object can resolve negative-
        # indexed tokens, such as r["a:-1"].
        if self.flip_done:
            ret.data = self._get_node_from_identifier(identifier)
        else:
            # Otherwise, we want to lazily resolve the negative-indexed tokens. By passing raise_on_negative_indices=True
            # to _get_node_from_identifier, we ensure that if there is a negative-indexed token in this identifier,
            # a NegativeIndexException will be raised, and so our TNW will lean on its cached getter function for
            # the node resolution.
            try:
                ret.data = self._get_node_from_identifier(identifier, True)
            except NegativeIndexException:
                pass  # don't resolve the referenced node right now
        return ret

    def _getitem_staging(self, identifier):
        return ThrowawayNodeWrapper(self, identifier)

    def _getitem_parsing(self, identifier):
        ret = ThrowawayNodeWrapper(self, identifier)

        # If we're done running the flipfunction, then referencing content of this object can resolve negative-
        # indexed tokens, such as r["a:-1"].
        if self.flip_done:
            ret.data = self._get_node_from_identifier(identifier)
        else:
            # Otherwise, we want to lazily resolve the negative-indexed tokens. By passing raise_on_negative_indices=True
            # to _get_node_from_identifier, we ensure that if there is a negative-indexed token in this identifier,
            # a NegativeIndexException will be raised, and so our TNW will lean on its cached getter function for
            # the node resolution.
            try:
                ret.data = self._get_node_from_identifier(identifier, True)
            except NegativeIndexException:
                pass  # don't resolve the referenced node right now
        return ret

    def __getitem__(self, identifier):
        if self.parse_mode:
            if self.staging_mode:
                return self._getitem_staging(identifier)
            return self._getitem_parsing(identifier)
        return self._getitem_generation(identifier)

    def __setitem__(self, identifier, newvalue):
        trav = self.base.__getitem__(identifier, create_indeterminates=True)
        if trav.data is None:
            trav.data = Node(trav, self)

        # This call to __setitem__ may seem to do nothing, but
        # it actually adds the current node to the .order attribute
        # and allows various internal minutiae to be handled by
        # the Traversable class.
        trav.__setitem__("", trav.data)

        # Here we obtain the Node object that should end up containing
        # newvalue.
        node = trav.data

        if self.parse_mode:
            if node.solidified:
                raise NodeValueReassignmentInParsingModeException(
                    "Cannot reassign values of already-parsed nodes in parsing mode.")

        # If we are trying to incorporate a Node or an Op, there are a few edge cases that need to be accounted for.
        if isinstance(newvalue, Node) or isinstance(newvalue, Op):
            # This covers the case where the user attempts to assign
            # the value of the node to itself, for instance:
            #    self["a"] = self["a"]
            # Without this check, the line above deletes the "a" node's
            # data and causes it to be cylically dependent on itself.
            # We want it to behave like a no-op instead, so we return.
            if newvalue is node:
                return

            # # todo: look into replacing this with Node's .expire functionality
            # # Now, we need to recurse through this node and all of its
            # # dependencies, replacing references to the target node (the
            # # one being assigned a new value) with the previous value
            # # held by the target node. This covers the case where the
            # # new value of the node depends on the old value of the node,
            # # for instance:
            # #    self["a"] = UInt(8,0)
            # #    self["a"] += 1
            # # or, equivalently:
            # #    self["a"] = UInt(8,0)
            # #    self["a"] = self["a"] + 1
            # # this will result in an Op which will perform a delayed
            # # __add__ magic method on the "a" node. Without the line
            # # below, this would cause the "a" node to be cyclically
            # # dependent on itself. Instead, the expected behavior is
            # # for self["a"] to refer to the old node on the RHS of the
            # # statement, and to the new node on the LHS.
            # newvalue.replace_all(node,node._data)
            # # todo: might need to inform the dependency manager of this operation?

        if self.staging_mode:
            if isinstance(newvalue, Region):
                node.merge(newvalue)

            assignmentexpression = AssignmentExpression(self, identifier, newvalue)
            return self.parsingeventloop.register_assignment_expression(assignmentexpression)

        node.data = newvalue
        if isinstance(newvalue, Region):
            node.merge(newvalue)
        elif not isinstance(newvalue, LazyContainer):
            raise Exception("Values must either be a Region object or a LazyContainer object.")

        node.parse_mode = self.parse_mode

        if self.parse_mode:
            self.parsingeventloop.handle_new_node(node)

        return node

    def __delitem__(self, identifier):
        trav = self.base[identifier]
        node = trav.data
        if node is None:
            raise IndexError(f"Cannot delete nonexistent element \"{identifier}\"")
        trav.remove()
        return node

    def do_flip(self, mangle=False):
        self.flip_done = False
        self.flip(*self.flip_args, **self.flip_kwargs)
        self.flip_done = True
        if mangle:
            self.mangle()

    def do_generate(self):
        self.do_flip(True)

    def generate(self):
        self.do_generate()
        return self.dataobj

    def do_parse_staging(self):
        self.parse_mode = True
        self.staging_mode = True
        self.do_flip(True)
        self.staging_mode = False
        self.base = self.tree = self.base["/"]

    def do_parse(self):
        self.parsingeventloop.parse()

    def reset(self):
        self.__init__(*self.flip_args, **self.flip_kwargs)

    def give_parse_tree(self):
        ret = Traversable(transparent_referencing=True)
        for trav in self.base.traverse(True):
            print(trav.data)
            print(trav.data.value)
            ret[trav.full_name()] = trav.data.value
        return ret

    def parse(self, bytesobj):
        dataobj = Data()
        dataobj.add(bytesobj)
        if self.parsingeventloop is not None:
            self.reset()
        self.parsingeventloop = ParsingEventLoop(self)
        self.parsingeventloop.initialize(dataobj)
        self.do_parse_staging()
        self.do_parse()
        # todo: this line is inefficient, and can be removed for optimization. Eventually, Traversable will be coded in
        #       Cython so this won't be a problem.
        return self.give_parse_tree()

    def flip(self, *args, **kwargs):
        raise NotImplementedError()

    def __deepcopy__(self, memodict):
        return self

    # def match(self,bytesobj,topnode=None):
    #     d = Data()
    #     d.add(bytesobj)
    #
    #     if topnode is None:
    #         topnode = self["/"]
    #
    #     # enable forced matching mode on all Node objects in this tree
    #     for child in topnode.parent_traversable.traverse(True):
    #         node = child.data
    #         node._force_matching_mode = True
    #
    #     ret = topnode.match(d)
    #
    #     # disable forced matching mode on all Node objects in this tree
    #     for child in topnode.parent_traversable.traverse(True):
    #         node = child.data
    #         node._force_matching_mode = False
    #
    #     return ret

    # the do_match interface will need to be replaced with two functions, match_consume
    # and match_validate.
    #
    # match_consume will take a Data object and return the number of bits consumed.
    # match_validate will be called strictly after match_consume, and doesn't necessarily have to return anything.
    #
    # DataClass will also need a function to convert its value to the final tape value. This will allow for, for instance,
    # an AsciiHexNumber class that will take in something like "0a0b0c", let the user interact with it as though it were
    # the number 0x0a0b0c, and finally be written to the final tape as "0a0b0c".
    #
    # The reason for this is that forward references in matching mode
    # are a needed use case, e.g.:
    #
    #   class MySubRegion(Region):
    #       def flip(self):
    #           self["title"] = RandomAscii(5)
    #           self["blah"] = UInt(8)
    #   class MyRegion(Region):
    #       def flip(self):
    #           # todo: implement Count function
    #           self["count"] = UInt(8,5)
    #           # todo: implement this generator-based syntax element model
    #           for i in range(self["count"].value):
    #              self["subregion:"] = MySubRegion()
    #
    #   class MySubRegion(Region):
    #       def flip(self):
    #           self["title"] = RandomAscii(5)
    #           self["blah"] = UInt(8)
    #   class MyRegion(Region):
    #       def flip(self):
    #           # todo: implement Count function
    #           self["count"] = UInt(8,Count(self["subregion"]))
    #           # todo: implement this generator-based syntax element model
    #           #       - look into how to subclass generator objects
    #           #       - figure out how to make it behave differently in parsing vs generation mode
    #           for i in self.STAR(5):  # any number when parsing, about 5 when generating
    #              self["subregion:"] = MySubRegion()
    #           # todo: to percolate a parsing failure up to this syntax element and cancel the loop:
    #           #       - in the failed node, percolate up to the root node
    #           #       - in the root node, keep a stack of nonterminal syntax generators
    #           #       - signal the top generator to stop immediately, and remove it from the stack
    # todo: add this as a test case
    # If we are to consume 8 bits for the "count" element when parsing this structure, it
    # is evident that we need separate functions to consume the data and to validate the data.

    # in parsing mode, ONLY LazyClass-assignment statements are allowed. The following especially are disallowed:
    #    - statements that use the immediate value of a node to affect the flipfunction's control flow,
    #         such as if statements or for loops. The _REPEAT-derived syntax elements can be used in combination
    #         with while loops to interact with other nodes to affect the control flow, and the If and For
    #         classes can also be used.
    #    - instance variables that feed into parameters passed to LazyClass instances. It is impossible to know
    #         how backtracking will affect the values of these local variables.
    # There are two ways I can think of to resolve these issues:
    #    - For each backtrack, run the flipfunction again, skipping over everything until the backtrack point,
    #         then proceed again
    #    - the nuclear option - fork the Python interpreter and change the behavior for control flow statements.
    # Even if I implement one of those solutions, non-deterministic parsing behavior will always be disallowed.
    # def parse(self,bytesobj):
    #     matchresult = self.match(bytesobj)
    #     if matchresult.length is None:
    #         raise ParseFailedException("failed to parse data with this data model.")
    #     if matchresult.length != len(bytesobj)*8:
    #         raise ParseFailedException("incomplete match: length of match {} was different than length of input data {}".format(
    #             matchresult.length, len(bytesobj)*8
    #         ))
    #     self["/"]._transfer_match_result_recursive()
    #     return self["/"].value_tree()

    def __repr__(self):
        ret = self.__class__.__name__
        args = ",".join([repr(arg) for arg in self.flip_args])
        kwargs = ",".join([argname + "=" + repr(kwarg) for argname, kwarg in self.flip_kwargs])
        return ret + "({})".format(",".join(list(filter(None, [args, kwargs]))))

    # todo: move this to Node
    def mangle(self):
        return
        all_nodes = self.tree.traverse(True, True)
        if not len(all_nodes):
            return
        leaf_nodes = []
        body_nodes = []
        for trav in all_nodes:
            if trav.is_leaf():
                leaf_nodes.append(trav)
            else:
                body_nodes.append(trav)

        indices = ModificationIndices(len(all_nodes), Config.TREE_MANGLE_STRICTNESS)
        for index in indices:
            trav_index = index % len(all_nodes)
            trav = all_nodes[trav_index]
            op = self.config.TREE_MANGLE_OPERATIONS
            if op == "move_swap":
                logging.debug("move_swap")
                if len(all_nodes) == 1:
                    continue
                swap = trav
                while swap is trav:
                    swap = all_nodes[random.randint(0, len(all_nodes) - 1)]
                swap_parent = swap.parent
                trav_parent = trav.parent
                if swap_parent is None or trav_parent is None:
                    continue
                swap_order_index = swap_parent.order.index(swap.token)
                trav_order_index = trav_parent.order.index(trav.token)
                swap_parent.remove(swap)
                trav_parent.remove(trav)
                swap.token = Token(swap.token.tag + ":")  # +str(swap_order_index))
                trav.token = Token(trav.token.tag + ":")  # +str(trav_order_index))
                swap_parent[trav.token.tag + ":"] = trav
                trav_parent[swap.token.tag + ":"] = swap
                del swap_parent.order[swap_parent.order.index(trav.token)]
                del trav_parent.order[trav_parent.order.index(swap.token)]
                swap_parent.order.insert(swap_order_index, trav.token)
                trav_parent.order.insert(trav_order_index, swap.token)
                swap.parent = trav_parent
                trav.parent = swap_parent

            elif op == "move_randomly":
                logging.debug("move_randomly")
                if len(all_nodes) == 1:
                    continue
                trav_parent = trav.parent
                if trav_parent is None:
                    continue
                new_parent = body_nodes[random.randint(0, len(body_nodes) - 1)]
                new_index = random.randint(0, len(new_parent.order))
                trav_parent.remove(trav)
                new_parent[trav.token.tag + ":"] = trav
                if new_index != len(new_parent):
                    new_parent.order.insert(new_index, new_parent.order[-1])
                    del new_parent.order[-1]

            elif op == "duplicate_consecutive":
                logging.debug("duplicate_consecutive")
                trav_parent = trav.parent
                if trav_parent is None:
                    continue
                trav_index = trav_parent.order.index(trav.token)
                do_update = trav_index != len(trav_parent.order) - 1
                for i in range(UInt(4, lean=-1)):
                    newtrav = trav.deepcopy()
                    trav_parent[newtrav.token.tag + ":"] = newtrav
                    if do_update:
                        trav_parent.order.insert(trav_index, newtrav.token)
                        del trav_parent.order[-1]

            elif op == "duplicate_randomly":
                logging.debug("duplicate_randomly")
                if trav.parent is None:
                    continue
                for i in range(UInt(4, lean=-1)):
                    newtrav = trav.deepcopy()
                    new_parent = body_nodes[random.randint(0, len(body_nodes) - 1)]
                    new_index = random.randint(0, len(new_parent.order))
                    new_parent[newtrav.token.tag + ":"] = newtrav
                    if new_index != len(new_parent):
                        new_parent.order.insert(new_index, new_parent.order[-1])
                        del new_parent.order[-1]
            elif op == "remove_randomly":
                logging.debug("remove_randomly")
                if trav.parent is None:
                    continue
                trav.parent.remove(trav)
                del all_nodes[trav_index]
            else:
                raise NotImplementedError("Operation {} not yet implemented.".format(op))

    # The dataobj descriptor solidifies the node and returns the Data object
    # that contains the bytes, as generated by the rest of the tree under this
    # node.
    def _getdataobj(self, base=None):
        base = self.tree if base is None else base
        ret = Data()
        for travobj in base.traverse(True):
            node = travobj.data
            if travobj.is_leaf():
                ret.add(node)
        self.solidified[0] = True
        return ret

    dataobj = property(fget=_getdataobj)


class Xref(DataClass, inherit_parameters=False, globaltype=True):
    datatype = bytes

    region = Parameter(typing=[Region])

    def new_value(self):
        raise Exception()  # todo: This needs more thought.
        self.region.generate()
        return self.region.dataobj.tobytes()

    def match_consume(self, dataobj):
        if len(dataobj) < 8:
            return None
        return 8

    def match_validate(self, dataobj):
        j = dataobj.to_int()
        if j == (self.i + 5) % 10:
            return j
        return None

    def add_to_dataobj(self):
        ret = Data()
        ret.add(self.value, 8)
        return ret

    def bitlength(self):
        raise NotImplementedError()




















