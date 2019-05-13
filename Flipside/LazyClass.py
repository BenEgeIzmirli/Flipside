from Flipside.Exceptions import *
from Flipside.MagicMethods import *
from Flipside.Config import Config


class LazyClassMeta(type):
    def __new__(mcs, name, bases, attrs):

        def give_getter(attrname):
            _attrname = "_{}".format(attrname)

            def getter(self):
                ret = getattr(self, _attrname)
                if isinstance(ret, LazyClass):
                    return ret.value
                return ret

            return getter

        def give_setter(attrname):
            _attrname = "_{}".format(attrname)

            def setter(self, newval):
                if isinstance(newval, LazyClass):
                    self.dependencies.add(attrname)
                elif attrname in self.dependencies:
                    self.dependencies.remove(attrname)
                setattr(self, _attrname, newval)

            return setter

        if "argspec" in attrs:
            argspec, kwargspec = attrs["argspec"]
        else:
            argspec, kwargspec = bases[0].argspec
        for arg in argspec:
            attrs[arg] = property(give_getter(arg), give_setter(arg))
        for arg, defaultvalue in kwargspec:
            _arg = "_{}".format(arg)
            attrs[arg] = property(give_getter(arg), give_setter(arg))

        for attrname in LAZY_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_lazy_operation(attrname)
        for attrname in CONSTRAINING_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_constraining_operation(attrname)
        return type.__new__(mcs, name, bases, attrs)

    @classmethod
    def do_lazy_operation(mcs, funcname):
        def lazy_do(self, *args):
            if self.solidified:
                self._value = mcs.do_constraining_operation(funcname)(self, *args)
                return self
            return Op(self, funcname, *args)

        return lazy_do

    @classmethod
    def do_constraining_operation(mcs, funcname):
        def do_now(self, *args):
            args = [arg.value if isinstance(arg, LazyClass) else arg for arg in args]
            return getattr(self.value, funcname)(*args)

        return do_now


class LazyClass(metaclass=LazyClassMeta):
    argspec = ((), ())

    def __new__(cls,*args,**kwargs):
        return object.__new__(cls)

    def __init__(self, *args, **kwargs):
        # holds a lazily-computed concrete value
        self._value = None
        # set to True once a concrete value is assigned to self._value
        self.solidified = False
        # set to True if it has started to solidify, but has not finished. This
        # allows the detection of cyclical dependency loops.
        self.being_solidified = False

        self.dependencies = set()
        self.display_args = []
        self.display_kwargs = {}

        self.config = Config.freeze()

        argspec, kwargspec = self.argspec
        args_handled = {argname: False for argname in argspec}
        kwargs_handled = {argname: False for argname, value in kwargspec}
        for i, value in enumerate(args):
            if i < len(argspec):
                argname = argspec[i]
                args_handled[argname] = True
            else:
                argname = kwargspec[i - len(argspec)][0]
                kwargs_handled[argname] = True
            self.display_args.append(value)
            setattr(self, argname, value)
        for argname, value in kwargs.items():
            if argname in args_handled:
                if args_handled[argname]:
                    raise Exception("Multiple values defined for argument {}".format(argname))
                args_handled[argname] = True
            elif argname in kwargs_handled:
                if kwargs_handled[argname]:
                    raise Exception("Multiple values defined for argument {}".format(argname))
                kwargs_handled[argname] = True
            else:
                raise Exception(
                    "Unrecognized argument {} passed to __init__ for object of type {}".format(argname, type(self)))
            self.display_kwargs[argname] = value
            setattr(self, argname, value)
        for argname, _ in list(filter(lambda tup: not tup[1], args_handled.items())):
            raise Exception("No value was provided for positional argument {}".format(argname))
        for argname, defaultvalue in kwargspec:
            if not kwargs_handled[argname]:
                setattr(self, argname, defaultvalue)

    def _getvalue(self):
        if self.solidified:
            return self._value
        if self.being_solidified:
            raise CyclicalDependencyError(repr(self))
        self.being_solidified = True
        raise_cyclical = None
        try:
            for depname in self.dependencies:
                try:
                    getattr(self, depname)
                except FailedNode as e:
                    r = FailedNode(repr(self) + " -> " + str(e))
                    r.original = e.original
                    raise r from e.original
        except CyclicalDependencyError as e:
            raise_cyclical = str(e)
        if raise_cyclical:
            raise CyclicalDependencyError(repr(self) + " -> " + raise_cyclical)
        if isinstance(self, LazyWrapper):
            self.masquerade()
        failednode = None
        try:
            self._value = self.new_value()
        except Exception as e:
            failednode = e
        if failednode:
            e = FailedNode(repr(self))
            e.original = failednode
            raise e from failednode

        self.solidified = True
        self.being_solidified = False
        return self._value

    value = property(fget=_getvalue)

    def __repr__(self):
        args = self.display_args
        kwargs = self.display_kwargs
        argstring = ",".join(["{}".format(value) for value in args])
        kwargstring = ",".join(["{}={}".format(key, value) for key, value in kwargs.items()])
        ret = "{}({})".format(self.__class__.__name__.rstrip("_"),
                              ",".join(list(filter(None, [argstring, kwargstring]))))
        if self._value != None:
            if hasattr(self._value, "__iter__"):
                if len(self._value) > 10:
                    ret += " [{}...]".format(self._value[:8])
                else:
                    ret += " [{}]".format(self._value)
            else:
                ret += " [{}]".format(self._value)
        return ret

    def traverse(self):
        yield self
        for depname in self.dependencies:
            depobj = getattr(self, "_{}".format(depname))
            if isinstance(depobj, LazyClass):
                yield from depobj.traverse()

    def replace_all(self, old, new):
        for depname in self.dependencies:
            dep = getattr(self, "_{}".format(depname))
            if dep is old:
                setattr(self, depname, new)
            elif isinstance(dep, LazyClass):
                dep.replace_all(old, new)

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
    # like Node and Op), and DataClass(objects like UInt or String). Both of these
    # implement the masquerade() interface, which is passed a LazyWrapper object,
    # recurses down to a DataClass object, and ensures that the appropriate
    # attributes are set on the LazyWrapper object such that it can successfully
    # masquerade as the DataClass object at the end of the chain. This also enables
    # checking of things like, whether all bitnums are the same between operands in a
    # lazy integer arithmetic operation, or whether the encodings are compatible in a
    # lazy string operation.
    def masquerade(self, wrapper=None, elements=[]):
        raise NotImplementedError()

    def new_value(self):
        raise NotImplementedError()


class LazyWrapper(LazyClass):
    def __init__(self,*args,**kwargs):
        self.baseclass = None
        super().__init__(*args,**kwargs)

    def masquerade(self,wrapper=None,elements=[]):
        wrapper = self if wrapper is None else wrapper
        for attribute in self.dependencies:
            attr = getattr(self,"_"+attribute)
            if isinstance(attr,LazyClass):
                if isinstance(attr, DataClass):
                    if self.baseclass is None:
                        if attr.is_baseclass:
                            self.baseclass = attr.__class__
                        else:
                            for cls in attr.__class__.__mro__:
                                if cls.is_baseclass:
                                    self.baseclass = cls
                                    break
                    else:
                        if not isinstance(attr, self.baseclass):
                            raise Exception("DataClass of type {} does not mix with DataClasses of generic type {}".format(type(attr), self.baseclass))
                elements.append(attr)
                attr.masquerade(wrapper,elements)

def BaseClass(cls):
    cls.is_baseclass = cls.__mro__[1] is DataClass
    return cls
class DataClassMeta(LazyClassMeta):
    def __new__(mcs,name,bases,attrs):
        if len(bases) and hasattr(bases[0],"is_baseclass"):
            attrs["is_baseclass"] = False
        return LazyClassMeta.__new__(mcs,name,bases,attrs)
class DataClass(LazyClass, metaclass=DataClassMeta):
    def masquerade(self,wrapper=None,elements=[]):
        return

class NotUsed:
    pass
class Op(LazyWrapper):
    argspec = (
        (
            "target", # The LazyClass to which the operation applies
            "opname"  # The name of the magic method being called
        ),
        (   # this is hacky but should do the trick.
            ("arg0",NotUsed),
            ("arg1",NotUsed)
        )
    )


    def new_value(self):
        args = list(filter(lambda val:val is not NotUsed,[self.arg0,self.arg1]))
        ret = getattr(self.target,self.opname)(*args)
        return ret

    def __repr__(self):
        target = self._target
        targetrepr = repr(target) if not hasattr(target,"__oprepr__") else target.__oprepr__()
        if self.opname in LAZY_METHOD_SINGULAR_OPERATIONS:
            return LAZY_METHOD_SINGULAR_OPERATIONS[self.opname].format(targetrepr)
        if self.opname in LAZY_METHOD_ORDER_OF_OPERATIONS:
            child = self._arg0
            childrepr = repr(child) if not hasattr(child,"__oprepr__") else child.__oprepr__()
            if isinstance(child,Op):
                my_precedence = LAZY_METHOD_ORDER_OF_OPERATIONS[self.opname]["precedence"]
                if child.opname in LAZY_METHOD_ORDER_OF_OPERATIONS:
                    child_precedence = LAZY_METHOD_ORDER_OF_OPERATIONS[child.opname]["precedence"]
                else:
                    child_precedence = 20
                if my_precedence > child_precedence:
                    childrepr = "({})".format(childrepr)
            fmt = LAZY_METHOD_ORDER_OF_OPERATIONS[self.opname]["string_representation"]
            return fmt.format(targetrepr,childrepr)
        return super().__repr__()