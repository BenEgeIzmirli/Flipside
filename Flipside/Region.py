from Flipside.Traversable import Traversable, Token
from Flipside.Data import Data
from Flipside.LazyClass import *
from Flipside.DataClasses import UInt,Bytes
from Flipside.MagicMethods import IOPS_TO_OPS
from Flipside.Config import Config
from Flipside.Stats import *
from Flipside.Interfaces import Deepcopiable
import logging
import sys
import random

class NodeMeta(LazyClassMeta):
    def __new__(mcs,name,bases,attrs):
        for attrname in IOPS_TO_OPS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_iop(IOPS_TO_OPS[attrname])
        return LazyClassMeta.__new__(mcs,name,bases,attrs)

    @classmethod
    def do_iop(mcs,funcname):
        def lazy_do_iop(self,*args):
            if self.solidified:
                self._value = mcs.do_constraining_operation(funcname)(self,*args)
                return self
            op = Op(self._data,funcname,*args)
            self.data = op
            return op
        return lazy_do_iop

class Node(LazyWrapper,metaclass=NodeMeta):
    argspec = (
        ("parent_traversable","parent_region"),
        (
            ("data",None),
        )
    )
    def new_value(self):
        if self.parent_traversable.is_leaf():
            return self.data
        return self.parent_region._getdataobj(self.parent_traversable)

    def solidify(self):
        return self.parent_region._getdataobj(self.parent_traversable)

    @property
    def value(self):
        try:
            return super()._getvalue()
        except FailedNode as e:
            failednode = str(e)
        except Exception as e:
            raise FailedNode(self.parent_traversable.full_name()) from e
        raise FailedNode(failednode)

    def __repr__(self):
        #return "Node({})[{}])".format(self.parent_traversable.full_name(),repr(getattr(self,"__data")))
        return repr(self._data)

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


# class RegionMeta(type):
#     def __new__(mcs,name,bases,attrs,locs=None,globs=None):
#         if "flip" not in attrs:
#             raise Exception("No flipfunction specified. Please implement flip(self) in Region subclasses.")
#
#         # print("\n\n\n###########222\n\n")
#         # flip = attrs["flip"]
#         # print(dir(flip))
#         # print(flip)
#         # if globs is not None:
#         #     print(globs)
#         #     print("MySubRegion" in globs)
#         # print("\n\n\n###########222\n\n")
#         lines = inspect.getsource(attrs["flip"]).split("\n")
#         strip_chars = len(re.match(r'(\s*)', lines[0]).group(0))
#         flipstr = lines[0][strip_chars:]+"\n"
#         for line in lines[1:]:
#             if not line.strip():
#                 continue
#             whitespace = re.match(r'(\s*)',line).group(0)[strip_chars:]
#             flipstr += whitespace + "globals()[\"_DATACLASS_ID\"] = {}\n".format(random.randint(0,2**32))
#             flipstr += whitespace + "print(\"ayy lmao\")\n"
#             flipstr += line[strip_chars:] + "\n"
#         print(flipstr)
#
#         if globs is not None and locs is not None:
#             exec(flipstr,globs,locs)
#             attrs["flip"] = locs["flip"]
#         else:
#             print("asdf")
#             exec(flipstr,attrs["flip"].__globals__)
#             attrs["flip"] = attrs["flip"].__globals__["flip"]
#         return type.__new__(mcs,name,bases,attrs)

# By subclassing Bytes instead of LazyClass, we utilize Bytes as a
# BaseClass, allowing Xref objects to masquerade as Bytes objects
# and be added to Data objects.
class Xref(Bytes):
    __is_xref_object__ = True
    argspec = (("region",),())
    def new_value(self):
        self.region.generate()
        return self.region.dataobj.tobytes()

class RegionTraversable(Traversable):
    def _getdata(self):
        return self._data
    def _setdata(self,newval):
        assert newval is None or isinstance(newval,LazyClass)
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

class RegionMeta(type):
    def __new__(mcs,name,bases,attrs):
        mcs.process_configvars(attrs)
        return type.__new__(mcs,name,bases,attrs)

    @staticmethod
    def process_configvars(attrs):
        config = {}
        for configname in Config.__all__:
            if configname in attrs:
                config[configname] = attrs[configname]
        attrs["config_delta"] = config

    @staticmethod
    def trace(name, func):
        def tracer(frame, event, arg):
            if event == "line":
                funcname = frame.f_code.co_name
                if funcname == name:
                    filename = frame.f_code.co_filename
                    lineno = frame.f_lineno
                    # print("line: ", lineno)
                    # print("file: ", filename)
                    # print("hash: {}".format(hash("{}:{}".format(filename, frame.f_lineno))))
            return tracer
        def trace_wrapper(self, *args, **kwargs):
            sys.settrace(tracer)
            ret = func(self, *args, **kwargs)
            sys.settrace(None)
            return ret

        return trace_wrapper

class Region(metaclass=RegionMeta):
    # Because of Python's import system, I can't do isinstance(obj,Region) in
    # the LazyClass.py file. So, instead of that, I just check for the presence
    # of this flag instead.
    __is_region_object__ = True

    # Again, Python's import system sucks so I have to do this to pass the Xref
    # class definition over to the LazyClass module.
    __xref_class__ = Xref

    traversable_class = RegionTraversable

    def __new__(cls,*args,**kwargs):
        if not hasattr(cls,"tree"):
            cls.tree = cls.traversable_class()
            cls.solidified = [False]
        return object.__new__(cls)
    
    def __init__(self,*args,**kwargs):
        if self.solidified[0]:
            self.tree = self.traversable_class()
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
        node = trav.data
        if isinstance(newvalue,LazyWrapper):
            if newvalue is node:
                return
            else:
                newvalue.replace_all(node,node._data)
        node.data = newvalue
        node.solidified = False
        if isinstance(newvalue, Region):
            newvalue.tree = self.tree
            newvalue.base = trav
            newvalue.do_flip()
            if not len(trav.order):
                trav.phantom = True
        elif not isinstance(newvalue,LazyClass):
            raise Exception("Values must either be a Region object or a LazyClass object.")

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

    def flip(self,*args,**kwargs):
        raise NotImplementedError()

    def mangle(self):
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


