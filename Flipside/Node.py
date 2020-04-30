from Flipside.Traversable import Traversable
from Flipside.DataClass import *
from Flipside.Data import *

class NodeMeta(LazyContainerMeta, globaltype=True):

    @classmethod
    def hook_magic_methods(mcs,attrs):
        for attrname in IOPS_TO_OPS:
            if attrname in attrs:
                attrs["_magic_methods_to_not_override"].append(attrname)
            else:
                if attrname not in attrs["_magic_methods_to_not_override"]:
                    attrs[attrname] = mcs.do_iop(IOPS_TO_OPS[attrname])
        super().hook_magic_methods(attrs)

    @classmethod
    def do_iop(mcs,funcname):
        def do_lazy_iop(self,*args):
            ret = mcs.get_opclass()(self.data, funcname)
            ret.set_args(*args)
            self.data = ret
            return ret
        return do_lazy_iop

    @classmethod
    def do_constraining_operation(mcs,funcname):
        def do_now(self, *args):
            if not self.solidified:
                if self.parse_mode:
                    # __bool__ for if statements, __index__ for for loops
                    raise UnsupportedSyntaxForParsingModeException(
                        "In parsing mode, using LazyClass references in certin syntactic contexts (such as\n"+
                        "\"if {{lazyclass}}:\", is prohibited. This is because it breaks backtracking logic,\n"+
                        "please use Flipside's syntactic functionality, such as If, instead."
                    )
            try:
                args = [arg.value if isinstance(arg, LazyContainer) else arg for arg in args]
                return getattr(self.value, funcname)(*args)
            except UnassignedValueException:
                raise UnresolvedDependencyError(("The value of the node {} is ambiguous. Its value needs to be \n"+
                                                "solidified at this point because the constraining operation {} \n"+
                                                "requires its operand to be solidified as it can not be evaluated \n"+
                                                "lazily, presumably because it is inside an if statement or other \n"+
                                                "syntactic context that determines the control flow of the structure \n"+
                                                "generation logic.").format(repr(self),funcname))
        return do_now

class Node(DependencyManagementInterface,
           ParseabilityInterface,
           ProxyTypedLazyContainer,
           globaltype=True):

    proxytype_attrname = "data"

    # # In parsing mode, we want the references to this TNW to pass through and return the value contained in the
    # # node it is pointing to. With respect to its immediate dependency, the Node in the .data attribute, TNWs are
    # # deterministic, because given the same Node with the same value every time, this TNW will always return the
    # # same value. Nodes, on the other hand, are not deterministic with respect to their immediate dependency in
    # # their .data attributes, because it is ambiguous whether those dependencies themselves are deterministic.
    # nondeterministic = False

    parent_traversable = Parameter(typing=[Traversable])
    parent_region = Parameter(typing=[Types.get_global_type("Region")])
    data = InstanceVariable(typing=[bytes,LazyContainer])
    expired = InstanceVariable(False,typing=[bool])

    def tail_of_expiry_chain(self):
        node = self
        while node.expired:
            node = node.data
        return node

    def give_contained_lazycontainer(self):
        if self.expired:
            node = self.tail_of_expiry_chain()
        else:
            node = self
        return node.data

    @CachedProperty
    def lookup_identifier(self):
        if self.expired:
            return self.data.lookup_identifier
        return self.parent_traversable.full_name()

    def solidify(self):
        if self.expired:
            return self.data.solidify()
        self.data = self.parent_region._getdataobj(self.parent_traversable)
        return self.data

    def give_dataobj(self):
        if self.expired or self.parent_traversable.is_leaf():
            return self.data.give_dataobj()
        ret = Data()
        ret.add(self.parent_region._getdataobj(self.parent_traversable))
        return ret

    def value_tree(self):
        if self.expired:
            return self.data.value_tree()
        ret = Traversable()
        if self.parent_traversable.is_leaf():
            nodepath = self.parent_traversable.full_name()
            node = self
            ret[nodepath] = node.data
        for child in self.parent_traversable.traverse(True):
            nodepath = child.full_name()
            node = child.data
            ret[nodepath] = node.data
        return ret

    def expire(self,newnode):
        if not isinstance(newnode,Node):
            raise Exception("To expire this node, it must point to a different Node object.")
        if isinstance(newnode,ThrowawayNodeWrapper):
            raise Exception("Expired Node objects cannot point to ThrowawayNodeWrapper objects.")
        self.expired = True
        del self.value
        self.data = newnode
        del self.lookup_identifier

    def new_value(self):
        if self.expired:
            return self.data.value
        try:
            if self.parent_traversable.is_leaf():
                ret = self.data.value
                # This allows the merging of subregions when a Conditional object
                # returns a Region object
                if isinstance(ret, Types.get_global_type("Region")):
                    print("merging into {}".format(repr(self)))
                    # self.remove()
                    # self.merge(type(ret),ret.flip_args,ret.flip_kwargs)
                    self.merge(ret)
                    return self.solidify()
                else:
                    return ret
            else:
                return self.solidify()
        except FailedNode as e:
            raise FailedNode(str(e)) from e
            # failednode = str(e)
        except Exception as e:
            raise FailedNode(self.parent_traversable.full_name()) from e

    def match_consume(self,dataobj):
        # if self.expired:
        #     return self.data.match_validate(dataobj)
        return self.data.match_consume(dataobj)

    def match_validate(self,dataobj):
        # if self.expired:
        #     return self.data.match_validate(dataobj)
        return self.data.match_validate(dataobj)

    def remove(self):
        if self.expired:
            return self.data.remove()
        for child in self.parent_traversable.children(False):
            self.parent_traversable.remove(child)
        self.parent_traversable.data = None
        self.parent_traversable.phantom = True

    def is_indeterminate(self):
        return self.attribute_resolved("data")

    def merge(self, newvalue):
        if self.expired:
            return self.data.merge(newvalue)
        parse_mode = self.parent_region.parse_mode
        staging_mode = self.parent_region.staging_mode
        parsingeventloop = self.parent_region.parsingeventloop

        regionclass = type(newvalue)
        old_merge_predicate = regionclass.__merge_predicate__
        regionclass.__merge_predicate__ = self.parent_traversable

        Bregion = regionclass(*newvalue.flip_args, **newvalue.flip_kwargs)
        Bregion.parse_mode = parse_mode
        Bregion.parsingeventloop = parsingeventloop
        if parse_mode:
            if staging_mode:
                Bregion.do_parse_staging()
            else:
                Bregion.do_parse()
        else:
            Bregion.do_generate() #Bregion.generate()

        regionclass.__merge_predicate__ = old_merge_predicate

    def merge_two_independent_regions(self, region):
        if self.expired:
            return self.data.merge_two_independent_regions(region)
        if not isinstance(region,Types.get_global_type("Region")):
            raise Exception("merge() takes a Region instance")

        B = region.tree

        # Merging B into A. For each node in B:
        #   1. If the B node exists already in A:
        #      1. If the B node is phantom (i.e. the node was referenced from B but never assigned a value)
        #         1. Expire the B node and update the .data of the B node to point to the A node
        #      2. If the B node is non-phantom (i.e. the node was assigned a value in B)
        #         1. Expire the A node and update the .data of the A node to point to the B node
        #         2. Ensure that the .phantom attribute of the A node's Traversable is False
        #   2. If the B node does not already exist in A:
        #      1. Create the A node
        #      2. If the B node is phantom (i.e. the node was referenced from B but never assigned a value)
        #         1. Expire the B node and update the .data of the B node to point to the A node
        #      3. If the B node is non-phantom (i.e. the node was assigned a value in B)
        #         1. Expire the A node and update the .data of the A node to point to the B node
        #         2. Ensure that the .phantom attribute of the A node's Traversable is False
        #         3. Add the A node to the .order attribute of its parent Traversable

        # todo: this is an inefficient implementation and should be optimized.
        #       Preferably, the merge should be done starting from the deepest modified node.
        A = self.parent_region

        # todo: investigate potentially merging these two loops so traverse() is only
        #       called once.

        # First, iterate through all the ordered (non-phantom) nodes in B.
        for Btrav in B.traverse(True):
            Bnode = Btrav.data

            # This line gets the already-existing A node if the B node exists in A, otherwise
            # it makes a new phantom node. That is, in branch 1 it gets the already-existing
            # A node, and in branch 2 it does the action "Create the A node" specified in 2.1.
            # Region.__setitem__ also adds the new A node to the appropriate .order list as
            # specified in 2.3.3.
            Anode = A.__setitem__(Btrav.full_name(),Bnode)
            Anode.expire(Bnode)                         # as in 1.2.1 and 2.3.1
            Anode.parent_traversable.phantom = False    # as in 1.2.2 and 2.3.2

        # Then, iterate through all the unordered (phantom) nodes in B.
        for Btrav in B.traverse(False):
            if not Btrav.phantom:
                continue
            Bnode = Btrav.data
            if Bnode is None:
                continue

            # This line gets the already-existing A node if the B node exists in A, otherwise
            # it makes a new phantom node. That is, in branch 1 it gets the already-existing
            # A node, and in branch 2 it does the action "Create the A node" specified in 2.1
            Anode = A[Btrav.full_name()]
            Bnode.expire(Anode)             # as in 1.1.1 and 2.2.1

    _show_expired_nodes = False
    def __repr__(self):
        ret = f"{self.__class__.__name__}({self.lookup_identifier})"
        if self.expired:
            if self._show_expired_nodes:
                ret = "Expired"+ret+"->"
            else:
                ret = ""
            return ret+repr(self._data)
        if self.parse_mode:
            if not self.attribute_resolved("value"):
                ret += f"[{self._value}]"
            else:
                ret += f"[{self._data}]"
        else:
            ret += f"[{self._data}]"
        if self.parent_traversable.phantom:
            return "Phantom"+ret
        return ret

    def __oprepr__(self):
        if self.expired:
            return self._data.__oprepr__()
        return self.parent_traversable.full_name()

    def __getitem__(self,identifier):
        if self.expired:
            return self.data.__getitem__(identifier)
        oldbase = self.parent_region.base
        self.parent_region.base = self.parent_traversable
        ret = self.parent_region[identifier]
        self.parent_region.base = oldbase
        return ret

    def __setitem__(self,identifier,newvalue):
        if self.expired:
            return self.data.__setitem__(identifier,newvalue)
        oldbase = self.parent_region.base
        self.parent_region.base = self.parent_traversable
        self.parent_region[identifier] = newvalue
        self.parent_region.base = oldbase

class ThrowawayNodeWrapper(Node):
    parent_traversable = None
    # parent_region parameter is inherited
    expired = True

    lookup_identifier = Parameter(typing=[str], immutable=True)

    def _get_data_from_lookup_identifier(self):
        return self.parent_region._get_node_from_identifier(self.lookup_identifier)

    data = CachedProperty(_get_data_from_lookup_identifier,typing=[Types.get_global_type("Node")])

    __transparently_dereference_for_user__ = True

    def give_wrapped_node_object(self):
        node = self.data
        while isinstance(node,ThrowawayNodeWrapper):
            node = node.data
        return node

    def give_absolute_lookup_identifier(self):
        return self.give_wrapped_node_object().lookup_identifier

    def update_reference(self):
        del self.data
        return self.data

    def __deepcopy__(self,memodict):
        return ThrowawayNodeWrapper(self.parent_region,self.lookup_identifier)













