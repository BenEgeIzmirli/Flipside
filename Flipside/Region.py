from Flipside.Traversable import Traversable, Token
from Flipside.Data import Data
from Flipside.LazyClass import *
from Flipside.DataClasses import UInt,Bytes
from Flipside.MagicMethods import IOPS_TO_OPS
from Flipside.Stats import *
import Flipside.Types as Types
from Flipside.Config import Config, DefaultConfig
import numpy as np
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

    parent_traversable = Parameter()
    parent_region = Parameter()
    data = Parameter(default=None)
    expired = Parameter(default=False)

    def new_value(self):
        if self.parent_traversable.is_leaf() or self.expired:
            ret = self.data
            # This allows the merging of subregions when a Conditional object
            # returns a Region object
            if isinstance(ret,Region):
                self.merge(ret)
            else:
                return ret
        ret = self.solidify()
        return ret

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

    def do_match(self,dataobj,strict=True):
        if self.parent_traversable.is_leaf() or self.expired:
            ret = self._data.match(dataobj,strict=strict)
            return (self._data._match,ret.length)
        length = 0
        for child in self.parent_traversable.traverse(True):
            childmatch = child._data.match(dataobj[length:], strict=strict)
            if childmatch.length is None:
                return None
            length += childmatch.length
        return (dataobj[:length],length)

    def match(self, dataobj, strict=True):
        ret = super().match(dataobj, strict=strict)
        if not ret.successful():
            self.parent_region.failed_node_chain.insert(0,self)#self.parent_traversable.full_name())
        return ret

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
            ret = super()._getvalue()
            return ret
        except FailedNode as e:
            raise FailedNode(str(e)) from e
        except Exception as e:
            raise FailedNode(self.parent_traversable.full_name()) from e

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

    def merge(self, newvalue):
        regionclass = type(newvalue)
        old_merge_predicate = regionclass.__merge_predicate__
        regionclass.__merge_predicate__ = self.parent_traversable
        Bregion = regionclass(*newvalue.flip_args, **newvalue.flip_kwargs)
        Bregion.generate()
        regionclass.__merge_predicate__ = old_merge_predicate

    def merge_two_independent_regions(self, region):
        if not isinstance(region,Region):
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


# todo: investigate whether this subclassing is necessary.
# By subclassing Bytes instead of LazyClass, we utilize Bytes as a
# base class, allowing Xref objects to masquerade as Bytes objects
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
    #
    # def _get_failed_node_chain(self):
    #     print("getting failed_node_chain")
    #     return self._failed_node_chain
    #
    # def _set_failed_node_chain(self, newvalue):
    #     print("setting failed_node_chain")
    #     self._failed_node_chain = newvalue
    #
    # failed_node_chain = property(_get_failed_node_chain, _set_failed_node_chain)

    def __init__(self, *args, **kwargs):
        self.flip_args = args
        self.flip_kwargs = kwargs
        # self.matching_dataobj = None
        self.initialize_tree()
        self.last_match = None
        self.failed_node_chain = []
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

    def do_flip(self,mangle_structure=False):
        self.flip(*self.flip_args,**self.flip_kwargs)
        if mangle_structure:
            self.mangle_structure()

    def generate(self):
        self.failed_node_chain = []
        self.do_flip(True)
        if self.__merge_predicate__ is not None:
            self.tree = self.tree.root()
            self.base = self.tree

    def flip(self,*args,**kwargs):
        raise NotImplementedError()

    def calculate_config_through_bisection(self, strict=True, num_iterations=3, starting_num_iterations_per_round=100):
        # Algorithm is as follows:
        #    1. obtain value for num_iterations from function call arguments, then enumerate
        #           Config params with "_STRICTNESS" in the name
        #    2. one by one, set the strictnesses of the params to -1 to determine which are
        #           unused, and call the number of utilized strictness params Ns
        #       - since we want 50% of the generated values to parse successfully, we want
        #             each strictness param to generate non-parseable values 0.5**(1/Ns)
        #             percent of the time; set IDEAL_PARSE_SUCCESS_PERCENTAGE=0.5**(1/Ns)
        #    3. for each strictness param, initialize the param value S as the param's default
        #           value, set the iteration I as 0, and while I<num_iterations, loop as follows:
        #      A. set HONING_PRECISION_DIVISOR=10**I,
        #             NUM_ITERATIONS_PER_ROUND=100*HONING_PRECISION_DIVISOR,
        #             HONE_IN_SUCCESS_PERCENTAGE_DELTA=(1-IDEAL_PARSE_SUCCESS_PERCENTAGE)/sqrt(HONING_PRECISION_DIVISOR),
        #             PARAM_VALUE_DELTA=0.1/HONING_PRECISION_DIVISOR,
        #             and previous_strictness_value_was=None
        #      B. initialize S=0, then generate and then parse NUM_ITERATIONS_PER_ROUND times, and count
        #             the number of parsing successes as a percentage called parse_success_percentage
        #      C. if parse_success_percentage > IDEAL_PARSE_SUCCESS_PERCENTAGE+HONE_IN_SUCCESS_PERCENTAGE:
        #        a. if previous_strictness_value_was=="low", set previous_strictness_value_was=None,
        #               increment I, and continue to the next iteration of the loop
        #        b. otherwise, the strictness value is too high, so set previous_strictness_value_was="high",
        #             decrease S by PARAM_VALUE_DELTA, and continue to the next iteration of the loop
        #      D. elif parse_success_percentage < IDEAL_PARSE_SUCCESS_PERCENTAGE-HONE_IN_SUCCESS_PERCENTAGE:
        #        a. if previous_strictness_value_was=="high", set previous_strictness_value_was=None,
        #               increment I, and continue to the next iteration of the loop
        #        b. otherwise, the strictness value is too low, so set previous_strictness_value_was="low",
        #             increase S by PARAM_VALUE_DELTA, and continue to the next iteration of the loop
        #      E. else, S is in the "sweet spot", so increment I, and continue to the next iteration of the loop

        print("\nEvaluating optimal strictness parameter configuration through bisection...\n")
        strictness_params = {attrname:getattr(DefaultConfig,attrname) for attrname in dir(DefaultConfig) if "_STRICTNESS" in attrname}
        utilized_strictness_params = strictness_params.copy()
        for param_name, param_default_value in strictness_params.items():
            print(f"Evaluating {param_name} for utilization...")
            with Config(**{param_name:-1}):
                self.generate()
                param_is_utilized = False
                for I in range(starting_num_iterations_per_round):
                    self.mangle_values()
                    if self.parse(self.dataobj.tobytes(), strict=strict) is None:
                        param_is_utilized = True
                        break
                if not param_is_utilized:
                    del utilized_strictness_params[param_name]
        print(f"\nUtilized strictness parameters: {list(utilized_strictness_params.keys())}\n")

        previous_strictness_value_was = None
        final_strictness_values = utilized_strictness_params.copy()
        IDEAL_PARSE_SUCCESS_PERCENTAGE = 0.5 ** (1 / len(utilized_strictness_params))
        for param_name, param_default_value in utilized_strictness_params.items():
            S = 0.
            I = 0
            previous_strictness_value_was=None
            import time
            # todo: replace this with Euler or Newton intercept finding algorithm?
            while I<num_iterations:
                HONING_PRECISION_DIVISOR=10**I
                NUM_ITERATIONS_PER_ROUND=100*HONING_PRECISION_DIVISOR
                HONE_IN_SUCCESS_PERCENTAGE_DELTA=(1-IDEAL_PARSE_SUCCESS_PERCENTAGE)/np.sqrt(HONING_PRECISION_DIVISOR)
                PARAM_VALUE_DELTA=0.1/HONING_PRECISION_DIVISOR

                parse_success = []
                start_time = time.time()
                with Config(**{param_name:S}):
                    self.generate()
                    for i in range(NUM_ITERATIONS_PER_ROUND):
                        self.mangle_values()
                        parse_success.append(self.parse(self.dataobj.tobytes(), strict=strict) is not None)
                operation_seconds = "{:07.3f}".format(time.time() - start_time)
                parse_success_percentage = len(list(filter(None, parse_success))) / len(parse_success)
                print((f"Optimizing... {param_name}={{:0{num_iterations+2}.{num_iterations}f}}, " +\
                       f"parse_success_percentage={{:0{num_iterations+2}.{num_iterations}f}}, "+\
                       f"goal_percentage={{:0{num_iterations+2}.{num_iterations}f}}, " +\
                       f"previous_strictness_value_was={previous_strictness_value_was}, " +\
                       f"seconds_spent={operation_seconds}, " +\
                       f"num_iterations={NUM_ITERATIONS_PER_ROUND}").format(
                    S, parse_success_percentage, IDEAL_PARSE_SUCCESS_PERCENTAGE
                ))

                if parse_success_percentage > IDEAL_PARSE_SUCCESS_PERCENTAGE + HONE_IN_SUCCESS_PERCENTAGE_DELTA:
                    if previous_strictness_value_was == "low":
                        previous_strictness_value_was = None
                        I += 1
                        continue
                    previous_strictness_value_was = "high"
                    S -= PARAM_VALUE_DELTA
                    continue
                elif parse_success_percentage < IDEAL_PARSE_SUCCESS_PERCENTAGE - HONE_IN_SUCCESS_PERCENTAGE_DELTA:
                    if previous_strictness_value_was == "high":
                        previous_strictness_value_was = None
                        I += 1
                        continue
                    previous_strictness_value_was = "low"
                    S += PARAM_VALUE_DELTA
                    continue
                else:
                    previous_strictness_value_was = None
                    I += 1
                    continue
            final_strictness_values[param_name] = S
            print(f"Optimal {param_name}: {S}")
        print(f"\nConfig({','.join(['{}={}'.format(k,v) for k,v in final_strictness_values.items()])})\n")


        print(final_strictness_values)


    def match(self,bytesobj,node=None, strict=True):
        d = Data()
        d.add(bytesobj)

        # enable forced matching mode on all Node objects in this tree
        for child in self.tree.traverse(True):
            childnode = child.data
            childnode._force_matching_mode = True

        if node is None:
            node = self["/"]
        ret = node.match(d, strict=strict)
        self.last_match = ret

        # disable forced matching mode on all Node objects in this tree
        for child in self.tree.traverse(True):
            childnode = child.data
            childnode._force_matching_mode = False

        return ret

    def parse(self,bytesobj,strict=True):
        self.failed_node_chain = []
        matchresult = self.match(bytesobj, strict=strict)
        if not matchresult.successful():
            # todo: replace with ParseFailedException
            return None
        if matchresult.length != len(bytesobj)*8:
            return None
        self["/"]._transfer_match_result_recursive()
        return self["/"].value_tree()

    def bitlength(self):
        ret = 0
        for child in self.tree.traverse(True):
            ret += child.data.bitlength()
        return ret

    def __repr__(self):
        ret = self.__class__.__name__
        args = ",".join([repr(arg) for arg in self.flip_args])
        kwargs = ",".join([argname+"="+repr(kwarg) for argname,kwarg in self.flip_kwargs.items()])
        return ret + "({})".format(",".join(list(filter(None,[args,kwargs]))))

    def mangle_values(self):
        for child in self.tree.traverse(True):
            childnode = child.data
            childobj = childnode._data
            childobj.solidified["value"] = False
            #childnode._data._value = childnode._data._getvalue()
            childobj._getvalue(ignore_match=True)


    # todo: move this to Node
    # todo: the logic in the move_swap and move_randomly operations sometimes causes an infinite hang...
    def mangle_structure(self):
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

        print(all_nodes)

        indices = ModificationIndices(len(all_nodes),Config.TREE_MANGLE_STRICTNESS)
        for index in indices:
            trav_index = index%len(all_nodes)
            trav = all_nodes[trav_index]
            op = Choose(Config.TREE_MANGLE_OPERATIONS)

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
                with Config(NUMBER_LEAN=1.):
                    for i in range(UInt(4)):
                        newtrav = trav.deepcopy()
                        trav_parent[newtrav.token.tag + ":"] = newtrav
                        if do_update:
                            trav_parent.order.insert(trav_index,newtrav.token)
                            del trav_parent.order[-1]

            elif op == "duplicate_randomly":
                logging.debug("duplicate_randomly")
                if trav.parent is None:
                    continue
                with Config(NUMBER_LEAN=1.):
                    for i in range(UInt(4)):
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
                try:
                    ret.add(node)
                except Exception as e:
                    raise FailedNode(travobj.full_name()) from e
        self.solidified[0] = True
        return ret
    dataobj = property(fget=_getdataobj)


