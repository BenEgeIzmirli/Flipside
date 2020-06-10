from Flipside.Node import *
from Flipside.util.Traversable import Traversable
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from Flipside.Interfaces.LazyContainer import LazyContainer
import Flipside.util.Exceptions as Exceptions
import Flipside.util.Types as Types
from Flipside.util.Instrumentation import flipside_instrument_function

import pprint

__all__ = [
    "Region"
]


class Region(ManagedParameterClass, globaltype=True):

    verbosity=3

    trav = InstanceVariable(Traversable(), typing=Traversable)
    parse_mode = InstanceVariable(False, typing=bool)
    # flip_done = InstanceVariable(False, typing=bool)
    staging_mode = InstanceVariable(False, typing=bool)

    # This contains the Node object that contains this Region instance, if any. If this is None, we are the root
    # Region object, and if this is not None, then we are a sub-region of a containing Region object.
    parent_node = Parameter(None, typing=[type(None), Types.get_global_type("Node")])

    # The full path to the parent_node, if any. If this is None, then we are the root Region object.
    def _get_full_path(self):
        if self.parent_node is None:
            return None
        return self.parent_node.parent_traversable.full_name()
    full_path = CachedProperty(getter=_get_full_path, typing=[type(None), str])

    # The relative path that, when provided to the parent region, will yield the Node that contains this Region
    # object. For instance, if /a is a Region, and /a/b is a Region, then parent_relative_path will contain "b"
    # for the /a/b Region, because self["/a"].data["b"] will give the Node containing the /a/b Region (where
    # self["/a"] returns the Node containing the /a/b Region, and self["/a"].data is the Region object itself).
    # If this is None, then we are the root Region object.
    def _get_parent_relative_path(self):
        if self.parent_node is None:
            return None
        parent_region = self.parent_node.parent_region
        if parent_region.parent_node is None:
            return self.full_path
        ret = self.full_path
        parent_full_path = parent_region.full_path
        assert ret.startswith(parent_full_path)
        return ret[len(parent_full_path):]
    parent_relative_path = CachedProperty(getter=_get_parent_relative_path, typing=[type(None), str])

    @staticmethod
    def __mpc_meta_new_callback__(mcs,name,bases,attrs,**kwargs):
        if name == "Region":
            return
        attrs["parsing_flip"] = flipside_instrument_function(attrs["flip"])

    def give_root_region(self):
        if self.parent_node is None:
            return self
        return self.parent_node.parent_region.give_root_region()

    def _get_travnode(self, identifier):

        this_is_root_region = self.parent_node is None

        try:
            travnode = self.trav.__getitem__(identifier,
                                             create_automatically=False,
                                             allow_absolute_paths=this_is_root_region)

        # In this case, we were not the root Region in the Region tree, and the identifier tried to use absolute
        # indexing (e.g. self["/a/b"] as opposed to self["a/b"]) to reference a node.
        except Exceptions.Traversable.DisallowedAbsoluteIndexingException as e:
            # If this happens, we need to just look up the identifier using the root node and return the result.
            return self.give_root_region()._get_travnode(identifier)

        # In this case, the identifier tried to traverse further up than our scope, that is, tried to access a node
        # that is a reference to a node that is not strictly contained by the base Traversable that contains
        # this Region object in the Region tree, if any.
        except Exceptions.Traversable.NodeTraversalException as e:
            failednode, failedpath, failed_remaining_identifier = e.node, str(e.newtoken), e.remaining_identifier

            parent_node = self.parent_node

            # If there is no parent Region, then traversal up is impossible, so we raise the exception.
            if parent_node is None:
                raise

            # At this point, we know that we have attempted to traverse exactly one node depth up from this Region's
            # node depth, and that we have a parent Region that contains us. Since we are contained within a parent
            # Region, we know that the parent_relative_path has at least one entry (that is, the parent_relative_path
            # is not "/"). So, we need to take out the last section of the parent_relative_path and prepend what
            # remains to the failed_remaining_identifier field of the exception (which contains everything AFTER the
            # section of the identifier that failed).
            trimmed_parent_relative_path = "/".join(self.parent_relative_path.split("/")[:-1])

            # Just to make sure, we assert that the trimmed_parent_relative_path is not "".
            assert trimmed_parent_relative_path

            return parent_node.parent_region._get_travnode(f"{trimmed_parent_relative_path}/{failed_remaining_identifier}")

        # In this case, the identifier tried to traverse further down than our scope, that is, tried to access a node
        # that is a reference to a node that is strictly contained by and created by this Region object, but does not
        # yet exist.
        except Exceptions.Node.NodeNotFoundException as e:
            failednode, failedpath, failed_remaining_identifier = e.node, str(e.newtoken), e.remaining_identifier

            # If the identifier was trying to traverse into a Region object's scope, then go ahead and recurse into
            # the Region object, and return the data that the contained Region object would return.
            potential_region = failednode.data
            if isinstance(potential_region, Region):
                confirmed_region = potential_region
                return confirmed_region._get_travnode(failed_remaining_identifier)

            # If the identifier was not trying to traverse into a Region object's scope, then we can just create the
            # Traversable node that the identifier was trying to access, even if the node will be empty.
            travnode = self.trav.__getitem__(identifier, create_automatically=True)

        # At this point, either the referenced Traversable node already existed, or it was created just now.

        # The travnode variable can either contain None, if the Traversable node was just created, or it can contain
        # a Node object, if we found an existing Traversable node above.
        if travnode.data is None:
            # If this Traversable node was just created, then we need to create a new Node.
            travnode.data = Node(parent_traversable=travnode) # .data is still None in this Node.
            travnode.parent_region = self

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
        if self.staging_mode:
            raise NotImplementedError()
        elif self.parse_mode:
            raise NotImplementedError()
        else:
            return self._generation_getitem(identifier)

    def __setitem__(self, identifier, newvalue):
        if self.staging_mode:
            raise NotImplementedError()
        elif self.parse_mode:
            raise NotImplementedError()
        else:
            self._generation_setitem(identifier, newvalue)

    @property
    def dataobj(self):
        return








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










