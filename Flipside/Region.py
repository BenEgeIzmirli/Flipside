from Flipside.Traversable import Traversable, Token
from Flipside.Data import Data
from Flipside.Node import Node
from Flipside.LazyClass import *
from Flipside.DataClasses import UInt,Bytes
from Flipside.Stats import *
import Flipside.Types as Types
import logging
import random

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

class Region(Types.FlipsideObject, globaltype=True):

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

    def __init__(self, *args, **kwargs):
        self.flip_args = args
        self.flip_kwargs = kwargs
        # self.matching_dataobj = None
        self.initialize_tree()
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
            node.merge(newvalue)
        elif not isinstance(newvalue, Types.get_global_type("LazyClass")):
            raise Exception("Values must either be a Region object or a LazyClass object.")
        #
        # if self.matching_dataobj is not None:
        #     matchobj = self.match(self.matching_dataobj,node)
        #

        return node

    def initialize_tree(self):
        self.solidified = [False]
        if self.__merge_predicate__ is not None:
            self.tree = self.__merge_predicate__
        else:
            self.tree = self.traversable_class()
        self.base = self.tree

    def do_flip(self,mangle=False):
        self.flip(*self.flip_args,**self.flip_kwargs)
        if mangle:
            self.mangle()

    def generate(self):
        self.do_flip(True)
        if self.__merge_predicate__ is not None:
            self.tree = self.tree.root()
            self.base = self.tree

    def flip(self,*args,**kwargs):
        raise NotImplementedError()

    def match(self,bytesobj,topnode=None):
        d = Data()
        d.add(bytesobj)

        if topnode is None:
            topnode = self["/"]

        # enable forced matching mode on all Node objects in this tree
        for child in topnode.parent_traversable.traverse(True):
            node = child.data
            node._force_matching_mode = True

        ret = topnode.match(d)

        # disable forced matching mode on all Node objects in this tree
        for child in topnode.parent_traversable.traverse(True):
            node = child.data
            node._force_matching_mode = False

        return ret

    # the do_match interface will need to be replaced with two functions, match_consume
    # and match_validate. The reason for this is that forward references in matching mode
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

    def parse(self,bytesobj):
        matchresult = self.match(bytesobj)
        if matchresult.length is None:
            raise ParseFailedException("failed to parse data with this data model.")
        if matchresult.length != len(bytesobj)*8:
            raise ParseFailedException("incomplete match: length of match {} was different than length of input data {}".format(
                matchresult.length, len(bytesobj)*8
            ))
        self["/"]._transfer_match_result_recursive()
        return self["/"].value_tree()

    def __repr__(self):
        ret = self.__class__.__name__
        args = ",".join([repr(arg) for arg in self.flip_args])
        kwargs = ",".join([argname+"="+repr(kwarg) for argname,kwarg in self.flip_kwargs])
        return ret + "({})".format(",".join(list(filter(None,[args,kwargs]))))

    # todo: move this to Node
    def mangle(self):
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


