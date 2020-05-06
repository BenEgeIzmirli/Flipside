from Flipside.Types import *
from Flipside.Exceptions import *
import builtins
from collections import MutableSequence, MutableSet, MutableMapping, OrderedDict, defaultdict
import copy

__all__ = [
    "InstanceVariable",
    "CachedProperty",
    "Parameter",
    "ConfigParameter",
    "StrictnessConfigParameter",
    "MangleControllerConfigParameter",
    "MPC_Adapter",
    "MPC_GetterCallback",
    "MPC_SetterCallback",
    "MPC_DellerCallback",
    "ManagedParameterClass"
]


# todo: add a flag to optionally optimize with functools? look into the documentation of that...

__FLAVOR = "custom"


class _NoneType(FlipsideType, globaltype=True):
    def __repr__(self):
        return "_None"


class _None(FlipsideObject, metaclass=_NoneType, globaltype=True):
    def __repr__(self):
        return "_None"


class Varspec(OrderedDict):
    @property
    def args(self):
        ret = OrderedDict()
        for argname, param in self.items():
            if not param.is_kwarg:
                ret[argname] = param
        return ret

    @property
    def kwargs(self):
        ret = OrderedDict()
        for argname, param in self.items():
            if param.is_kwarg:
                ret[argname] = param
        return ret

    def add_variable(self, name, paramobj, allow_overrides=True):
        if name in self:
            if self[name].static:
                raise InstanceVariableExceptions.StaticVariableOverride(
                    f"The variable {name} cannot be overridden because it is static."
                )
            if not allow_overrides:
                # if the existing paramobj and the new paramobj were both defined in the same class,
                # this is not an override, but just a re-inheritance of the same original InstanceVariable.
                if self[name].defined_in_class is not paramobj.defined_in_class:
                    raise InstanceVariableExceptions.IllegalOverride(
                        f"The variable {name} cannot be overridden in this context."
                    )
        self[name] = paramobj


# This is a class that defines most magic methods to a null operation, just to keep the static analyzers of the world
# happy. Otherwise they show highlights everywhere we try to do operations between InstanceVariable objects.
class OperationsNullDefinedObject(FlipsideObject):
    __bool__ = __contains__ = __index__ = __ge__ = __gt__ = __le__ = __lt__ = __ne__ = __abs__ = \
    __add__ = __and__ = __bytes__ = __ceil__ = __complex__ = __divmod__ = __float__ = __floor__ = \
    __floordiv__ = __int__ = __invert__ = __len__ = __lshift__ = __matmul__ = __mod__ = __mul__ = \
    __neg__ = __or__ = __pos__ = __pow__ = __radd__ = __rand__ = __rdivmod__ = __rfloordiv__ = \
    __rlshift__ = __rmatmul__ = __rmod__ = __rmul__ = __ror__ = __round__ = __rpow__ = __rrshift__ = \
    __rshift__ = __rsub__ = __rtruediv__ = __rxor__ = __sub__ = __truediv__ = __xor__ = lambda self, other=None: None


# todo: introduce a new InstanceVariable type that handles typechecking of lists

class _NonDeepcopyingList(list):
    def __deepcopy__(self, memodict):
        return _NonDeepcopyingList([e for e in self])

# todo: refactor "if not hasattr(...):" type snippets to utilize the third argument of getattr()!

# These cannot be passed to a ManagedParameterClass object through the constructor, they are simply
# managed instance variables that will be enumerated in the varspec (and so can be lazy), but not in
# the argspec (and so won't be accepted as arguments to the class constructor).
# todo: implement private attribute
# todo: a fun challenge would be to implement a protected attribute. Maybe using something like a CSRF token?
class InstanceVariable(OperationsNullDefinedObject, globaltype=True):

    _accepted_kwargs = {
        "immutable" : False,
        "static" : False,
        "print_accesses" : False
    }
    __slots__ = [
        "default",
        "typing",
        "validation_callback",
        "callbacks",
        "_promises_resolved",
        "defined_in_class"
    ] + list(_accepted_kwargs.keys())

    def __init__(self,
                 default=_None,
                 typing=None,
                 validation_callback=None,
                 **kwargs):
        self.default = default
        if not typing is None and not isinstance(typing, list) and not isinstance(typing, tuple):
            typing = [typing]
        self.typing = typing
        self.validation_callback = validation_callback
        self.callbacks = {
            "getter" : _NonDeepcopyingList(),
            "setter" : _NonDeepcopyingList(),
            "deller" : _NonDeepcopyingList()
        }
        self._promises_resolved = False
        self.defined_in_class = None

        consumed = set()
        for kwargname, kwargval in kwargs.items():
            if kwargname not in self._accepted_kwargs:
                raise InstanceVariableExceptions.UnrecognizedArgumentException(
                    f"Unrecognized parameter {kwargname} provided to {self.__class__.__name__}. "+
                    f"Accepted parameters are: {list(self._accepted_kwargs.keys())}"
                )
            setattr(self, kwargname, kwargval)
            consumed.add(kwargname)
        for kwargname, kwargdefaultval in self._accepted_kwargs.items():
            if kwargname in consumed:
                continue
            setattr(self, kwargname, kwargdefaultval)

    def has_default_value(self):
        return self.default is not _None

    def validate(self, obj):
        if self.typing:
            if not self.typecheck(obj):
                raise InstanceVariableExceptions.ValidationFailure.TypingConflict(
                    f"The value with type {type(obj)} conflicts with the variable's typing schema of {self.typing}"
                )
        if self.validation_callback:
            if hasattr(self.validation_callback, "__self__"): # if it has this, it is a bound method.
                validation_result = self.validation_callback(self, obj)
            else:
                validation_result = self.validation_callback(obj)
            if not validation_result:
                raise InstanceVariableExceptions.ValidationFailure(
                    f"The value {obj} failed the provided validation callback procedure."
                )

        return True

    # todo: look into replacing this with the typing library for efficiency
    def typecheck(self, obj):
        if not self.typing:
            return True
        if not self._promises_resolved:
            failed_resolve = False
            for i in range(len(self.typing)):
                typ = self.typing[i]
                if isinstance(typ, TypePromise):
                    self.typing[i] = typ.resolve()
                    if isinstance(self.typing[i], TypePromise):
                        failed_resolve = True
            self._promises_resolved = not failed_resolve
        for typ in self.typing:
            if isinstance(typ, TypePromise):
                # pass the type check if the type is not yet resolved
                continue
            if hasattr(obj, "__mpc_isinstance__"):
                if obj.__mpc_isinstance__(typ):
                    return True
            else:
                if isinstance(obj, typ):
                    return True
        return False


class CachedProperty(InstanceVariable, globaltype=True):
    __slots__ = ["getter", *InstanceVariable.__slots__]
    def __init__(self,
                 getter=None,
                 typing=None,
                 validation_callback=None,
                 **kwargs):
        super().__init__(_None, typing, validation_callback, **kwargs)
        self.getter = getter

    def has_default_value(self):
        return False


# These can be passed to a ManagedParameterClass object through the constructor.
class Parameter(InstanceVariable, globaltype=True):
    __slots__ = ["is_kwarg", *InstanceVariable.__slots__]
    def __init__(self,
                 default=_None,
                 typing=None,
                 validation_callback=None,
                 **kwargs):
        super().__init__(default, typing, validation_callback, **kwargs)
        self.is_kwarg = self.has_default_value()


class ConfigParameter(Parameter, globaltype=True):
    # we require a default value for all ConfigParameters, so that every DataClass
    # object works out-of-the-box by just specifying the desired value, and also
    # so that all ConfigParameters are kwargs instead of regular args.
    def __init__(self, default, typing=None, validation_callback=None, **kwargs):
        self.is_kwarg = True
        super().__init__(default, typing, validation_callback, **kwargs)


class StrictnessConfigParameter(ConfigParameter, globaltype=True):
    def __init__(self, default=1.0, **kwargs):
        validation_callback = lambda strictness: -1.0 <= strictness and strictness <= 1.0
        super().__init__(default, typing=[int, float], validation_callback=validation_callback, **kwargs)


class MangleControllerConfigParameter(ConfigParameter, globaltype=True):
    def __init__(self, default, **kwargs):
        # all keys must be strings or None, and all values must be either integers or floats.
        validation_callback=lambda d: all(type(k) in (str, type(None)) and type(v) in (int, float) for k, v in d.items())
        super().__init__(default, typing=[dict], validation_callback=validation_callback, **kwargs)


def MPC_Adapter(targetname):
    def func_giver(func):
        func.__mpc_adapter__ = targetname
        return func
    return func_giver


def MPC_GetterCallback(func):
    func.__mpc_callback__ = "getter"
    return func


def MPC_SetterCallback(func):
    func.__mpc_callback__ = "setter"
    return func


def MPC_DellerCallback(func):
    func.__mpc_callback__ = "deller"
    return func

class ManagedParameterClassMeta(FlipsideType):

    @classmethod
    def _recursive_enumerate_mpc_bases(mcs, bases):
        ret = []
        for base in bases:
            if not hasattr(base, "__mpc__"):
                continue
            # if base is ManagedParameterClass:
            #     continue
            ret.append(base)
            ret.extend(mcs._recursive_enumerate_mpc_bases(base.__bases__))
        return ret

    @classmethod
    def resolve_inheritances(mcs, name, bases, attrs, **kwargs):
        original_attrnames = [attrname for attrname in attrs.keys()]
        attrs["inherited_callbacks"] = {"getter":[], "setter":[], "deller":[]}
        if "inherit_callbacks" in kwargs and not kwargs["inherit_callbacks"]:
            attrs["inherit_callbacks"] = False
        else:
            attrs["inherit_callbacks"] = True
            for base in bases:
                if hasattr(base, "mpc_callbacks"):
                    for typ in ["getter", "setter", "deller"]:
                        attrs["inherited_callbacks"][typ] = [*attrs["inherited_callbacks"][typ], *base.mpc_callbacks[typ]]

        attrs["mpc_callbacks"] = attrs["inherited_callbacks"].copy()
        for typ in ["getter", "setter", "deller"]:
            attrs["mpc_callbacks"][typ] = attrs["mpc_callbacks"][typ].copy()


        attrs["inherited_adapters"] = {}
        if "inherit_adapters" in kwargs and not kwargs["inherit_adapters"]:
            attrs["inherit_adapters"] = False
        else:
            attrs["inherit_adapters"] = True
            for base in bases:
                if hasattr(base, "mpc_adapters"):
                    attrs["inherited_adapters"] = {**attrs["inherited_adapters"], **base.mpc_adapters}
        attrs["mpc_adapters"] = attrs["inherited_adapters"].copy()

        # In this case, the user has instructed this class definition to not inherit any of the
        # base classes' argspec parameters. This means that we do not want to inherit any Parameter
        # objects (except for ConfigParameters), but we want to keep inheriting all other InstanceVariable
        # objects.
        if "inherit_parameters" in kwargs and not kwargs["inherit_parameters"]:
            # First, we initialize the argspec and varspec to get rid of all Parameter inheritances.
            # ConfigParameters and InstanceVariable objects still get inherited.
            attrs["argspec"] = Varspec()
            attrs["varspec"] = Varspec()
            for base in bases:
                if hasattr(base, "__mpc__"):
                    # We want all InstanceVariable objects that are not Parameters. However,
                    # we want to continue inheriting ConfigParameters.
                    for name, varobj in copy.deepcopy(base.varspec).items():
                        if isinstance(varobj, Parameter):
                            continue
                        # we disallow overrides here because it is ambiguous how to resolve the name
                        # binding if two distinct bases specify two distinct InstanceVariable objects
                        # bound to the same property name.
                        if isinstance(varobj, ConfigParameter):
                            attrs["argspec"].add_variable(name, varobj, allow_overrides=False)
                        attrs["varspec"].add_variable(name, varobj, allow_overrides=False)

            do_redefine = True

        # In this case, we inherit none of the InstanceVariable objects from the parent classes.
        elif "inherit_variables" in kwargs and not kwargs["inherit_variables"]:
            attrs["argspec"] = Varspec()
            attrs["varspec"] = Varspec()
            do_redefine = True

        # Otherwise, we inherit all InstanceVariable objects defined in the base classes.
        else:
            attrs["argspec"] = Varspec()
            attrs["varspec"] = Varspec()
            for base in bases:
                if hasattr(base, "__mpc__"):
                    # we disallow overrides here because it is ambiguous how to resolve the name
                    # binding if two distinct bases specify two distinct InstanceVariable objects
                    # bound to the same property name.
                    for varname, var in copy.deepcopy(base.varspec).items():
                        if isinstance(var, Parameter):
                            attrs["argspec"].add_variable(varname, var, allow_overrides=False)
                        attrs["varspec"].add_variable(varname, var, allow_overrides=False)

            do_redefine = False


        # At this point, all relevant base class InstanceVariable definitions should be consumed
        # into the argspec and varspec keys of attrs. However, what happens to the attributes that
        # were not inherited?
        #
        # Since non-inherited InstanceVariables do not have a definition specific to this class
        # definition, and since __getattribute__ performs an attribute name lookup on the base
        # classes if it can't find the attribute locally, this means that, if one of the bases
        # has a argument "var" in its varspec, it will have a property object bound to the "var"
        # attribute name in the parent class definition, which will be returned by __getattribute__.
        # This is bad because the give_[getter/setter/deller] functions depend on both a) "var"
        # in the varspec and b) the _var attribute existing in the current class instance!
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
        if do_redefine:
            # First, we enumerate the variables that need to be redefined in this class definition:
            redefine = defaultdict(list)
            for base in bases:
                if hasattr(base, "__mpc__"):
                    for varname, var in base.varspec.items():
                        redefine[varname].append(var)
            for varname, var in attrs["varspec"].items():
                del redefine[varname]

            # Next, we check if any of the non-inherited variables were static. If they were, then it
            # is disallowed to prevent them from being inherited.
            for varname, varlist in redefine.items():
                for var in varlist:
                    if var.static:
                        raise InstanceVariableExceptions.StaticVariableOverride(
                            f"Class {name} disallowed the inheriting of the attribute {varname}. This was illegal "+
                            f"because the attribute was declared to be static by the parent class {var.defined_in_class}."
                        )

            # Finally, we define a trivial property object for each non-inherited attribute and bind it to
            # the property name.
            for propname in redefine:
                def raiser(self, *args):
                    raise AttributeError(f"attribute '{propname}' was not inherited from this class' bases")
                prop = property(raiser, raiser, raiser)
                attrs[propname] = attrs[f"_{propname}"] = prop

        # now that all inheritances are properly merged into the current object, we can check if any of the
        # new attributes defined in this class definition conflict with any static InstanceVariables defined
        # in the parent classes.
        for varname, paramobj in attrs["varspec"].items():
            if paramobj.static:
                if varname in original_attrnames:
                    raise InstanceVariableExceptions.StaticVariableOverride(
                        f"The variable {varname}, inherited from {paramobj.defined_in_class}, cannot be overridden " +
                        f"in the class {name} because it was declared as static."
                    )

        return attrs

    @staticmethod
    def _initfunc(self, *args, **kwargs):
        if len(args)+len(kwargs) > len(self.argspec):
            raise ManagedParameterClassExceptions.InitArgumentHandling(
                f"Too many arguments passed to class {self.__class__.__name__} - "+
                f"valid arguments are {list(self.argspec.keys())}"
            )

        # These are for the __repr__ function to output more meaningful strings.
        self.mpc_display_args = []
        self.mpc_display_kwargs = OrderedDict()

        handled = {argname:False for argname in self.argspec}
        for i, argname in enumerate(self.argspec):
            if i<len(args):
                setattr(self, argname, args[i])
                self.mpc_display_args.append(args[i])
                handled[argname] = True
            else:
                break
        for argname, argvalue in kwargs.items():
            if handled[argname]:
                raise ManagedParameterClassExceptions.InitArgumentHandling(
                    f"Multiple values defined for argument {argname}"
                )
            setattr(self, argname, argvalue)
            self.mpc_display_kwargs[argname] = argvalue
            handled[argname] = True

        for argname, param in self.argspec.items():
            if not handled[argname]:
                if param.is_kwarg:
                    setattr(self, argname, param.default)
                else:
                    raise ManagedParameterClassExceptions.InitArgumentHandling(
                        f"Argument {argname} does not have a default value, and was not assigned a value."
                    )

        if hasattr(self, "__mpc_init__"):
            self.__mpc_init__()
            for base in self.__mpc_bases__:
                if hasattr(base, "__mpc_init__"):
                    base.__mpc_init__(self)


    def __new__(mcs, name, bases, attrs, **kwargs):
        if "__init__" in attrs and name != "ManagedParameterClass":
            raise ManagedParameterClassExceptions.InitDisallowedInMPCImplementations(
                "__init__ cannot be used in MPC implementations. Instead, declare the instance variables in the class "+
                "definition and implement __mpc_init__(self)."
            )

        attrs["__init__"] = mcs._initfunc
        if not len(bases):
            bases = (object, )
        attrs["__mpc_bases__"] = tuple(mcs._recursive_enumerate_mpc_bases(bases))
        mcs.resolve_inheritances(name, bases, attrs, **kwargs)

        instancevariables_defined_in_this_class_definition = mcs._do___new___stuff(attrs)


        if "__meta_new_callback__" in attrs:
            attrs["__meta_new_callback__"].__func__(mcs, name, bases, attrs, **kwargs)
        for base in attrs["__mpc_bases__"]:
            # by using __dict__ instead of __dir__, we only get the functions that are specified
            # in this specific class definition, instead of those that may be inherited from base
            # classes.
            if "__meta_new_callback__" in base.__dict__:
                base.__meta_new_callback__(mcs, name, bases, attrs, **kwargs)

        ret = FlipsideType.__new__(mcs, name, bases, attrs, **kwargs)


        for adaptername in attrs["mpc_adapters"].keys():
            cls, func = attrs["mpc_adapters"][adaptername]
            if cls is None:
                attrs[adaptername] = (ret, func)

        for typ in ["getter", "setter", "deller"]:
            for i in range(len(attrs["mpc_callbacks"][typ])):
                cls, func = attrs["mpc_callbacks"][typ][i]
                if cls is None:
                    attrs["mpc_callbacks"][typ][i] = (ret, func)

        for instancevariable in instancevariables_defined_in_this_class_definition:
            instancevariable.defined_in_class = ret
        return ret

    @classmethod
    def _do___new___stuff(mcs, attrs):

        instancevariables_defined_in_this_class_definition = mcs.consume_parameters(attrs)

        varspec = attrs["varspec"]

        for varname, var in varspec.items():
            if isinstance(var, get_global_type("CachedProperty")):
                attrs[varname] = property(
                    mcs.give_cached_getter(varname, var.getter, attrs),
                    mcs.give_setter(varname, attrs),
                    mcs.give_deller(varname, attrs)
                )
            else:
                attrs[varname] = property(
                    mcs.give_getter(varname, attrs),
                    mcs.give_setter(varname, attrs),
                    mcs.give_deller(varname, attrs)
                )
            # we need to manually assign the default values so that they
            # can be accessed before their value is explicitly assigned.
            if var.has_default_value():
                # If we just set attrs["_"+varname] = var.default, this will work for immutable types, but not
                # for mutable types. Declaring an InstanceVariable in the class definition of a ManagedParameterClass
                # object purports to replace the following pattern:
                #    class test:
                #        def __init__(self):
                #            self.a = {}
                # with the following:
                #    class test(ManagedParameterClass):
                #        a = InstanceVariable({})
                # however, the second example above actually emulates the behavior of the following:
                #    class test:
                #        def __init__(self, a={}):
                #            self.a = a
                # This is different from the intended outcome for a very subtle reason - the mutable default parameter
                # passed to __init__ is assigned to self.a in both this class and any subclasses. Take the following
                # example code:
                #    class test2(test): pass
                #    t = test()
                #    t2 = test2()
                #    t.a["foo"] = "bar"
                # At this point, if test was defined as the first class definition above, then t2.a would still be an
                # empty dictionary. But, if test was defined as the third class definition above, then t2.a would now
                # be {"foo":"bar"}. This is because the reference does not change - the default value is mutable and
                # both t.a and t2.a point to the same dict object.
                #
                # I assume that the user basically never wants to pass the mutable object by reference as in the third
                # class definition above, and instead that they clearly meant something more like the first class
                # definition above. So, I deepcopy the default argument value if it is mutable.
                default = var.default
                default_type = default.__class__
                default_typename = default_type.__name__
                default_type_is_builtin_type = default_typename in dir(builtins) and default_type is getattr(builtins, default_typename)

                if default_type_is_builtin_type:
                    is_mutable = issubclass(default_type, (MutableSequence, MutableSet, MutableMapping))
                else: # we're dealing with a user-defined type
                    is_mutable = True

                if is_mutable:
                    new_value = copy.deepcopy(default)
                else:
                    new_value = default # immutable objects will not change so we can do this just fine

                attrs["_"+varname] = new_value
            else:
                attrs["_"+varname] = _None
        return instancevariables_defined_in_this_class_definition

    @classmethod
    def consume_parameters(mcs, attrs):
        instancevariables_defined_in_this_class_definition = []

        argspec = attrs["argspec"]
        varspec = attrs["varspec"]

        remove = []
        for attrname, attr in attrs.items():
            if callable(attr) and hasattr(attr, "__mpc_callback__"):
                typ = attr.__mpc_callback__
                # This None will be replaced with the instantiated class definition
                attrs["mpc_callbacks"][typ].insert(0, (None, attr))

            if callable(attr) and hasattr(attr, "__mpc_adapter__"):
                # This None will be replaced with the instantiated class definition
                attrs["mpc_adapters"][attr.__mpc_adapter__] = (None, attr)

            if not isinstance(attr, InstanceVariable):
                if attrname in argspec:
                    del argspec[attrname]
                if attrname in varspec:
                    del varspec[attrname]
                continue

            for typ in ["getter", "setter", "deller"]:
                attr.callbacks[typ].extend(attrs["mpc_callbacks"][typ])
            instancevariables_defined_in_this_class_definition.append(attr)
            varspec[attrname] = attr
            if isinstance(attr, Parameter):
                argspec[attrname] = attr
            else:
                if attrname in argspec:
                    del argspec[attrname]
            remove.append(attrname)
        for r in remove:
            del attrs[r]

        # Reorganize the argspec so that the ConfigParameter objects are all at the end
        reorder = [
            attrname for attrname, paramobj in argspec.items()
            if isinstance(paramobj, ConfigParameter)
        ]
        for attrname in reorder:
            argspec.move_to_end(attrname)
        return instancevariables_defined_in_this_class_definition

    @staticmethod
    def validate(operation_name, self, paramobj, attrname, ret, changes):
        if not len(changes):
            finalvalue = ret
        else:
            _, finalvalue = changes[-1]
        try:
            paramobj.validate(finalvalue)
        except InstanceVariableExceptions.ValidationFailure as e:
            errmsg = f"Variable {attrname} failed its validation in the {operation_name}."
            if finalvalue is not ret:
                def add_object_to_errstr(obj, clsname="original"):
                    global errmsg
                    try:
                        errmsg += f"\n   {clsname} : {obj}"
                    except:
                        errmsg += f"\n   {clsname} : {type(obj)}"
                        errmsg += " [error calling __repr__ on the object, so only its type is displayed]"
                errmsg += f"\nIts value was modified, in order, by the following callbacks:"
                add_object_to_errstr(ret)
                newret = ret
                for cls, newvalue in changes.items():
                    if newvalue is not newret:
                        add_object_to_errstr(newvalue, cls.__name__)
                    newret = newvalue
            raise type(e)(errmsg) from e

    # @staticmethod
    # def give_callbacks(callback_funcname, attrname, name, bases, attrs, inherit_callbacks):
    #     callbacks = OrderedDict()
    #     no_callbacks_below_this_class = attrs["varspec"][attrname].defined_in_class
    #     this_variable_is_defined_in_this_class_definition = no_callbacks_below_this_class is None
    #     if this_variable_is_defined_in_this_class_definition:
    #         if callback_funcname in attrs:
    #             callbacks[name] = attrs[callback_funcname]
    #
    #     if this_variable_is_defined_in_this_class_definition:
    #         iterate_through_parent_classes = inherit_callbacks
    #     else:
    #         iterate_through_parent_classes = True
    #
    #     if iterate_through_parent_classes:
    #         still_havent_reached_first_callback_parent_class = not this_variable_is_defined_in_this_class_definition
    #         for base in bases:
    #             if still_havent_reached_first_callback_parent_class:
    #                 if base is no_callbacks_below_this_class:
    #                     still_havent_reached_first_callback_parent_class = False
    #                 else:
    #                     continue
    #             if hasattr(base, callback_funcname):
    #                 callbacks[base.__name__] = getattr(base, callback_funcname)
    #             if not base.inherit_callbacks:
    #                 break
    #     return callbacks

    @classmethod
    def give_getter(mcs, attrname, attrs):
        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        callbacks = paramobj.callbacks["getter"]

        def getter(self):
            if self.varspec[attrname].print_accesses:
                print(f"get self.{attrname}    ( self: {self} )")
            ret = getattr(self, _attrname)
            if ret is _None:
                err = InstanceVariableExceptions.UnassignedValue(
                    f"The managed attribute \"{attrname}\" has no default value, "+
                    "so its value cannot be accessed before it is assigned a value."
                )
                err.attrname = attrname
                raise err
            newret = ret
            changes = []
            for cls, callback in callbacks:
                newret = callback(self, attrname, newret)
                changes.append((cls, newret))

            # todo: look into potentially removing this for performance gains, lean on validation done in setter instead
            mcs.validate("getter", self, paramobj, attrname, ret, changes)
            return newret
        return getter

    @classmethod
    def give_setter(mcs, attrname, attrs):
        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        callbacks = paramobj.callbacks["setter"]

        def setter(self, newval):
            if self.varspec[attrname].print_accesses:
                print(f"set self.{attrname} = {newval}    ( self: {self} )")
            if self.varspec[attrname].immutable and not getattr(self, _attrname) is _None:
                raise InstanceVariableExceptions.ImmutableVariableModification(
                    f"Cannot reassign the value of the immutable variable {attrname}"
                )

            newnewval = newval
            changes = []
            for cls, callback in callbacks:
                newnewval = callback(self, attrname, newnewval)
                changes.append((cls, newnewval))

            mcs.validate("setter", self, paramobj, attrname, newval, changes)
            setattr(self, _attrname, newnewval)

        return setter

    @classmethod
    def give_deller(mcs, attrname, attrs):
        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        callbacks = paramobj.callbacks["deller"]

        def deller(self):
            if self.varspec[attrname].print_accesses:
                print(f"del self.{attrname}    ( self: {self} )")
            if self.varspec[attrname].immutable and not getattr(self, _attrname) is _None:
                raise InstanceVariableExceptions.ImmutableVariableModification(
                    f"Cannot delete the value of the immutable variable {attrname}"
                )
            for cls, callback in callbacks:
                callback(self, attrname)

            setattr(self, _attrname, _None)

        return deller

    @classmethod
    def give_cached_getter(mcs, attrname, getterfunc, attrs):
        _attrname = "_{}".format(attrname)
        mcs_getterfunc = mcs.give_getter(attrname, attrs)
        mcs_setterfunc = mcs.give_setter(attrname, attrs)

        def getter(self):
            if self.varspec[attrname].print_accesses:
                print(f"get self.{attrname}    ( self: {self} )")
            ret = getattr(self, _attrname)
            if ret is _None:
                if self.varspec[attrname].print_accesses:
                    print(f"running getter callback for cached parameger{attrname}...")
                try:
                    if hasattr(getterfunc, "__self__"): # If it has this, it is a bound method.
                        ret = getterfunc()
                    else:
                        ret = getterfunc(self)
                except Exception as e:
                    raise InstanceVariableExceptions.UnassignedValueException(
                        f"Failed to generate a new value for the CachedProperty {attrname}"
                    ) from e
                mcs_setterfunc(self, ret)
            return mcs_getterfunc(self)
        return getter

    @classmethod
    def give_cached_setter(mcs, attrname, attrs):
        return mcs.give_setter(attrname, attrs)

    @classmethod
    def give_cached_deller(mcs, attrname, attrs):
        mcs_dellerfunc = mcs.give_deller(attrname, attrs)
        def deller(self):
            mcs_dellerfunc(self)
        return deller


class ManagedParameterClass(metaclass=ManagedParameterClassMeta, globaltype=True):
    __mpc__ = True

    # this does two things: firstly it significantly speeds up the MPC objects' attribute accesses, including
    # the implicit accesses performed by the property access hooks. Secondly, it blocks the user from using any
    # instance variables not specified through the MPC InstanceVariable interface, forcing implementations to
    # only use managed attributes, improving readability and more thoroughly enforcing the management contract.
    # With this defined, the only way for an MPC subclass to interact with instance variables is through
    # declaring them as InstanceVariables!
    __slots__ = ["mpc_display_args", "mpc_display_kwargs"]

    def cast_to(self, classname):
        try:
            return self.mpc_adapters[classname][1](self)
        except KeyError:
            raise ManagedParameterClassExceptions.MissingAdapterException(
                f"No adapter defined to cast {self.__class__.__name__} to {classname}"
            )

    def attribute_resolved(self, variablename):
        return getattr(self, f"_{variablename}") is not _None

    def __repr__(self):
        args = self.mpc_display_args
        kwargs = self.mpc_display_kwargs
        argstring = ", ".join(["{}".format(value) for value in args])
        kwargstring = ", ".join(["{}={}".format(key, value) for key, value in kwargs.items()])
        ret = "{}({})".format(self.__class__.__name__.rstrip("_"),
                              ", ".join(list(filter(None, [argstring, kwargstring]))))
        return ret

    # these two functions are just defined to fix those damn static analysis highlights.
    def __getattribute__(self, key):
        return object.__getattribute__(self, key)
    def __init__(self, *args, **kwargs):
        pass