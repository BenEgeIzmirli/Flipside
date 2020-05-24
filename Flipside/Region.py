from Flipside.Interfaces.TransparentWrapper import TransparentOperation
from Flipside.Node import *
from Flipside.util.Traversable import Traversable
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from Flipside.Interfaces.LazyContainer import LazyContainer
import Flipside.util.Exceptions as Exceptions
import Flipside.util.Types as Types
from redbaron import RedBaron
import py

__all__ = [
    "Region"
]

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


class RegionTraversable(Traversable, ManagedParameterClass):
    data = InstanceVariable(typing=[type(None), Node], validation_callback=lambda obj: not isinstance(obj, NodeWrapper))


class Region(ManagedParameterClass, globaltype=True):

    trav = RegionTraversable()
    parent_node = InstanceVariable(None, typing=Types.get_global_type("Node"))
    parse_mode = InstanceVariable(False, typing=bool)
    # flip_done = InstanceVariable(False, typing=bool)
    # staging_mode = InstanceVariable(False, typing=bool)

    @staticmethod
    def __meta_new_callback__(mcs,name,bases,attrs,**kwargs):
        attrs["parsing_flip"] = replace_all_local_variables_with_state_variables(attrs["flip"],"_statevardict")

    def _get_travnode(self, identifier):
        try:
            travnode = self.trav.__getitem__(identifier, create_automatically=False)

        # In this case, the identifier tried to traverse further up than our scope.
        except Exceptions.Traversable.NodeTraversalException as e:
            failednode, failedpath = e.node, str(e.newtoken)
            parent_node = self.parent_node

            # If there is no parent Region, then traversal up is impossible, so we raise the exception.
            if parent_node is None:
                raise

            return parent_node.parent_region[parent_node.full_name+"/"+failedpath]

        # In this case, the identifier tried to traverse further down than our scope.
        except Exceptions.Node.NodeNotFoundException as e:
            failednode, failedpath = e.node, str(e.newtoken)

            # If the identifier was trying to traverse into a Region object's scope, then go ahead and recurse into
            # the Region object, and return the data that the contained Region object would return.
            potential_region = failednode.data
            if isinstance(potential_region, Region):
                confirmed_region = potential_region
                return confirmed_region[failednode.newtoken]

            # If the identifier was not trying to traverse into a Region object's scope, then we can just create the
            # RegionTraversable node that the identifier was trying to access, even if the node will be empty.
            travnode = self.trav.__getitem__(identifier, create_automatically=True)

        # Ensure that travnode's .data contains a Node object.
        if not isinstance(travnode.data, Node):
            # If travnode.data does not already contains a Node, then we need to create a new Node.
            travnode.data = Node(parent_traversable=travnode, parent_region=self) # .data is still None in this Node.

        return travnode

    def _generation_getitem(self, identifier):

        # This returns the Traversable node that should contain our data.
        travnode = self._get_travnode(identifier)

        # At this point, we are certain that travnode.data contains a Node object. We can wrap it in a NodeWrapper
        # and return the NodeWrapper.
        ret = NodeWrapper(travnode)
        ret.parent_region = self

        # Set the .data attribute of the NodeWrapper to the Node object. We can do this safely because this attribute
        # will be deleted/invalidated if this Node or any parent Node of this Node is changed or deleted.
        ret.data = travnode.data

        return ret

    def _generation_setitem(self, identifier, newvalue):

        # This returns the Traversable node that should contain our data.
        travnode = self._get_travnode(identifier)

        # We set the Traversable node's contained Node object's .data attribute to contain the new value.
        node = travnode.data
        node.data = newvalue

        # Otherwise, if the new value is a Region object, then we need to declare ourselves as a parent region to
        # the object, and specify the "full_name" (or, path to the child Region relative to ourselves) to the Region
        # object.
        if isinstance(newvalue, Region):
            newvalue.parent_node = node

        # No other types of assignments are allowable to this Region.
        elif not isinstance(newvalue, LazyContainer):
            raise Exceptions.Region.InvalidValueAssignmentException(
                f"A value of type {type(newvalue)} cannot be assigned to a node in this Region's data tree. Only " +
                "Region objects or LazyContainer objects (e.g. DataClass objects) may be added to this Region's " +
                "data tree."
            )

    def __getitem__(self, identifier):
        if self.parse_mode:
            raise NotImplementedError()
        else:
            self._generation_getitem(identifier)

    def __setitem__(self, identifier, newvalue):
        if self.parse_mode:
            raise NotImplementedError()
        else:
            self._generation_setitem(identifier, newvalue)

    def __setattr__(self, key, value):
        if key in self.varspec:
            super().__setattr__(key, value)
            return
        self[key] = value








    #################################################################################






#     def initialize_tree(self):
#         self.solidified = [False]
#         if self.__merge_predicate__ is not None:
#             self.tree = self.__merge_predicate__
#         else:
#             self.tree = self.traversable_class()
#         self.base = self.tree
#
#     def _get_node_from_identifier(self, identifier, raise_on_negative_indices=False):
#         trav = self.base.__getitem__(identifier, raise_on_negative_indices=raise_on_negative_indices)
#         if trav.data is None:
#             node = Node(trav, self)
#             trav.data = node
#         else:
#             node = trav.data
#         return node
#
#     def _getitem_generation(self, identifier):
#         ret = NodeWrapper(self, identifier)
#
#         # If we're done running the flipfunction, then referencing content of this object can resolve negative-
#         # indexed tokens, such as r["a:-1"].
#         if self.flip_done:
#             ret.data = self._get_node_from_identifier(identifier)
#         else:
#             # Otherwise, we want to lazily resolve the negative-indexed tokens. By passing raise_on_negative_indices=True
#             # to _get_node_from_identifier, we ensure that if there is a negative-indexed token in this identifier,
#             # a NegativeIndexException will be raised, and so our TNW will lean on its cached getter function for
#             # the node resolution.
#             try:
#                 ret.data = self._get_node_from_identifier(identifier, True)
#             except Exceptions.Traversable.NegativeIndexException:
#                 pass  # don't resolve the referenced node right now
#         return ret
#
#     def _getitem_staging(self, identifier):
#         return NodeWrapper(self, identifier)
#
#     def _getitem_parsing(self, identifier):
#         ret = NodeWrapper(self, identifier)
#
#         # If we're done running the flipfunction, then referencing content of this object can resolve negative-
#         # indexed tokens, such as r["a:-1"].
#         if self.flip_done:
#             ret.data = self._get_node_from_identifier(identifier)
#         else:
#             # Otherwise, we want to lazily resolve the negative-indexed tokens. By passing raise_on_negative_indices=True
#             # to _get_node_from_identifier, we ensure that if there is a negative-indexed token in this identifier,
#             # a NegativeIndexException will be raised, and so our TNW will lean on its cached getter function for
#             # the node resolution.
#             try:
#                 ret.data = self._get_node_from_identifier(identifier, True)
#             except Exceptions.Traversable.NegativeIndexException:
#                 pass  # don't resolve the referenced node right now
#         return ret
#
#     def __getitem__(self, identifier):
#         if self.parse_mode:
#             if self.staging_mode:
#                 return self._getitem_staging(identifier)
#             return self._getitem_parsing(identifier)
#         return self._getitem_generation(identifier)
#
#     def __setitem__(self, identifier, newvalue):
#         trav = self.base.__getitem__(identifier, create_indeterminates=True)
#         if trav.data is None:
#             trav.data = Node(trav, self)
#
#         # This call to __setitem__ may seem to do nothing, but
#         # it actually adds the current node to the .order attribute
#         # and allows various internal minutiae to be handled by
#         # the Traversable class.
#         trav.__setitem__("", trav.data)
#
#         # Here we obtain the Node object that should end up containing
#         # newvalue.
#         node = trav.data
#
#         if self.parse_mode:
#             if node.solidified:
#                 raise Exceptions.Region.NodeValueReassignmentInParsingModeException(
#                     "Cannot reassign values of already-parsed nodes in parsing mode."
#                 )
#
#         # If we are trying to incorporate a Node or an Op, there are a few edge cases that need to be accounted for.
#         if isinstance(newvalue, Node) or isinstance(newvalue, TransparentOperation):
#             # This covers the case where the user attempts to assign
#             # the value of the node to itself, for instance:
#             #    self["a"] = self["a"]
#             # Without this check, the line above deletes the "a" node's
#             # data and causes it to be cylically dependent on itself.
#             # We want it to behave like a no-op instead, so we return.
#             if newvalue is node:
#                 return
#
#             # # todo: look into replacing this with Node's .expire functionality
#             # # Now, we need to recurse through this node and all of its
#             # # dependencies, replacing references to the target node (the
#             # # one being assigned a new value) with the previous value
#             # # held by the target node. This covers the case where the
#             # # new value of the node depends on the old value of the node,
#             # # for instance:
#             # #    self["a"] = UInt(8,0)
#             # #    self["a"] += 1
#             # # or, equivalently:
#             # #    self["a"] = UInt(8,0)
#             # #    self["a"] = self["a"] + 1
#             # # this will result in an Op which will perform a delayed
#             # # __add__ magic method on the "a" node. Without the line
#             # # below, this would cause the "a" node to be cyclically
#             # # dependent on itself. Instead, the expected behavior is
#             # # for self["a"] to refer to the old node on the RHS of the
#             # # statement, and to the new node on the LHS.
#             # newvalue.replace_all(node,node._data)
#             # # todo: might need to inform the dependency manager of this operation?
#
#         if self.staging_mode:
#             if isinstance(newvalue, Region):
#                 node.merge(newvalue)
#
#             assignmentexpression = AssignmentExpression(self, identifier, newvalue)
#             return self.parsingeventloop.register_assignment_expression(assignmentexpression)
#
#         node.data = newvalue
#         if isinstance(newvalue, Region):
#             node.merge(newvalue)
#         elif not isinstance(newvalue, LazyContainer):
#             raise Exception("Values must either be a Region object or a LazyContainer object.")
#
#         node.parse_mode = self.parse_mode
#
#         if self.parse_mode:
#             self.parsingeventloop.handle_new_node(node)
#
#         return node
#
#     def __delitem__(self, identifier):
#         trav = self.base[identifier]
#         node = trav.data
#         if node is None:
#             raise IndexError(f"Cannot delete nonexistent element \"{identifier}\"")
#         trav.remove()
#         return node
#
#     def do_flip(self, mangle=False):
#         self.flip_done = False
#         self.flip(*self.flip_args, **self.flip_kwargs)
#         self.flip_done = True
#         if mangle:
#             self.mangle()
#
#     def do_generate(self):
#         self.do_flip(True)
#
#     def generate(self):
#         self.do_generate()
#         return self.dataobj
#
#     def do_parse_staging(self):
#         self.parse_mode = True
#         self.staging_mode = True
#         self.do_flip(True)
#         self.staging_mode = False
#         self.base = self.tree = self.base["/"]
#
#     def do_parse(self):
#         self.parsingeventloop.parse()
#
#     def reset(self):
#         self.__init__(*self.flip_args, **self.flip_kwargs)
#
#     def give_parse_tree(self):
#         ret = Traversable(transparent_referencing=True)
#         for trav in self.base.traverse(True):
#             print(trav.data)
#             print(trav.data.value)
#             ret[trav.full_name()] = trav.data.value
#         return ret
#
#     def parse(self, bytesobj):
#         dataobj = Data()
#         dataobj.add(bytesobj)
#         if self.parsingeventloop is not None:
#             self.reset()
#         self.parsingeventloop = ParsingEventLoop(self)
#         self.parsingeventloop.initialize(dataobj)
#         self.do_parse_staging()
#         self.do_parse()
#         # todo: this line is inefficient, and can be removed for optimization. Eventually, Traversable will be coded in
#         #       Cython so this won't be a problem.
#         return self.give_parse_tree()
#
#     def flip(self, *args, **kwargs):
#         raise NotImplementedError()
#
#     # The dataobj descriptor solidifies the node and returns the Data object
#     # that contains the bytes, as generated by the rest of the tree under this
#     # node.
#     def _getdataobj(self, base=None):
#         base = self.tree if base is None else base
#         ret = Data()
#         for travobj in base.traverse(True):
#             node = travobj.data
#             if travobj.is_leaf():
#                 ret.add(node)
#         self.solidified[0] = True
#         return ret
#
#     dataobj = property(fget=_getdataobj)
#
#
# class Xref(DataClass, inherit_parameters=False, globaltype=True):
#     datatype = bytes
#
#     region = Parameter(typing=[Region])
#
#     def new_value(self):
#         raise Exception()  # todo: This needs more thought.
#         self.region.generate()
#         return self.region.dataobj.tobytes()
#
#     def match_consume(self, dataobj):
#         if len(dataobj) < 8:
#             return None
#         return 8
#
#     def match_validate(self, dataobj):
#         j = dataobj.to_int()
#         if j == (self.i + 5) % 10:
#             return j
#         return None
#
#     def add_to_dataobj(self):
#         ret = Data()
#         ret.add(self.value, 8)
#         return ret
#
#     def bitlength(self):
#         raise NotImplementedError()
#
#
#
# class Region_old(Types.FlipsideObject, globaltype=True):
#     traversable_class = RegionTraversable
#
#     debug = False
#
#     # If a merge is being performed, the current class should be subclassed,
#     # overriding this variable with the path leading up to the place where the
#     # Region is being merged into. For instance, let's say we're merging a
#     # Region "d" into a node "/a/b/c" - then this would be set to "/a/b/c".
#     # This way, the merging logic can initialize the flipfunction of "d" with
#     # the right context, covering the edge case where "d" modifies nodes outside
#     # its own scope, for instance self["../e"] = UInt(8) or a similar traversal.
#     __merge_predicate__ = None
#
#     def REPEAT_EXACTLY(self, count):
#         return REPEAT_EXACTLY(self, count)
#
#     def REPEAT(self, lower, upper, avgval=None):
#         return REPEAT(self, lower, upper, avgval)
#
#     def STAR(self, avgval=5):
#         return STAR(self, avgval)
#
#     def PLUS(self, avgval=5):
#         return PLUS(self, avgval)
#
#     def QMARK(self):
#         return QMARK(self)
#
#     def StateVariable(self, value):
#         return StateVariable(self, value)
#
#     def __init__(self, *args, **kwargs):
#         self.flip_args = args
#         self.flip_kwargs = kwargs
#         self.initialize_tree()
#         self.parse_mode = False
#         self.flip_done = False
#         self.staging_mode = False
#
#         self.parsemanager = None
#         self.dependencymanager = None
#         self.parsingeventloop = None
#         self.state = StateVariableDict(self)
#
#         super().__init__()
#
#     def initialize_tree(self):
#         self.solidified = [False]
#         if self.__merge_predicate__ is not None:
#             self.tree = self.__merge_predicate__
#         else:
#             self.tree = self.traversable_class()
#         self.base = self.tree
#
#     def _get_node_from_identifier(self, identifier, raise_on_negative_indices=False):
#         trav = self.base.__getitem__(identifier, raise_on_negative_indices=raise_on_negative_indices)
#         if trav.data is None:
#             node = Node(trav, self)
#             trav.data = node
#         else:
#             node = trav.data
#         return node
#
#     def _getitem_generation(self, identifier):
#         ret = ThrowawayNodeWrapper(self, identifier)
#
#         # If we're done running the flipfunction, then referencing content of this object can resolve negative-
#         # indexed tokens, such as r["a:-1"].
#         if self.flip_done:
#             ret.data = self._get_node_from_identifier(identifier)
#         else:
#             # Otherwise, we want to lazily resolve the negative-indexed tokens. By passing raise_on_negative_indices=True
#             # to _get_node_from_identifier, we ensure that if there is a negative-indexed token in this identifier,
#             # a NegativeIndexException will be raised, and so our TNW will lean on its cached getter function for
#             # the node resolution.
#             try:
#                 ret.data = self._get_node_from_identifier(identifier, True)
#             except NegativeIndexException:
#                 pass  # don't resolve the referenced node right now
#         return ret
#
#     def _getitem_staging(self, identifier):
#         return ThrowawayNodeWrapper(self, identifier)
#
#     def _getitem_parsing(self, identifier):
#         ret = ThrowawayNodeWrapper(self, identifier)
#
#         # If we're done running the flipfunction, then referencing content of this object can resolve negative-
#         # indexed tokens, such as r["a:-1"].
#         if self.flip_done:
#             ret.data = self._get_node_from_identifier(identifier)
#         else:
#             # Otherwise, we want to lazily resolve the negative-indexed tokens. By passing raise_on_negative_indices=True
#             # to _get_node_from_identifier, we ensure that if there is a negative-indexed token in this identifier,
#             # a NegativeIndexException will be raised, and so our TNW will lean on its cached getter function for
#             # the node resolution.
#             try:
#                 ret.data = self._get_node_from_identifier(identifier, True)
#             except NegativeIndexException:
#                 pass  # don't resolve the referenced node right now
#         return ret
#
#     def __getitem__(self, identifier):
#         if self.parse_mode:
#             if self.staging_mode:
#                 return self._getitem_staging(identifier)
#             return self._getitem_parsing(identifier)
#         return self._getitem_generation(identifier)
#
#     def __setitem__(self, identifier, newvalue):
#         trav = self.base.__getitem__(identifier, create_indeterminates=True)
#         if trav.data is None:
#             trav.data = Node(trav, self)
#
#         # This call to __setitem__ may seem to do nothing, but
#         # it actually adds the current node to the .order attribute
#         # and allows various internal minutiae to be handled by
#         # the Traversable class.
#         trav.__setitem__("", trav.data)
#
#         # Here we obtain the Node object that should end up containing
#         # newvalue.
#         node = trav.data
#
#         if self.parse_mode:
#             if node.solidified:
#                 raise NodeValueReassignmentInParsingModeException(
#                     "Cannot reassign values of already-parsed nodes in parsing mode.")
#
#         # If we are trying to incorporate a Node or an Op, there are a few edge cases that need to be accounted for.
#         if isinstance(newvalue, Node) or isinstance(newvalue, Op):
#             # This covers the case where the user attempts to assign
#             # the value of the node to itself, for instance:
#             #    self["a"] = self["a"]
#             # Without this check, the line above deletes the "a" node's
#             # data and causes it to be cylically dependent on itself.
#             # We want it to behave like a no-op instead, so we return.
#             if newvalue is node:
#                 return
#
#             # # todo: look into replacing this with Node's .expire functionality
#             # # Now, we need to recurse through this node and all of its
#             # # dependencies, replacing references to the target node (the
#             # # one being assigned a new value) with the previous value
#             # # held by the target node. This covers the case where the
#             # # new value of the node depends on the old value of the node,
#             # # for instance:
#             # #    self["a"] = UInt(8,0)
#             # #    self["a"] += 1
#             # # or, equivalently:
#             # #    self["a"] = UInt(8,0)
#             # #    self["a"] = self["a"] + 1
#             # # this will result in an Op which will perform a delayed
#             # # __add__ magic method on the "a" node. Without the line
#             # # below, this would cause the "a" node to be cyclically
#             # # dependent on itself. Instead, the expected behavior is
#             # # for self["a"] to refer to the old node on the RHS of the
#             # # statement, and to the new node on the LHS.
#             # newvalue.replace_all(node,node._data)
#             # # todo: might need to inform the dependency manager of this operation?
#
#         if self.staging_mode:
#             if isinstance(newvalue, Region):
#                 node.merge(newvalue)
#
#             assignmentexpression = AssignmentExpression(self, identifier, newvalue)
#             return self.parsingeventloop.register_assignment_expression(assignmentexpression)
#
#         node.data = newvalue
#         if isinstance(newvalue, Region):
#             node.merge(newvalue)
#         elif not isinstance(newvalue, LazyContainer):
#             raise Exception("Values must either be a Region object or a LazyContainer object.")
#
#         node.parse_mode = self.parse_mode
#
#         if self.parse_mode:
#             self.parsingeventloop.handle_new_node(node)
#
#         return node
#
#     def __delitem__(self, identifier):
#         trav = self.base[identifier]
#         node = trav.data
#         if node is None:
#             raise IndexError(f"Cannot delete nonexistent element \"{identifier}\"")
#         trav.remove()
#         return node
#
#     def do_flip(self, mangle=False):
#         self.flip_done = False
#         self.flip(*self.flip_args, **self.flip_kwargs)
#         self.flip_done = True
#         if mangle:
#             self.mangle()
#
#     def do_generate(self):
#         self.do_flip(True)
#
#     def generate(self):
#         self.do_generate()
#         return self.dataobj
#
#     def do_parse_staging(self):
#         self.parse_mode = True
#         self.staging_mode = True
#         self.do_flip(True)
#         self.staging_mode = False
#         self.base = self.tree = self.base["/"]
#
#     def do_parse(self):
#         self.parsingeventloop.parse()
#
#     def reset(self):
#         self.__init__(*self.flip_args, **self.flip_kwargs)
#
#     def give_parse_tree(self):
#         ret = Traversable(transparent_referencing=True)
#         for trav in self.base.traverse(True):
#             print(trav.data)
#             print(trav.data.value)
#             ret[trav.full_name()] = trav.data.value
#         return ret
#
#     def parse(self, bytesobj):
#         dataobj = Data()
#         dataobj.add(bytesobj)
#         if self.parsingeventloop is not None:
#             self.reset()
#         self.parsingeventloop = ParsingEventLoop(self)
#         self.parsingeventloop.initialize(dataobj)
#         self.do_parse_staging()
#         self.do_parse()
#         # todo: this line is inefficient, and can be removed for optimization. Eventually, Traversable will be coded in
#         #       Cython so this won't be a problem.
#         return self.give_parse_tree()
#
#     def flip(self, *args, **kwargs):
#         raise NotImplementedError()
#
#     # The dataobj descriptor solidifies the node and returns the Data object
#     # that contains the bytes, as generated by the rest of the tree under this
#     # node.
#     def _getdataobj(self, base=None):
#         base = self.tree if base is None else base
#         ret = Data()
#         for travobj in base.traverse(True):
#             node = travobj.data
#             if travobj.is_leaf():
#                 ret.add(node)
#         self.solidified[0] = True
#         return ret
#
#     dataobj = property(fget=_getdataobj)
#
#
# class Xref(DataClass, inherit_parameters=False, globaltype=True):
#     datatype = bytes
#
#     region = Parameter(typing=[Region])
#
#     def new_value(self):
#         raise Exception()  # todo: This needs more thought.
#         self.region.generate()
#         return self.region.dataobj.tobytes()
#
#     def match_consume(self, dataobj):
#         if len(dataobj) < 8:
#             return None
#         return 8
#
#     def match_validate(self, dataobj):
#         j = dataobj.to_int()
#         if j == (self.i + 5) % 10:
#             return j
#         return None
#
#     def add_to_dataobj(self):
#         ret = Data()
#         ret.add(self.value, 8)
#         return ret
#
#     def bitlength(self):
#         raise NotImplementedError()
#
#
#
#
#
#
#
#
#
#










