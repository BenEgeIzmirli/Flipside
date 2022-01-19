# todo: troubleshoot why InstanceVariables.py makes this grey out
import Flipside.Types as Types

from Flipside.Exceptions import *
from Flipside.MagicMethods import *
from Flipside.InstanceVariables import *
from Flipside.Stats import *
from Flipside.Config import _ConfigParamLazyProxy
from collections import OrderedDict

class LazyClassMeta(Types.FlipsideType, globaltype=True):

    # This makes it so that the "params" parameter of the parent class
    # is propagated in the "attrs" parameter of the metaclasses, unless
    # it is overridden by a custom argument passed to the class declaration,
    # as in "class MyClass(DataClass,inherit_parameters=False):".
    def __prepare__(name, bases, **kwargs):
        new_attrs = {}

        # In this case, the user has instructed this class definition to not inherit any of the
        # base classes' argspec parameters.
        if "inherit_parameters" in kwargs and not kwargs["inherit_parameters"]:
            # First, we initialize the argspec and varspec to get rid of all Parameter inheritances.
            # ConfigParameters and InstanceVariable objects still get inherited.
            new_argspec = []
            new_varspec = []
            if hasattr(bases[0],"varspec"):
                # We want all InstanceVariable objects that are not Parameters. However,
                # we want to continue inheriting ConfigParameters.
                for name,varobj in bases[0].varspec.items():
                    if isinstance(varobj,Types.get_global_type("Parameter")):
                        continue
                    if isinstance(varobj,Types.get_global_type("ConfigParameter")):
                        new_argspec.append((name,varobj))
                    new_varspec.append((name,varobj))

            new_attrs["argspec"] = Varspec(new_argspec)
            new_attrs["varspec"] = Varspec(new_varspec)

            # At this point, the inherited argspec should be cleared, as the __getattribute__
            # call to retrieve the "argspec" parameter should yield this nearly-empty Varspec
            # instance, after it is returned in the dictionary in the return statement of this
            # function.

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
                if hasattr(base,"varspec"):
                    redefine |= set(base.varspec.keys())
            for configparamname in new_attrs["varspec"]:
                redefine.remove(configparamname)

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
            new_attrs["argspec"] = bases[0].argspec.deepcopy() if hasattr(bases[0], "argspec") else Varspec()
            new_attrs["varspec"] = bases[0].varspec.deepcopy() if hasattr(bases[0], "varspec") else Varspec()
        return new_attrs

    @staticmethod
    def give_getter(attrname):
        _attrname = "_{}".format(attrname)

        def getter(self):
            ret = getattr(self, _attrname)
            if isinstance(ret, _ConfigParamLazyProxy):
                ret = ret.get()
            iv_object = self.varspec[attrname]
            if iv_object.print_accesses and not iv_object._print_accesses_lock:
                iv_object._print_accesses_lock = True
                print(f"Getting value of variable {attrname} for object {self}... ", end='')
                iv_object._print_accesses_lock = False
            if isinstance(ret, Types.get_global_type("LazyClass")):
                # if self._matching_mode:
                #     # at this point, ret is guaranteed to be a LazyClass, and since we are in matching mode,
                #     # we need to return the object's _match attribute instead of its value attribute.
                #     # However, we first need to do some logic to identify whether the object is unmatched,
                #     # that is, a forward reference. To do this, we will call into a recursive function that
                #     # determines whether any objects in the dependency tree of this object contain unmatched
                #     # forward references.
                #
                #     # Let's say we have a situation like self["a"] = UInt(8,5) and self["b"] = self["a"]+1.
                #     # We have matched for self["a"] (successfully), and self["b"] is currently being matched.
                #     # The do_match function in the Node object containing the Op(self["a"],"__add__",1) will
                #     # be called. The do_match function will reference the dependency [...]
                #
                #     if ret._match is None:
                #         # todo: right now this disallows all forward references in matching mode. Instead,
                #         #       it should only disallow length-affecting forward references.
                #         raise Exception("Forward references not supported in matching mode.")
                #
                #     ret = ret._match
                # else:
                #
                ret = ret.value
            if not iv_object.validate(ret):
                raise Exception("Variable {} resolved to a value with type {}, which is illegal according to the typing schema.".format(
                    attrname,type(ret)
                ))
            if iv_object.print_accesses and not iv_object._print_accesses_lock:
                iv_object._print_accesses_lock = True
                print(f"value was {ret}")
                iv_object._print_accesses_lock = False
            return ret
        return getter

    @staticmethod
    def give_setter(attrname):
        _attrname = "_{}".format(attrname)

        def setter(self, newval):
            iv_object = self.varspec[attrname]
            if isinstance(newval, _ConfigParamLazyProxy):
                newval = newval.get()
            if not iv_object.validate(newval):
                raise Exception("Parameter {} specified as a value with type {}, which is illegal according to the typing schema.".format(
                    attrname,type(newval)
                ))
            if iv_object.print_accesses and not iv_object._print_accesses_lock:
                iv_object._print_accesses_lock = True
                print(f"Setting variable {attrname}... ", end='')
                iv_object._print_accesses_lock = False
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
            if isinstance(self, Types.get_global_type("DataClass")):
                # To avoid infinite recursion, we don't want to do this cast if
                # we are in an Xref object.
                if not isinstance(self, Types.get_global_type("Xref")):
                    # Region objects will only be passed as an argument to a DataClass
                    # instance if it is initialized anonymously, without being integrated
                    # into a greater tree using __setitem__. Therefore, we use an Xref
                    # object, to integrate the data from a separate tree into this tree.
                    if isinstance(newval, Types.get_global_type("Region")):
                        newval = Types.get_global_type("Xref")(newval)
            if isinstance(newval, Types.get_global_type("LazyClass")):
                for va in iv_object.value_affects:
                    self.dependencies[va][attrname] = newval
                    self.all_dependencies[attrname] = newval
            else:
                for va in iv_object.value_affects:
                    if attrname in self.dependencies[va]:
                        del self.dependencies[va][attrname]
                    if attrname in self.all_dependencies:
                        del self.all_dependencies[attrname]
            if iv_object.print_accesses and not iv_object._print_accesses_lock:
                iv_object._print_accesses_lock = True
                print(f"new value is {newval}")
                iv_object._print_accesses_lock = False
            setattr(self, _attrname, newval)

        return setter

    def __new__(mcs, name, bases, attrs,**kwargs):
        mcs.consume_parameters(attrs)

        varspec = attrs["varspec"]

        for argname,arg in varspec.items():
            attrs[argname] = property(mcs.give_getter(argname), mcs.give_setter(argname))

            # commenting this out, because assigning values here makes these class variables
            # instead of instance variables.
            # # we need to manually assign the default values so that they
            # # can be accessed before their value is explicitly assigned.
            # if arg.has_default_value():
            #     attrs["_"+argname] = arg.default

        for attrname in LAZY_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_lazy_operation(attrname)
        for attrname in CONSTRAINING_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.do_constraining_operation(attrname)
        return super().__new__(mcs, name, bases, attrs,**kwargs)

    @classmethod
    def consume_parameters(mcs, attrs):
        argspec = attrs["argspec"]
        varspec = attrs["varspec"]

        remove = []
        for attrname,attr in attrs.items():
            if not isinstance(attr, Types.get_global_type("InstanceVariable")):
                continue
            varspec[attrname] = attr
            if type(attr) in [Types.get_global_type("Parameter"),Types.get_global_type("ConfigParameter")]:
                argspec[attrname] = attr
            remove.append(attrname)
        for r in remove:
            del attrs[r]

        # Reorganize the argspec so that the ConfigParameter objects are all at the end
        reorder = [
            attrname for attrname,paramobj in argspec.items()
            if isinstance(paramobj, Types.get_global_type("ConfigParameter"))
        ]
        for attrname in reorder:
            argspec.move_to_end(attrname)

    @classmethod
    def do_lazy_operation(mcs, funcname):
        def lazy_do(self, *args):
            if self.solidified["value"]:
                return mcs.do_constraining_operation(funcname)(self, *args)
            return Op(self, funcname, *args)

        return lazy_do

    @classmethod
    def do_constraining_operation(mcs, funcname):
        def do_now(self, *args):
            args = [arg.value if isinstance(arg, Types.get_global_type("LazyClass")) else arg for arg in args]
            try:
                return getattr(self.value, funcname)(*args)
            except AttributeError:
                raise UnresolvedDependencyError(("The value of the node {} is ambiguous. Its value needs to be "+
                                                "solidified at this point because the constraining operation {} "+
                                                "requires its operand to be solidified as it can not be evaluated "+
                                                "lazily, presumably because it is inside an if statement or other "+
                                                "syntactic context that determines the control flow of the structure "+
                                                "generation logic.").format(repr(self),funcname))

        return do_now


class _None:
    pass


class LazyClass(Types.Deepcopiable, metaclass=LazyClassMeta, globaltype=True):

    def __new__(cls,*args,**kwargs):
        return object.__new__(cls)

    def __init__(self, *args, **kwargs):
        # holds a lazily-computed concrete value
        self._value = _None
        # holds a lazily-computed concrete value
        self._length = _None
        # holds a lazily-matched concrete value
        self._match = _None

        # affects logic of the lazy getters and setters as instantiated by LazyClassMeta
        self._matching_mode = False

        # if set to True, forces the node into matching mode. _matching_mode is enabled and
        # disabled by the match() function, while this will only ever be set manually and
        # externally.
        self._force_matching_mode = False

        # set to True once a concrete value is assigned to self._value or self._length
        self.solidified = {"length":False,"value":False}

        # set to True if it has started to solidify, but has not finished. This
        # allows the detection of cyclical dependency loops.
        self.being_solidified = {"length":False,"value":False}

        # the core dictionary that holds an up-to-date set of LazyClass objects that need
        # to be solidified before this one can be solidified. This is indexed first wrt
        # the dependency domain ("value"/"length"), then wrt the name of the attribute.
        self.dependencies = {"length":{},"value":{}}

        # this holds the union of the dependencies from all dependency domains, indexed
        # wrt the name of the attribute.
        self.all_dependencies = {}

        # These are for the __repr__ function to output more meaningful strings.
        self.display_args = []
        self.display_kwargs = OrderedDict()

        self._baseclass = None

        for argname,arg in self.varspec.items():
            # we need to manually assign the default values so that they
            # can be accessed before their value is explicitly assigned.
            if arg.has_default_value():
                # # If we have a _ConfigParamLazyProxy object, we want the value of the
                # # configuration variable to be evaluated at runtime here.
                # if isinstance(arg.default, _ConfigParamLazyProxy):
                #     setattr(self, "_"+argname, arg.default.get())
                # else:
                #     setattr(self, "_"+argname, arg.default)
                setattr(self, argname, arg.default)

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
                    # if isinstance(arg.default, _ConfigParamLazyProxy):
                    #     setattr(self, argname, param.default.get())
                    # else:
                    #     setattr(self, argname, param.default)
                    setattr(self, argname, param.default)
                else:
                    raise Exception("Argument {} does not have a default value, and was not assigned a value".format(argname))

    def deepcopy(self):
        args = [getattr(self, "_"+argname) for argname in self.argspec.args]
        kwargs = [(argname,getattr(self, "_"+argname)) for argname,v in self.argspec.kwargs.items()]
        args = [arg.deepcopy() if isinstance(arg, Types.get_global_type("Deepcopiable")) else arg for arg in args]
        kwargs = {name:(v.deepcopy() if isinstance(v, Types.get_global_type("Deepcopiable")) else v) for name, v in kwargs}
        return self.__class__(*args,**kwargs)

    def _getvalue(self, ignore_match=False):
        if not ignore_match:
            if self._matching_mode or self._force_matching_mode:
                if self._match is _None:
                    raise FutureReferenceException("Future references in matching mode not yet implemented.")
                return self._match
        if self.solidified["value"]:
            return self._value
        if self.being_solidified["value"]:
            raise CyclicalDependencyError("value of " + repr(self))
        self.being_solidified["value"] = True
        raise_cyclical = None
        try:
            self._value = self._new_value(ignore_match=True)
        except CyclicalDependencyError as e:
            raise_cyclical = str(e)
        if raise_cyclical:
            raise CyclicalDependencyError("value of " + repr(self) + " -> " + raise_cyclical)
        self.solidified["value"] = True
        self.being_solidified["value"] = False
        return self._value

    value = property(fget=_getvalue)

    # This is to assist with the DataClass percolate-up-through-baseclasses functionality.
    def _new_value(self, ignore_match=False):
        return self.new_value()

    def _getlength(self):
        if self.solidified["length"]:
            return self._length
        if self.being_solidified["length"]:
            raise CyclicalDependencyError("length of " + repr(self))
        self.being_solidified["length"] = True
        raise_cyclical = None
        try:
            self._length = self.bitlength()
        except CyclicalDependencyError as e:
            raise_cyclical = str(e)
        if raise_cyclical:
            raise CyclicalDependencyError("length of " + repr(self) + " -> " + raise_cyclical)
        self.solidified["length"] = True
        self.being_solidified["length"] = False
        return self._length

    length = property(fget=_getlength)

    def match(self,dataobj,strict=True):
        self._matching_mode = True
        matchresult = self.do_match(dataobj, strict=strict)
        if matchresult is None:
            self._matching_mode = False
            ret = Match(dataobj)
            return ret
        newvalue, matchlength = matchresult
        self._match = newvalue
        self._matching_mode = False
        #if not strict:
        self.solidified["value"] = False
        return Match(dataobj, matchlength)

    def _recursive_check_if_dependency_domain_is_matched(self,dependency_domain):
        deps = list(self.dependencies[dependency_domain].values())
        if not len(deps):
            return self._match is not _None


    def __repr__(self):
        args = self.display_args
        kwargs = self.display_kwargs
        argstring = ",".join(["{}".format(value) for value in args])
        kwargstring = ",".join(["{}={}".format(key, value) for key, value in kwargs.items()])
        ret = "{}({})".format(self.__class__.__name__.rstrip("_"),
                              ",".join(list(filter(None, [argstring, kwargstring]))))
        if self._value != _None:
            if hasattr(self._value, "__iter__"):
                if len(self._value) > 10:
                    ret += " [{}... (length {})]".format(self._value[:8], len(self._value))
                else:
                    ret += " [{}]".format(self._value)
            else:
                ret += " [{}]".format(self._value)
        return ret

    def traverse(self):
        yield self
        for depobj in self.all_dependencies.values():
            yield from depobj.traverse()

    def replace_all(self, old, new):
        for depname,dep in self.all_dependencies.items():
            if dep is old:
                setattr(self, depname, new)
            else:
                dep.replace_all(old, new)

    def baseclass(self):
        raise NotImplementedError()

    def new_value(self):
        raise NotImplementedError()

    # Return an integer representing how many bits this object will take to
    # represent when added to a Data object. If ambiguous, return None.
    def bitlength(self):
        raise NotImplementedError()

    def is_numeric(self):
        raise NotImplementedError()

    @property
    def endianness(self):
        return self.endianness if hasattr(self, "_endianness") else None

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
    def do_match(self,dataobj, strict=True):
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
class LazyWrapper(LazyClass, globaltype=True):

    # If the user tries to do something like String("A")+UInt(8), then the framework
    # should raise an error. It would be possible to explicitly prevent adding any
    # LazyClass objects that do not share the same class, but then it would prevent
    # the user from doing something like String("A")+RandomAscii(5). The framework
    # needs a way to identify that both String and RandomAscii are compatible, since
    # they are both subclasses of Bytes and therefore can be combined, while
    # recognizing that String and UInt are incompatible since their closest common
    # parent class is not one that can be added to a Data object.
    def baseclass(self):
        for depname,dep in self.all_dependencies.items():
            if isinstance(dep, Types.get_global_type("DataClass")):
                if self._baseclass is None:
                    self._baseclass = dep.baseclass()
                else:
                    if not isinstance(dep, self._baseclass):
                        raise DataClassMixingError("DataClass of type {} does not mix with DataClasses of generic type {}".format(type(dep), self.baseclass))
        return self._baseclass

def MangleHandler(controller_name):
    def mangle_wrapper(func):
        func.mangle_handler = True
        func.mangle_controller_name = controller_name
        return func
    return mangle_wrapper
# def MangleHandler(func):
#     func.mangle_handler = True
#     return func

# DataClasses are objects which symbolically represent basic data types such
# as integers or strings, representing a mapping between their symbolic value
# and their bitwise representation when they are added to a Data object.
class DataClassMeta(LazyClassMeta, globaltype=True):
    def __new__(mcs,name,bases,attrs,**kwargs):
        attrs["is_baseclass"] = kwargs["baseclass"] if "baseclass" in kwargs else False
        attrs["do_evaluate"] = kwargs["evaluate"] if "evaluate" in kwargs else False
        return LazyClassMeta.__new__(mcs,name,bases,attrs,**kwargs)

class DataClass(LazyClass, metaclass=DataClassMeta, globaltype=True, baseclass=True):
    def baseclass(self):
        if self._baseclass is not None:
            return self._baseclass
        if self.is_baseclass:
            self._baseclass = self.__class__
        else:
            for cls in self.__class__.__mro__:
                if hasattr(cls,"is_baseclass") and cls.is_baseclass:
                    self._baseclass = cls
                    break
        if self._baseclass is None:
            self._baseclass = self.__class__
        return self._baseclass

    def typecast_to_super(self):
        raise NotImplementedError()

    mangle_weights = NotImplemented

    def mangle_once(self, super_type=None):
        if super_type is None:
            super_type = type(self)

        callbacks = OrderedDict()

        # by using __dict__ instead of __dir__, we only get the functions that are specified
        # in this specific class definition, instead of those that may be inherited from base
        # classes.
        for attrname,attr in super_type.__dict__.items():
            if not callable(attr):
                continue
            if not hasattr(attr,"mangle_handler"):
                continue
            callbacks[attrname] = (attr.mangle_controller_name,attr)

        composite_weights = {}
        for callback_name,tup in callbacks.items():
            controller_name,callback = tup
            composite_weights[callback_name] = getattr(self,controller_name)[callback_name]

        if len(composite_weights):
            return callbacks[Choose(composite_weights)][1](self)
        else:
            return None

    def _new_value(self, ignore_match=False):
        mro = self.__class__.__mro__
        if ignore_match or self._match is _None:
            ret = self.new_value()
        else:
            ret = self._match

        for i,cls in enumerate((type(self),*mro)):
            if hasattr(cls,"do_evaluate") and cls.do_evaluate:
                if issubclass(cls, DataClass):
                    mangle_result = DataClass.mangle_once(self, cls)
                    if mangle_result is not None:
                        ret = mangle_result
                        # this is hacky but necessary for the typecast_to_super() call below.
                        self._value = ret
                        self.solidified["value"] = True
            if "typecast_to_super" in cls.__dict__ and not cls.__name__=="DataClass":
                typecast_func = cls.__dict__["typecast_to_super"]
                typecast_func(self)

        return ret


class Op(LazyWrapper, globaltype=True):
    class _UnusedParameter:
        pass
    target = Parameter(value_affects=["length","value"])
    opname = Parameter(value_affects=["length","value"])

    # this is hacky but should do the trick for magic methods, as no magic methods
    # currently exist that take more than two operands.
    arg0 = Parameter(default=_UnusedParameter, value_affects=["length", "value"])
    arg1 = Parameter(default=_UnusedParameter, value_affects=["length", "value"])

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.arg_ct = 0
        for i in range(10):
            if getattr(self,"_arg{}".format(i)) is Op._UnusedParameter:
                break
            self.arg_ct += 1

    @property
    def endianness(self):
        target_endianness = self._target.endianness if hasattr(self._target, "_endianness") else None
        if target_endianness is None:
            return None
        if self.opname in LAZY_METHOD_SINGULAR_OPERATIONS:
            return target_endianness
        arg_endianness = self._arg0.endianness if hasattr(self._arg0, "endianness") else None
        if arg_endianness != target_endianness:
            raise Exception("Ambiguous endianness")
        return target_endianness

    def args(self):
        return [getattr(self, "arg{}".format(i)) for i in range(self.arg_ct)]

    # def is_terminal(self):
    #     if self.target.is_terminal():
    #         for depname,dep in self.all_dependencies.items():
    #             if not dep.is_terminal():
    #                 return False
    #         return True
    #     return False

    def new_value(self):
        return getattr(self.target,self.opname)(*self.args())

    def bitlength(self):
        # Numeric op targets do not change their bitlengths when operations are
        # applied to them.
        if self.is_numeric():
            if self.opname in ["__hash__","__len__"]:
                #raise Exception("The output of the {} operation is a number without a bitlength. Please cast to a numeric DataClass first.".format(self.opname))
                return None
            return self._target.bitlength()

        # At this point, we are certain that the target of this operation is
        # non-numeric, that is, stringlike.

        # __add__, __mul__, and __rmul__ are the only three operations that can
        # change the bitlength of a stringlike DataClass.
        targetlen = self._target.bitlength()
        if self.opname == "__add__":
            if isinstance(self._arg0, Types.get_global_type("LazyClass")):
                return targetlen + self._arg0.bitlength()
            return targetlen + len(self.arg0)
        if self.opname in ["__mul__","__rmul__"]:
            return targetlen * self.arg0
        # return targetlen
        #raise Exception("The output of the {} operation on a stringlike DataClass object is not stringlike, so its bitlength is ambiguous.".format(self.opname))
        return _None

    def is_numeric(self):
        # There is no operation that can be applied to a Python number (aside from
        # __repr__ or __str__, which are avoided in this framework) to return a
        # string. So, if the target is numeric, this Op should also behave as if
        # it were numeric.
        if self._target.is_numeric():
            return True

        # At this point, we are certain that the target of this operation is
        # non-numeric, that is, stringlike.

        # __hash__ and __len__ are the only two magic methods that can be called
        # on a Python string to return a number.
        if self.opname in ["__hash__","__len__"]:
            return True
        return False

    def do_match(self, dataobj, strict=True):
        # The following are the cases to consider:
        #    1. A match has already been evaluated for the Op's target
        #       1. The operands are either not LazyClasses or they have been matched already
        #          - Apply the Op to the matched value, creating a new, modified value to look for
        #          - Stick this new, modified value into a new instance of the target's class
        #          - Call the new instance's match() method
        #       2. The operands are LazyClasses and they are forward-references
        #    2. A match has not yet been evaluated for the Op's target
        if self._target._match == _None:
            raise Exception("Parsing not yet supported for Op objects with forward references as the target")
        else:
            params = [self._arg0] if self._arg0 is not self._UnusedParameter else []
            for param in params:
                if hasattr(param, "_match") and param._match != None:
                    raise Exception("Parsing not yet supported for Op objects")
                elif not isinstance(param, LazyClass):
                    raise Exception("Parsing not yet supported for Op objects")
                else:
                    raise Exception("Parsing not yet supported for Op objects with forward references as parameters")

    def __repr__(self):
        target = self._target
        targetrepr = repr(target) if not hasattr(target,"__oprepr__") else target.__oprepr__()
        if self.opname in LAZY_METHOD_SINGULAR_OPERATIONS:
            return LAZY_METHOD_SINGULAR_OPERATIONS[self.opname].format(targetrepr)
        if self.opname in LAZY_METHOD_ORDER_OF_OPERATIONS:
            child = self._arg0
            childrepr = repr(child) if not hasattr(child,"__oprepr__") else child.__oprepr__()

            # TODO: investigate bug where the following:
            #        If(self["a"]<2,UInt(8,1),UInt(8,2))
            #    prints as:
            #        If(Op(Node(/a)[...nodevalue...],__lt__,2),UInt(8,1),UInt(8,2))
            #    instead of:
            #        If(Node(/a)<2,UInt(8,1),UInt(8,2))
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





















