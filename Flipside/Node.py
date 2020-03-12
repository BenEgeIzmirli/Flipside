from Flipside.Traversable import Traversable
from Flipside.LazyClass import *
import Flipside.Types as Types
from Flipside.MagicMethods import IOPS_TO_OPS

class NodeMeta(LazyClassMeta, globaltype=True):
    def __new__(mcs,name,bases,attrs,**kwargs):
        for attrname in IOPS_TO_OPS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_iop(IOPS_TO_OPS[attrname])
        return LazyClassMeta.__new__(mcs,name,bases,attrs,**kwargs)

    @classmethod
    def do_iop(mcs,funcname):
        def lazy_do_iop(self,*args):
            if self.solidified["value"]:
                self._value = mcs.do_constraining_operation(funcname)(self,*args)
                return self
            op = Op(self._data,funcname,*args)
            self.data = op
            return op
        return lazy_do_iop

class Node(LazyWrapper, metaclass=NodeMeta, globaltype=True):

    parent_traversable = Parameter()
    parent_region = Parameter()
    data = Parameter(default=None)
    expired = Parameter(default=False)

    def new_value(self):
        if self.parent_traversable.is_leaf() or self.expired:
            ret = self.data
            # This allows the merging of subregions when a Conditional object
            # returns a Region object
            if isinstance(ret,Types.get_global_type("Region")):
                print("merging into {}".format(repr(self)))
                #self.remove()
                #self.merge(type(ret),ret.flip_args,ret.flip_kwargs)
                self.merge(ret)
            else:
                return ret
        return self.solidify()

    def bitlength(self):
        if self.parent_traversable.is_leaf() or self.expired:
            return self._data.length
        ret = 0
        for node in self.parent_traversable.traverse(True):
            if node.is_leaf() or node.expired:
                ret += node.length
        return ret

    def is_numeric(self):
        if self.parent_traversable.is_leaf() or self.expired:
            return self._data.is_numeric()
        return False

    def solidify(self):
        return self.parent_region._getdataobj(self.parent_traversable)

    def do_match(self,dataobj):
        if self.parent_traversable.is_leaf() or self.expired:
            ret = self._data.match(dataobj)
            return (self._data._match,ret.length)
        length = 0
        for child in self.parent_traversable.traverse(True):
            childmatch = child.data.match(dataobj[length:])
            print(child,childmatch)
            if childmatch.length is None:
                return None
            length += childmatch.length
        return (dataobj[:length],length)

    def _transfer_match_result_recursive(self):
        if self.parent_traversable.is_leaf() or self.expired:
            self._data._value = self._data._match
            self._data.solidified["value"] = True
        for child in self.parent_traversable.traverse(True):
            child.data._transfer_match_result_recursive()

    def value_tree(self):
        ret = Traversable()
        if self.parent_traversable.is_leaf() or self.expired:
            nodepath = self.parent_traversable.full_name()
            node = self
            ret[nodepath] = node.data
        for child in self.parent_traversable.traverse(True):
            nodepath = child.full_name()
            node = child.data
            ret[nodepath] = node.data
        return ret

    def expire(self,newnode):
        assert isinstance(newnode,Node)
        self.expired = True
        self.solidified["length"] = False
        self.solidified["value"] = False
        self.data = newnode

    @property
    def value(self):
        try:
            return super()._getvalue()
        except FailedNode as e:
            raise FailedNode(str(e)) from e
            # failednode = str(e)
        except Exception as e:
            raise FailedNode(self.parent_traversable.full_name()) from e
        # raise FailedNode(failednode)

    def remove(self):
        for child in self.parent_traversable.children(False):
            self.parent_traversable.remove(child)
        self.parent_traversable.data = None
        self.parent_traversable.phantom = True

        self.data = None

    @property
    def length(self):
        try:
            return super()._getlength()
        except FailedNode as e:
            raise FailedNode(str(e)) from e
            # failednode = str(e)
        except Exception as e:
            raise FailedNode(self.parent_traversable.full_name()) from e
        # raise FailedNode(failednode)

    def merge(self, newvalue, matching_dataobj=None):
        regionclass = type(newvalue)
        old_merge_predicate = regionclass.__merge_predicate__
        regionclass.__merge_predicate__ = self.parent_traversable
        Bregion = regionclass(*newvalue.flip_args, **newvalue.flip_kwargs)
        Bregion.matching_dataobj = matching_dataobj
        Bregion.generate()
        regionclass.__merge_predicate__ = old_merge_predicate

    def merge_two_independent_regions(self, region):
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
        ret = "Node({})".format(self.parent_traversable.full_name())
        if self.expired:
            if self._show_expired_nodes:
                ret = "Expired"+ret+"->"
            else:
                ret = ""
            return ret+repr(self._data)
        ret += "[{}]".format(repr(self._data))
        if self.parent_traversable.phantom:
            return "Phantom"+ret
        return ret

    def __oprepr__(self):
        return self.parent_traversable.full_name()

    def __getitem__(self,identifier):
        oldbase = self.parent_region.base
        self.parent_region.base = self.parent_traversable
        ret = self.parent_region[identifier]
        self.parent_region.base = oldbase
        return ret

    def __setitem__(self,identifier,newvalue):
        oldbase = self.parent_region.base
        self.parent_region.base = self.parent_traversable
        self.parent_region[identifier] = newvalue
        self.parent_region.base = oldbase
