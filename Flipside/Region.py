from Flipside.Traversable import Traversable, Token
from Flipside.Data import Data
from Flipside.LazyClass import *
from Flipside.DataClasses import UInt,Bytes
from Flipside.MagicMethods import IOPS_TO_OPS
from Flipside.Config import Config
from Flipside.Stats import *
import Flipside.Types as Types
import logging
import random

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
    #--------------------
    # Argspec

    parent_traversable = Parameter()
    parent_region = Parameter()
    data = Parameter(default=None)
    expired = Parameter(default=False)

    # End Argspec
    #--------------------

    def new_value(self):
        if self.parent_traversable.is_leaf() or self.expired:
            ret = self.data
            # This allows the merging of subregions when a Conditional object
            # returns a Region object
            if isinstance(ret,Region):
                print("merging into {}".format(repr(self)))
                #self.remove()
                self.merge(type(ret),ret.flip_args,ret.flip_kwargs)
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

    def merge(self,regionclass,flip_args=(),flip_kwargs={}):
        print("AAA merging into  {}".format(repr(self)))
        if not isinstance(regionclass,type):
            raise Exception("merge() takes a Region class definition, not an instantiated object.")
        if not issubclass(regionclass,Region):
            raise Exception("merge() requires a Region class definition as an argument.")

        # if not self.parent_traversable.phantom and self.parent_traversable.is_leaf():
        #     raise Exception("Failed to merge Region of type {} into node {} because it is a leaf node.".format(
        #         regionclass.__name__,self.parent_traversable.full_name()))

        # may need to subclass here... we'll see if anything goes wrong when I do it this way.
        # UPDATE: yeah, stuff goes wrong if I do this without subclassing. The issue arises when
        #    the user tries to merge a class definition that has previously been instantiated.
        #    Because the .tree attribute is set inside the __new__ function of the Region class,
        #    and because the __merge_predicate__ is only factored into the tree for merging at
        #    that point, the __merge_predicate__ is never factored into the tree if the .tree
        #    attribute is already set.
        # UPDATE2: not sure about the comment above. Stay tuned.
        # regionclass = type(regionclass.__name__,(regionclass,),{"__merge_predicate__":self.parent_traversable.full_name()})

        old_merge_predicate = regionclass.__merge_predicate__

        regionclass.__merge_predicate__ = self.parent_traversable.full_name()
        Bregion = regionclass(*flip_args,**flip_kwargs)
        Bregion.generate()
        B = Bregion.tree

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

            # This line gets the already-existing A node if the B node exists in A, otherwise
            # it makes a new phantom node. That is, in branch 1 it gets the already-existing
            # A node, and in branch 2 it does the action "Create the A node" specified in 2.1
            Anode = A[Btrav.full_name()]
            Bnode.expire(Anode)             # as in 1.1.1 and 2.2.1

        # At this point, B should be fully merged into A.

        regionclass.__merge_predicate__ = old_merge_predicate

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
        print("returning {}".format(repr(ret)))
        self.parent_region.base = oldbase
        return ret

    def __setitem__(self,identifier,newvalue):
        oldbase = self.parent_region.base
        self.parent_region.base = self.parent_traversable
        self.parent_region[identifier] = newvalue
        print("just set {} = {}".format(repr(self.parent_region[identifier]),repr(newvalue)))
        self.parent_region.base = oldbase


# todo: investigate whether this subclassing is necessary.
# By subclassing Bytes instead of LazyClass, we utilize Bytes as a
# BaseClass, allowing Xref objects to masquerade as Bytes objects
# and be added to Data objects.
class Xref(Bytes, inherit_parameters=False, globaltype=True):
    region = Parameter()

    def new_value(self):
        self.region.generate()
        return self.region.dataobj.tobytes()

    def bitlength(self):
        raise NotImplementedError()

class RegionTraversable(Traversable):
    def _getdata(self):
        return self._data
    def _setdata(self,newval):
        assert newval is None or isinstance(newval, Types.get_global_type("LazyClass"))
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

class RegionMeta(Types.FlipsideType, globaltype=True):
    def __new__(mcs,name,bases,attrs,**kwargs):
        mcs.process_configvars(attrs)
        return Types.FlipsideType.__new__(mcs,name,bases,attrs,**kwargs)

    @staticmethod
    def process_configvars(attrs):
        config = {}
        for configname in Config.__all__:
            if configname in attrs:
                config[configname] = attrs[configname]
        attrs["config_delta"] = config

class Region(Types.FlipsideObject, metaclass=RegionMeta, globaltype=True):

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

    def __new__(cls,*args,**kwargs):
        if not hasattr(cls,"tree"):
            cls.tree = cls.traversable_class()
            cls.solidified = [False]
        if cls.__merge_predicate__ is not None:
            cls.tree = cls.tree[cls.__merge_predicate__]
        return object.__new__(cls)
    
    def __init__(self,*args,**kwargs):
        if self.solidified[0]:
            self.tree = self.traversable_class()
            if self.__merge_predicate__ is not None:
                self.tree = self.tree[self.__merge_predicate__]
            self.solidified[0] = False
        self.flip_args = args
        self.flip_kwargs = kwargs
        self.base = self.tree
        super().__init__()

    def __getitem__(self,identifier):
        ret = self.base[identifier]
        if ret.data is None:
            ret.data = Node(ret,self)
        return ret.data

    def __setitem__(self,identifier,newvalue):
        trav = self.base[identifier]
        if trav.data is None:
            trav.data = Node(trav,self)
        # This call to __setitem__ may seem to do nothing, but
        # it actually adds the current node to the .order attribute
        # and allows various internal minutiae to be handled by
        # the Traversable class.
        trav.__setitem__("",trav.data)

        # Here we obtain the Node object that should end up containing
        # newvalue.
        node = trav.data

        # If we are trying to incorporate a LazyWrapper object, such as
        # a Node or an Op, there are a few edge cases that need to be
        # accounted for.
        if isinstance(newvalue, Types.get_global_type("LazyWrapper")):
            # This covers the case where the user attempts to assign
            # the value of the node to itself, for instance:
            #    self["a"] = self["a"]
            # Without this check, the line above deletes the "a" node's
            # data and causes it to be cylically dependent on itself.
            # We want it to behave like a no-op instead, so we return.
            if newvalue is node:
                return

            # todo: replace this with Node's .expire functionality
            # Now, we need to recurse through this node and all of its
            # dependencies, replacing references to the target node (the
            # one being assigned a new value) with the previous value
            # held by the target node. This covers the case where the
            # new value of the node depends on the old value of the node,
            # for instance:
            #    self["a"] = UInt(8,0)
            #    self["a"] += 1
            # or, equivalently:
            #    self["a"] = UInt(8,0)
            #    self["a"] = self["a"] + 1
            # this will result in an Op which will perform a delayed
            # __add__ magic method on the "a" node. Without the line
            # below, this would cause the "a" node to be cyclically
            # dependent on itself. Instead, the expected behavior is
            # for self["a"] to refer to the old node on the RHS of the
            # statement, and to the new node on the LHS.
            newvalue.replace_all(node,node._data)
        node.data = newvalue
        node.solidified = {"length":False,"value":False}
        if isinstance(newvalue, Region):

            #self.merge(type(ret), ret.flip_args, ret.flip_kwargs)


            # todo: UNCOMMENT THIS AND COMMENT THE REST OF THE IF STATEMENT BELOW
            #       IN ORDER TO SWITCH TO merge()
            #node.merge(type(newvalue), newvalue.flip_args, newvalue.flip_kwargs)

            # todo: replace this logic with a Node.merge() function call
            newvalue.tree = self.tree
            newvalue.base = trav
            newvalue.do_flip()
            if not len(trav.order):
                trav.phantom = True
        elif not isinstance(newvalue, Types.get_global_type("LazyClass")):
            raise Exception("Values must either be a Region object or a LazyClass object.")
        return node

    def do_flip(self,mangle=False):
        original_config = {name:getattr(Config,name) for name in self.config_delta}
        Config.sync(self.config_delta)
        self.config = Config.freeze()
        self.flip(*self.flip_args,**self.flip_kwargs)
        if mangle:
            self.mangle()
        Config.sync(original_config)

    def generate(self):
        self.do_flip(True)
        if self.__merge_predicate__ is not None:
            self.tree = self.tree.root()
            self.base = self.tree

    def flip(self,*args,**kwargs):
        raise NotImplementedError()

    def match(self,bytesobj):
        d = Data()
        d.add(bytesobj)

        # enable forced matching mode on all Node objects in this tree
        for child in self.tree.traverse(True):
            node = child.data
            node._force_matching_mode = True

        ret = self["/"].match(d)

        # disable forced matching mode on all Node objects in this tree
        for child in self.tree.traverse(True):
            node = child.data
            node._force_matching_mode = True

        return ret

    def parse(self,bytesobj):
        matchresult = self.match(bytesobj)
        if matchresult.length is None:
            # todo: replace with ParseFailedException
            return None
        if matchresult.length != len(bytesobj)*8:
            return None
        self["/"]._transfer_match_result_recursive()
        return self["/"].value_tree()

    def __repr__(self):
        ret = self.__class__.__name__
        args = ",".join([repr(arg) for arg in self.flip_args])
        kwargs = ",".join([argname+"="+repr(kwarg) for argname,kwarg in self.flip_kwargs])
        return ret + "({})".format(",".join(list(filter(None,[args,kwargs]))))

    def mangle(self):
        return
        if self.config.TREE_MANGLE_STRICTNESS == 1.0:
            return
        all_nodes = self.tree.traverse(True,True)
        if not len(all_nodes):
            return
        leaf_nodes = []
        body_nodes = []
        for trav in all_nodes:
            if trav.is_leaf():
                leaf_nodes.append(trav)
            else:
                body_nodes.append(trav)

        indices = ModificationIndices(len(all_nodes),Config.TREE_MANGLE_STRICTNESS)
        for index in indices:
            trav_index = index%len(all_nodes)
            trav = all_nodes[trav_index]
            op = self.config.TREE_MANGLE_OPERATIONS
            if op == "move_swap":
                logging.debug("move_swap")
                if len(all_nodes) == 1:
                    continue
                swap = trav
                while swap is trav:
                    swap = all_nodes[random.randint(0,len(all_nodes)-1)]
                swap_parent = swap.parent
                trav_parent = trav.parent
                if swap_parent is None or trav_parent is None:
                    continue
                swap_order_index = swap_parent.order.index(swap.token)
                trav_order_index = trav_parent.order.index(trav.token)
                swap_parent.remove(swap)
                trav_parent.remove(trav)
                swap.token = Token(swap.token.tag+":")#+str(swap_order_index))
                trav.token = Token(trav.token.tag+":")#+str(trav_order_index))
                swap_parent[trav.token.tag + ":"] = trav
                trav_parent[swap.token.tag + ":"] = swap
                del swap_parent.order[swap_parent.order.index(trav.token)]
                del trav_parent.order[trav_parent.order.index(swap.token)]
                swap_parent.order.insert(swap_order_index,trav.token)
                trav_parent.order.insert(trav_order_index,swap.token)
                swap.parent = trav_parent
                trav.parent = swap_parent

            elif op == "move_randomly":
                logging.debug("move_randomly")
                if len(all_nodes) == 1:
                    continue
                trav_parent = trav.parent
                if trav_parent is None:
                    continue
                new_parent = body_nodes[random.randint(0,len(body_nodes)-1)]
                new_index = random.randint(0,len(new_parent.order))
                trav_parent.remove(trav)
                new_parent[trav.token.tag + ":"] = trav
                if new_index != len(new_parent):
                    new_parent.order.insert(new_index,new_parent.order[-1])
                    del new_parent.order[-1]

            elif op == "duplicate_consecutive":
                logging.debug("duplicate_consecutive")
                trav_parent = trav.parent
                if trav_parent is None:
                    continue
                trav_index = trav_parent.order.index(trav.token)
                do_update = trav_index != len(trav_parent.order)-1
                for i in range(UInt(4,lean=-1)):
                    newtrav = trav.deepcopy()
                    trav_parent[newtrav.token.tag + ":"] = newtrav
                    if do_update:
                        trav_parent.order.insert(trav_index,newtrav.token)
                        del trav_parent.order[-1]

            elif op == "duplicate_randomly":
                logging.debug("duplicate_randomly")
                if trav.parent is None:
                    continue
                for i in range(UInt(4,lean=-1)):
                    newtrav = trav.deepcopy()
                    new_parent = body_nodes[random.randint(0,len(body_nodes)-1)]
                    new_index = random.randint(0,len(new_parent.order))
                    new_parent[newtrav.token.tag + ":"] = newtrav
                    if new_index != len(new_parent):
                        new_parent.order.insert(new_index,new_parent.order[-1])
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
    def _getdataobj(self,base=None):
        base = self.tree if base is None else base
        ret = Data()
        for travobj in base.traverse(True):
            node = travobj.data
            if travobj.is_leaf():
                ret.add(node)
        self.solidified[0] = True
        return ret
    dataobj = property(fget=_getdataobj)


