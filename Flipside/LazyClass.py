from Flipside.Exceptions import *
from Flipside.MagicMethods import *
from Flipside.Config import Config
from Flipside.Interfaces import Deepcopiable
from collections import OrderedDict

class _NoDefault:
    pass

class Parameter:
    def __init__(self,
                 default=_NoDefault,
                 value_affects_length=False,
                 typing=None):
        self.is_kwarg = default is not _NoDefault
        self.default = default
        self.value_affects_length = value_affects_length
        self.typing = typing
        if typing and self.is_kwarg:
            if not self.typecheck(default):
                raise Exception("Provided default value with type {} conflicts with typing schema of {}".format(
                    type(default), typing
                ))

    def typecheck(self,obj):
        # If we have a LazyClass instance, its type is still indeterminate, so we pass the typecheck.
        # If its resolved type is incompatible with the typing schema, this will be caught when its
        # value is accessed, through the lazy getter or setter for the attribute.
        if isinstance(obj,LazyClass):
            return True
        if not self.typing:
            return True
        return type(obj) in self.typing

class UnspecifiedPositionalParameter(Parameter):
    pass

class Argspec(OrderedDict,Deepcopiable):

    @property
    def args(self):
        ret = OrderedDict()
        for argname,param in self.items():
            if not param.is_kwarg:
                ret[argname] = param
        return ret

    @property
    def kwargs(self):
        ret = OrderedDict()
        for argname,param in self.items():
            if param.is_kwarg:
                ret[argname] = param
        return ret

    def deepcopy(self):
        return Argspec(self.items())

class LazyClassMeta(type):

    # This makes it so that the "params" parameter of the parent class
    # is propagated in the "attrs" parameter of the metaclasses, unless
    # it is overridden by a custom argument passed to the class declaration,
    # as in "class MyClass(DataClass,inherit_parameters=False):".
    def __prepare__(name, bases, **kwargs):
        new_attrs = {}

        # In this case, the user has instructed this class definition to not inherit any of the
        # base classes' argspec parameters.
        if "inherit_parameters" in kwargs and not kwargs["inherit_parameters"]:
            new_attrs["argspec"] = Argspec()
            # At this point, the inherited argspec should be cleared, as the __getattribute__
            # call to retrieve the "argspec" parameter should yield this empty Argspec instance,
            # after it is returned in the dictionary in the return statement of this function.

            # However, there is one more problem - __getattribute__ performs an attribute name
            # lookup on the base classes before it creates a new attribute. This means that, if
            # one of the bases has a argument "var" in its argspec, it will have a lazy property
            # object bound to the "var" attribute name, which will be returned by __getattribute__.
            # This is bad because the give_getter and give_setter functions depend on both a) "var"
            # in the argspec and b) the _attrname attribute existing in the current class instance!
            #
            # As far as I can see, there are three potential solutions to this problem:
            #    1. We could define our own "var" attribute in this class definition, so that
            #          __getattribute__ returns that instead of doing a base lookup. The "var"
            #          attribute here would be a variable that holds some value, for instance
            #          some exception instance like UninitializedVariable() or something.
            #    2. We could define our own "var" property in this class definition, so that
            #          __getattribute__ returns that instead of doing a base lookup. The "var"
            #          attribute here would be a property object that trivially proxies the
            #          "_var" attribute.
            #    3. We could override __getattr__ or __getattribute__ to not search the bases
            #          when looking for those uninherited attributes.
            #
            # Solution 1 is the easiest, but will be messy to the end user in terms of the errors
            # they receive being obscure. Solution 2 is a bit harder to implement, but will be
            # fairly straightforward for the user since a missing attribute access will still
            # raise an AttributeError. Solution 3 is ideal, but it may negatively affect
            # performance, and it is the most difficult one to implement. Here I choose to go
            # with solution 2, since it seems to be a good compromise between good design and
            # ease of implementation.

            # First, we enumerate the variables that need to be redefined in this class definition:
            redefine = set()
            for base in bases:
                if hasattr(base,"argspec"):
                    redefine |= set(base.argspec.keys())

            # Next, we define a trivial property object for each redefined attribute.
            def give_property_functions(attrname):
                _attrname = "_{}".format(attrname)
                def getter(self):
                    return getattr(self, _attrname)
                def setter(self, newval):
                    return setattr(self, _attrname, newval)
                def deleter(self):
                    return delattr(self, _attrname)
                return (getter,setter,deleter)
            for propname in redefine:
                new_attrs[propname] = property(*give_property_functions(propname))

        # In this case, we inherit the base class' argspec parameters.
        else:
            new_attrs["argspec"] = bases[0].argspec.deepcopy() if hasattr(bases[0],"argspec") else Argspec()
        return new_attrs

    @staticmethod
    def give_getter(attrname):
        _attrname = "_{}".format(attrname)

        def getter(self):
            ret = getattr(self, _attrname)
            if isinstance(ret, LazyClass):
                ret = ret.value
            if not self.argspec[attrname].typecheck(ret):
                raise Exception("Parameter {} resolved to a value with type {}, which is illegal according to the typing schema.".format(
                    attrname,type(ret)
                ))
            return ret

        return getter

    @staticmethod
    def give_setter(attrname):
        _attrname = "_{}".format(attrname)

        def setter(self, newval):
            if not self.argspec[attrname].typecheck(newval):
                raise Exception("Parameter {} specified as a value with type {}, which is illegal according to the typing schema.".format(
                    attrname,type(newval)
                ))
            # Typically, referencing nodes in the tree will return a Node object,
            # so something like UrlEncodedString(self["url"]) will work fine because
            # self["url"] returns a Node. On the other hand, UrlEncodedString(MyUrl())
            # (where MyUrl is a Region subclass defining some custom URL) will not
            # work unless we explicitly wrap the Region object in a Bytes object.
            # To this end, the Xref class allows cross-references between two Nodes.
            #
            # Region objects are passed to LazyWrapper instances by the framework,
            # as part of internal stuff. On the other hand, it is expected that
            # users should be able to pass Region objects to DataClass objects.
            # As a result, we want to wrap all Region objects passed to DataClass
            # objects with the Xref class.
            if isinstance(self,DataClass):
                # To avoid infinite recursion, we don't want to do this cast if
                # we are in an Xref object.
                if not hasattr(self,"__is_xref_object__"):
                    # Region objects will only be passed as an argument to a DataClass
                    # instance if it is initialized anonymously, without being integrated
                    # into a greater tree using __setitem__. Therefore, we use an Xref
                    # object, to integrate the data from a separate tree into this tree.
                    if hasattr(newval,"__is_region_object__"): #if isinstance(newval,Region):
                        newval = newval.__xref_class__(newval) #Xref(newval)
            if isinstance(newval, LazyClass):
                self.dependencies[attrname] = newval
            elif attrname in self.dependencies:
                del self.dependencies[attrname]
            setattr(self, _attrname, newval)

        return setter

    def __new__(mcs, name, bases, attrs,**kwargs):
        mcs.consume_parameters(attrs)

        argspec = attrs["argspec"]

        for arg in argspec:
            attrs[arg] = property(mcs.give_getter(arg), mcs.give_setter(arg))

        for attrname in LAZY_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_lazy_operation(attrname)
        for attrname in CONSTRAINING_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_constraining_operation(attrname)
        return super().__new__(mcs, name, bases, attrs)

    @classmethod
    def consume_parameters(mcs, attrs):
        argspec = attrs["argspec"]

        remove = []
        for attrname,attr in attrs.items():
            if not isinstance(attr,Parameter):
                continue
            argspec[attrname] = attr
            remove.append(attrname)
        for r in remove:
            del attrs[r]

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


class LazyClass(Deepcopiable,metaclass=LazyClassMeta):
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

        # the core dictionary that holds an up-to-date list of LazyClass objects that need
        # to be solidified before this one can be solidified.
        self.dependencies = {}

        # These are for the __repr__ function to output more meaningful strings.
        self.display_args = []
        self.display_kwargs = OrderedDict()

        self.config = Config.freeze()

        handled = {argname:False for argname in self.argspec}
        for i,argname in enumerate(self.argspec):
            if i<len(args):
                setattr(self,argname,args[i])
                self.display_args.append(args[i])
                handled[argname] = True
            else:
                break
        for argname,argvalue in kwargs.items():
            if handled[argname]:
                raise Exception("Multiple values defined for argument {}".format(argname))
            setattr(self,argname,argvalue)
            self.display_kwargs[argname] = argvalue
            handled[argname] = True

        for argname,param in self.argspec.items():
            if not handled[argname]:
                if param.is_kwarg:
                    setattr(self,argname,param.default)
                else:
                    raise Exception("Argument {} does not have a default value, and was not assigned a value".format(argname))

    def deepcopy(self):
        args = [getattr(self, "_"+argname) for argname in self.argspec.args]
        kwargs = [(argname,getattr(self, "_"+argname)) for argname,v in self.argspec.kwargs.items()]
        args = [arg.deepcopy() if isinstance(arg,Deepcopiable) else arg for arg in args]
        kwargs = {name:(v.deepcopy() if isinstance(v,Deepcopiable) else v) for name,v in kwargs}
        return self.__class__(*args,**kwargs)

    def _getvalue(self):
        if self.solidified:
            return self._value
        if self.being_solidified:
            raise CyclicalDependencyError(repr(self))
        self.being_solidified = True
        raise_cyclical = None
        try:
            self._value = self.new_value()
        except CyclicalDependencyError as e:
            raise_cyclical = str(e)
        if raise_cyclical:
            raise CyclicalDependencyError(repr(self) + " -> " + raise_cyclical)
        if isinstance(self, LazyWrapper):
            self.masquerade()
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
        for depname,depobj in self.dependencies.items():
            yield from depobj.traverse()

    def replace_all(self, old, new):
        for depname,dep in self.dependencies.items():
            if dep is old:
                setattr(self, depname, new)
            else:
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
    def masquerade(self, wrapper=None):
        raise NotImplementedError()

    def new_value(self):
        raise NotImplementedError()

# In Flipside, LazyClass instances are divided into two categories - DataClass
# objects or LazyWrapper objects.

# LazyWrapper objects hold other LazyClasses, and represent delayed evaluations
# of their value. For instance, the Node class is implemented as a LazyWrapper
# subclass, meaning that it holds the lazily-evaluated value of whatever it
# contains. Since it is lazily evaluated and a per-tree singleton, references
# to that node by other Nodes, DataClasses, etc. are not invalidated if the
# content of the Node changes. Similarly, the Op class is a LazyWrapper, so
# if an add operation is performed on a LazyClass of any sort, an Op is
# returned such that the delayed value of the contained LazyClass, plus
# whatever was being added, is represented by the Op object. This allows
# dependency resolution to take place at a later point, before the final
# value of the LazyWrapper is evaluated.
class LazyWrapper(LazyClass):
    def __init__(self,*args,**kwargs):
        self.baseclass = None
        super().__init__(*args,**kwargs)

    # If the user tries to do something like String("A")+UInt(8), then the framework
    # should raise an error. It would be possible to explicitly prevent adding any
    # LazyClass objects that do not share the same class, but then it would prevent
    # the user from doing something like String("A")+RandomAscii(5). The framework
    # needs a way to identify that both String and RandomAscii are compatible, since
    # they are both subclasses of Bytes and therefore can be combined, while
    # recognizing that String and UInt are incompatible since their closest common
    # parent class is not one that can be added to a Data object.
    #
    # The solution I've adopted is to create a LazyWrapper class, which implements
    # a masquerade() function. When two LazyClass objects are combined using addition
    # or whatever, the output is an Op object, which is an instance of LazyWrapper.
    # All of the operands are recursively checked for type compatibility. Base types
    # are specified using the BaseClass decorator.
    #
    # A LazyWrapper is meant to transparently represent the objects it contains.
    # The main use for this is the Op class, which does an operation between
    # DataClass objects. This masquerade() function ensures that LazyWrapper does
    # not contain objects with BaseClasses that do not mix.
    def masquerade(self,wrapper=None):
        wrapper = self if wrapper is None else wrapper
        for depname,dep in self.dependencies.items():
            if isinstance(dep, DataClass):
                if self.baseclass is None:
                    if dep.is_baseclass:
                        self.baseclass = dep.__class__
                    else:
                        for cls in dep.__class__.__mro__:
                            if cls.is_baseclass:
                                self.baseclass = cls
                                break
                else:
                    if not isinstance(dep, self.baseclass):
                        raise Exception("DataClass of type {} does not mix with DataClasses of generic type {}".format(type(dep), self.baseclass))
            dep.masquerade(wrapper)

    # This match() method is intended to be called when doing regex-style
    # matching based on the symbolic data represented by this LazyWrapper's
    # contents.
    #
    # The implementation of this could potentially be very hairy, especially
    # for Ops which represent arbitrary functions applied in a delayed manner
    # to arbitrary LazyClass objects.
    #
    # The primary difficulty in the implementation of this match() method is the fact that
    # we want to support forward-references as a valid use case, such as the following:
    #    self["a"] = self["b"]
    #    self["b"] = UInt(8,0,0x30)
    # In this case, we want b"\x50\x10" to match successfully, even though by the time we
    # start matching for "a", we haven't yet determined what value the "b" node will have.
    #
    # This is further complicated by the presence of objects with non-deterministic length,
    # or length dependent on other regions:
    #    self["a"] = self["b"]*3
    #    self["b"] = RandomAscii(self["c"])
    #    self["c"] = UInt(8,0,5)
    # In this case, "ABCDABCDABCDABCD\x04" should match - "c" evaluated to a value of 4, "b"
    # evaluated to a random ASCII string 4 characters in length ("ABCD"), and "a" evaluated
    # to the value of "b" three times over. This requires solving some linear systems of
    # equations, in the specific case where the length is non-deterministic.
    #
    # Even after we categorize each leaf node as a terminal or non-terminal node, even among
    # the terminal nodes, the length of each terminal node can be dependent on the value of
    # another (potentially forward-referenced) node. As a result, it becomes evident that
    # the data ingestion phase of matching needs to be separated from the data validation
    # phase. This exploration will be continued in the comments for the match() unit tests
    # in test_region.py.
    def match(self,dataobj):
        raise NotImplementedError()


# DataClasses are objects which symbolically represent basic data types such
# as integers or strings, representing a mapping between their symbolic value
# and their bitwise representation when they are added to a Data object.
class DataClassMeta(LazyClassMeta):
    def __new__(mcs,name,bases,attrs,**kwargs):
        if len(bases) and hasattr(bases[0],"is_baseclass"):
            attrs["is_baseclass"] = False
        return LazyClassMeta.__new__(mcs,name,bases,attrs,**kwargs)
class DataClass(LazyClass, metaclass=DataClassMeta):
    def masquerade(self,wrapper=None):
        return
    def match(self,dataobj):
        raise NotImplementedError()

# Use this function as a decorator to a DataClass subclass to specify that
# instances of this class can be logically combined with any instances of
# its subclasses, provided that no intermediate class on the inheritance
# chain between this class and the subclass in question has also used the
# BaseClass decorator.
def BaseClass(cls):
    cls.is_baseclass = cls.__mro__[1] is DataClass
    return cls


class NotUsed:
    pass
class Op(LazyWrapper):
    target = Parameter()
    opname = Parameter()
    arg0 = Parameter(default=NotUsed)
    arg1 = Parameter(default=NotUsed)
    # argspec = (
    #     (
    #         "target", # The LazyClass to which the operation applies
    #         "opname"  # The name of the magic method being called
    #     ),
    #     (   # this is hacky but should do the trick for magic methods, as no magic methods
    #         # currently exist that take more than two operands.
    #         # todo: update this to support Ops that do arbitrary functions, not just magic methods.
    #         ("arg0",NotUsed),
    #         ("arg1",NotUsed)
    #     )
    # )

    def new_value(self):
        args = list(filter(lambda val:val is not NotUsed,[self.arg0,self.arg1]))
        ret = getattr(self.target,self.opname)(*args)
        return ret

    #
    # The following are the cases to consider:
    #    1. A match has already been evaluated for the Op's target
    #       1. The operands are either not LazyClasses or they have been matched already
    #          - Apply the Op to the matched value, creating a new, modified value to look for
    #          - Stick this new, modified value into a new instance of the target's class
    #          - Call the new instance's match() method
    #       2. The operands are LazyClasses and they are forward-references
    #    2. A match has not yet been evaluated for the Op's target
    #
    def match(self,dataobj):
        pass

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


# This is only here because I don't know where else to put it... the match() function should
# always return an instance of this object.
class Match:
    def __init__(self, dataobj=None, length=None):
        # Should hold the initial Data object that was matched against.
        self.dataobj = dataobj

        # Should hold the number of bits that were matched from the initial Data object.
        # A value of None indicates a negative match, and a value of 0 indicates a successful
        # match with 0 length.
        self.length = length

    def successful(self):
        return self.length is not None

    _matched_dataobj = None
    @property
    def matched_dataobj(self):
        if self._matched_dataobj is None and self.successful() and self.dataobj is not None:
            self._matched_dataobj = self.dataobj[:self.length]
        return self._matched_dataobj

    def __repr__(self):
        return "Match[length={}, dataobj={}]".format(self.length,self.dataobj)





















