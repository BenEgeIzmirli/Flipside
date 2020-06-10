from Flipside.util.Traversable import Traversable
from Flipside.Interfaces.LazyContainer import LazyContainer
from Flipside.Interfaces.TransparentWrapper import TransparentWrapper
from Flipside.Interfaces.metainterfaces.Transparency import TransparencyConsumer
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from Flipside.Interfaces.Parseability import ParseabilityInterface
from Flipside.util.Data import *
import Flipside.util.Exceptions as Exceptions

__all__ = [
    "Node",
    "NodeWrapper"
]


class Node(LazyContainer,
           ParseabilityInterface,
           globaltype=True):

    proxytype_attrname = "data"

    parent_traversable = Parameter(typing=Traversable)

    # We keep the parent_region as an InstanceVariable instead of a Parameter to accommodate the unit tests.
    parent_region = InstanceVariable(typing=Types.get_global_type("Region"))

    data = InstanceVariable(typing=LazyContainer)

    expired = InstanceVariable(False,typing=bool)

    def expire(self,newnode):
        if not isinstance(newnode,Node):
            raise Exceptions.Node.NodeExpiry.ExpiryTypeException(
                f"It was attempted to expire this Node object to an object of type {type(newnode)}. To expire this " +
                "node, it must point to a different Node object."
            )
        if isinstance(newnode,NodeWrapper):
            raise Exceptions.Node.NodeExpiry.ExpiryToNodeWrapperException(
                "Expired Node objects cannot point to ThrowawayNodeWrapper objects."
            )
        self.expired = True
        del self.value
        self.data = newnode
        del self.lookup_identifier

    def tail_of_expiry_chain(self):
        node = self
        while node.expired:
            node = node.data
        return node

    def give_contained_object(self):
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

    def give_dataobj(self):
        if self.expired or self.parent_traversable.is_leaf():
            return self.data.give_dataobj()
        ret = Data()
        for child in self.parent_traversable.children(ordered=True):
            # The return value from give_dataobj() is supposed to be a Data() object, so we can just do a += here
            ret += child.give_dataobj()
        return ret

    def value_tree(self):
        if self.expired:
            return self.data.value_tree()
        ret = Traversable()
        if self.parent_traversable.is_leaf():
            nodepath = self.parent_traversable.full_name()
            node = self
            ret[nodepath] = node.data
        for child in self.parent_traversable.traverse(ordered=True):
            nodepath = child.full_name()
            node = child.data
            ret[nodepath] = node.data
        return ret

    def new_value(self):
        if self.expired:
            # All links of the expiry chain will contain the value of the contained object.
            return self.data.value
        try:
            if self.parent_traversable.is_leaf():
                ret = self.data.value
                regiontype = Types.get_global_type("Region")
                if not isinstance(regiontype,type):
                    # if we are here, regiontype must be a TypePromise object, so the Region object
                    # does not exist in the pseudo-global Types library namespace
                    return ret
                # This allows the merging of subregions when a Conditional object
                # returns a Region object
                if isinstance(ret, regiontype):
                    self.merge(ret)
                    return self.give_dataobj()
                else:
                    return ret
            else:
                return self.give_dataobj()
        except Exceptions.Node.FailedNodeException as e:
            raise Exceptions.Node.FailedNodeException(str(e)) from e
            # failednode = str(e)
        except Exception as e:
            raise Exceptions.Node.FailedNodeException(self.parent_traversable.full_name()) from e

    def match_consume(self,dataobj):
        # This if self.expired clause is unnecessary because if the Node is expired, its .data attribute is required
        # to point to a Node object, so just saying self.data.match_consume(dataobj) is intrinsically recursive.
        # if self.expired:
        #     return self.data.match_validate(dataobj)
        return self.data.match_consume(dataobj)

    def match_validate(self,dataobj):
        # This if self.expired clause is unnecessary because if the Node is expired, its .data attribute is required
        # to point to a Node object, so just saying self.data.match_consume(dataobj) is intrinsically recursive.
        # if self.expired:
        #     return self.data.match_validate(dataobj)
        return self.data.match_validate(dataobj)

    def remove(self):
        if self.expired:
            return self.data.remove()
        for child in self.parent_traversable.children(ordered=False):
            self.parent_traversable.remove(child)
        self.parent_traversable.data = None
        self.parent_traversable.phantom = True

    @property
    def is_indeterminate(self):
        return self.attribute_resolved("data")

    _show_expired_nodes = False
    def __repr__(self, suppress_errors=True):
        try:
            ret = f"{self.__class__.__name__}({self.lookup_identifier})"
        except Exceptions.ManagedParameterClass.InstanceVariable.UnassignedValueException:
            ret = f"{self.__class__.__name__}([Error printing lookup identifier])"
        if self.expired:
            if self._show_expired_nodes:
                ret = "Expired"+ret+"->"
            else:
                ret = ""
            return ret+repr(self.data)
        if self.parse_mode:
            if self.attribute_resolved("value"):
                ret += f"[{self.value}]"
            else:
                ret += f"[{self.data}]"
        else:
            ret += f"[{self.data}]"
        if self.parent_traversable.phantom:
            return "Phantom"+ret
        return ret

    def __oprepr__(self):
        if self.expired:
            return self.data.__oprepr__()
        return self.lookup_identifier


class NodeWrapper(Node, TransparentWrapper, globaltype=True):

    expired = True
    lookup_identifier = InstanceVariable(typing=str, immutable=True)

    def __mpc_init__(self):
        self.lookup_identifier = self.parent_traversable.full_name()

    def _get_referenced_node_object(self):
        return self.parent_traversable.root()[self.lookup_identifier].data
    data = CachedProperty(_get_referenced_node_object, typing=Node)

    # NodeWrapper objects can hold references to other NodeWrapper objects.
    def give_wrapped_node_object(self):
        node = self.data
        while isinstance(node, NodeWrapper):
            node = node.data
        return node

    def give_absolute_lookup_identifier(self):
        return self.give_wrapped_node_object().lookup_identifier

    # This function first clears the cached value of self.data, if any, then generates a new value for self.data,
    # since accessing self.data (in the "return self.data" line) implicitly calls _get_referenced_node_object().
    def update_reference(self):
        del self.data
        return self.data













