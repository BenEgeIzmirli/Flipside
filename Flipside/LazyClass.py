from Flipside.Exceptions import CyclicalDependencyError
from Flipside.MagicMethods import *

class LazyClassMeta(type):
    def __new__(mcs, name, bases, attrs):
        # if "argspec" in attrs and "greedy_argname" not in attrs:
        #     greedy_argname = None
        #     greedy_kwargname = None
        #     for i, argname, argdefault in enumerate(attrs["argspec"]):
        #         if len(argname) == 0:
        #             raise Exception("An argspec variable name cannot be zero length.")
        #         if argname[0] == "*":
        #             if len(argname) == 1:
        #                 raise Exception("\"*\" is not a valid variable name in an argspec.")
        #             if argname[1] != "*":
        #                 if greedy_argname is not None:
        #                     raise Exception("Can't have two greedy identifiers in the argspec: {} and {}".format(greedy_argname,argname))
        #                 if greedy_kwargname is not None:
        #                     raise Exception("Greedy args must come before greedy kwargs in the argspec.")
        #                 greedy_argname = argname
        #             else:
        #                 if len(argname) == 2:
        #                     raise Exception("\"**\" is not a valid variable name in an argspec.")
        #                 if greedy_kwargname is not None:
        #                     raise Exception("Can't have two greedy identifiers in the argspec: {} and {}".format(greedy_kwargname,argname))
        #                 greedy_kwargname = argname
        #     attrs["greedy_argname"] = greedy_argname
        #     attrs["greedy_kwargname"] = greedy_kwargname
        for attrname in LAZY_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_lazy_operation(attrname)
        for attrname in CONSTRAINING_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_constraining_operation(attrname)
        return type.__new__(mcs,name,bases,attrs)

    @classmethod
    def do_lazy_operation(mcs,funcname):
        if funcname in IOPS_TO_OPS:
            funcname = IOPS_TO_OPS[funcname]
        def lazy_do(self,*args):
            if self.solidified:
                self._value = mcs.do_constraining_operation(funcname)(self,*args)
                return self
            return Op(self,funcname,*args)
        return lazy_do

    @classmethod
    def do_constraining_operation(mcs,funcname):
        def do_now(self,*args):
            args = [arg.value if isinstance(arg,LazyClass) else arg for arg in args]
            return getattr(self.value,funcname)(*args)
        return do_now

class LazyClass(metaclass=LazyClassMeta):
    argspec = []

    # Any parameters passed to LazyClass's __new__ method will be applied as
    # lazy values, meaning that their value will not be queried until
    # absolutely necessary. For instance, if the kwargs passed to __new__ are
    # {"a":5,"b":UInt(8)}, then the implementer of the LazyClass interface
    # can simply refer to "a" and "b" as self.a and self.b in their
    # implementation of new_value(), and use their results as integers - there
    # is no need to do messy "if isinstance(self.b,LazyClass)" type logic in
    # new_value() because it is all done automatically in the LazyClass
    # interface.
    def __new__(cls,*args,**kwargs):
        if hasattr(cls,"parent_class"):
            cls = cls.parent_class

        all_kwargs = {}
        display_args = []
        display_kwargs = {}
        default_kwargs = []

        for i,tup in enumerate(cls.argspec):
            argname, argdefault = tup
            if i < len(args):
                all_kwargs[argname] = args[i]
                display_args.append(args[i])
            elif argname in kwargs:
                all_kwargs[argname] = kwargs[argname]
                display_kwargs[argname] = kwargs[argname]
            else:
                if argdefault is NotUsed: # rough hack for the Op class, please ignore
                    continue
                all_kwargs[argname] = argdefault
                default_kwargs.append(argname)

        name = "{}_".format(cls.__name__)
        bases = cls.__mro__
        orig_attrs = dict(cls.__dict__)
        new_attrs = {}
        new_attrs["parent_class"] = cls
        new_attrs["original_args"] = args
        new_attrs["original_kwargs"] = kwargs
        new_attrs["all_kwargs"] = all_kwargs
        new_attrs["display_args"] = display_args
        new_attrs["display_kwargs"] = display_kwargs
        new_attrs["dependencies"] = []

        for key,value in all_kwargs.items():
            if key in default_kwargs:
                new_attrs[key] = value
                continue
            if not isinstance(value,LazyClass):
                new_attrs[key] = value
                continue
            _key = "_"+key
            __key = "_"+_key
            new_attrs[_key] = value
            new_attrs[__key] = value
            new_attrs["dependencies"].append(_key)
            def give_getter(_k):
                return lambda self: self._getkwarg(_k)
            def give_setter(_k):
                def setter(self, newval):
                    if isinstance(newval,LazyClass):
                        setattr(self,"_"+_k,newval)
                    setattr(self,_k,newval)
                return setter
            new_attrs[key] = property(fget=give_getter(_key),fset=give_setter(_key))
        return object.__new__(LazyClassMeta(name, bases, {**orig_attrs,**new_attrs}))

    def __init__(self,*args,**kwargs):
        # holds a lazily-computed concrete value
        self._value = None
        # set to True once a concrete value is assigned to self._value
        self.solidified = False
        # set to True if it has started to solidify, but has not finished. This
        # allows the detection of cyclical dependency loops.
        self.being_solidified = False

    # This function retrieves the value represented by the instance attribute
    # specified in "kw". The usage of this is in using the arguments passed to
    # the class constructor. Let's say the argument "arg=UInt(8)" is passed to
    # LazyClass.__new__. In this case, the instance variable "_arg" will hold
    # the UInt object (see LazyClass.__new__), and the instance variable "arg"
    # will hold a data descriptor which will call _getkwarg to get the value
    # represented by "_arg". So, by evaluating the value represented by "_arg"
    # and returning that, we allow implementations of the LazyClass interface
    # to write "self.arg" and get back an integer, rather than the LazyClass
    # object.
    # As a result, the LazyClass object transparently allows the implementer
    # to ignore whether the parameters passed to LazyClass.__new__ are builtin
    # types or LazyClass objects - calling self.arg will give you the concrete
    # value represented by that parameter.
    def _getkwarg(self,kw):
        ret = getattr(self,kw)
        if isinstance(ret,LazyClass):
            return ret.value
        return ret

    def _getvalue(self):
        if self.solidified:
            return self._value
        if self.being_solidified:
            raise CyclicalDependencyError(repr(self))
        self.being_solidified = True
        raise_cyclical = None
        try:
            for depname in self.dependencies:
                dep = getattr(self, depname)
                setattr(self, depname, dep.value)
        except CyclicalDependencyError as e:
            raise_cyclical = str(e)
        if raise_cyclical:
            raise CyclicalDependencyError(repr(self) + " -> " + raise_cyclical)
        if isinstance(self,LazyWrapper):
            self.masquerade()
        self._value = self.new_value()
        self.solidified = True
        self.being_solidified = False
        return self._value
    value = property(fget=_getvalue)

    def __repr__(self):
        args = self.display_args
        kwargs = self.display_kwargs
        argstring = ",".join(["{}".format(value) for value in args])
        kwargstring = ",".join(["{}={}".format(key,value) for key,value in kwargs.items()])
        ret = "{}({})".format(self.__class__.__name__.rstrip("_"),",".join(list(filter(None,[argstring,kwargstring]))))
        if self._value != None:
            if hasattr(self._value,"__iter__"):
                if len(self._value) > 10:
                    ret += " [{}...]".format(self._value[:8])
                else:
                    ret += " [{}]".format(self._value)
            else:
                ret += " [{}]".format(self._value)
        return ret

    # Certain LazyClass instances represent primitive types, such as UInt or String,
    # and these are compatible with Data.add() - Data will use the UInt.bitnum attribute
    # when turning it into bytes, and String uses the encoding parameter to convert
    # human-readable strings into bytes. Other LazyClass instances, such as Op or Node,
    # are meant to transparently represent the LazyClass instances that they contain.
    # These LazyClass instances are still added to Data, but they will lack the necessary
    # information: a Node that holds a UInt(8,5) will, after .value is called, hold the
    # value 5, but will not have the bitnum=8 attribute set, so Data will not know how
    # to add the Node object to itself.
    # LazyClass implementations are split into these two categories: LazyWrapper (objects
    # like Node and Op), and LazyPrimitive(objects like UInt or String). Both of these
    # implement the masquerade() interface, which is passed a LazyWrapper object,
    # recurses down to a LazyPrimitive object, and ensures that the appropriate
    # attributes are set on the LazyWrapper object such that it can successfully
    # masquerade as the LazyPrimitive object at the end of the chain. This also enables
    # checking of things like, whether all bitnums are the same between operands in a
    # lazy integer arithmetic operation, or whether the encodings are compatible in a
    # lazy string operation.
    def masquerade(self,wrapper=None):
        raise NotImplementedError()

    def new_value(self):
        raise NotImplementedError()

class LazyWrapper(LazyClass):
    def masquerade(self,wrapper=None):
        wrapper = self if wrapper is None else wrapper
        for attribute in self.dependencies:
            attr = getattr(self,"_"+attribute)
            if isinstance(attr,LazyClass):
                attr.masquerade(wrapper)
class LazyPrimitive(LazyClass):
    def masquerade(self,wrapper=None):
        return

class NotUsed:
    pass
class Op(LazyWrapper):
    argspec = [
        ("target",None), # The LazyClass to which the operation applies
        ("opname",None) # The name of the magic method being called
    ] + [("arg{}".format(i),NotUsed) for i in range(5)] # this is hacky but should do the trick.

    def new_value(self):
        args = [getattr(self,key) for key in filter(lambda k: k.startswith("arg"),self.all_kwargs.keys())]
        ret = getattr(self.target,self.opname)(*args)
        return ret