from Flipside.util.Types import *
from Flipside.util.MagicMethods import OperationsNullDefinedObject
import Flipside.util.Exceptions as Exceptions
import Flipside.Config as Config
from Flipside.Interfaces.Verbosity import VerbosityInterface
import builtins
from collections import MutableSequence, MutableSet, MutableMapping, OrderedDict, defaultdict, ChainMap
import re
import copy

__all__ = [
    "InstanceVariable",
    "CachedProperty",
    "Parameter",
    "ConfigParameter",
    "StrictnessConfigParameter",
    "MangleControllerConfigParameter",
    "MPC_AdapterTo",
    "MPC_AdapterFrom",
    "MPC_GetterCallback",
    "MPC_SetterCallback",
    "MPC_DellerCallback",
    "MPC_NonInheriting_GetterCallback",
    "MPC_NonInheriting_SetterCallback",
    "MPC_NonInheriting_DellerCallback",
    "ManagedParameterClass"
]

# todo: add type assertions for functions, both input parameters and return values

# todo: add a flag to optionally optimize with functools? look into the documentation of that...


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
                raise Exceptions.ManagedParameterClass.InstanceVariable.StaticVariableOverrideException(
                    f"The variable {name} cannot be overridden because it is static."
                )
            if not allow_overrides:
                # if the existing paramobj and the new paramobj were both defined in the same class,
                # this is not an override, but just a re-inheritance of the same original InstanceVariable.
                if self[name].defined_in_class is not paramobj.defined_in_class:
                    raise Exceptions.ManagedParameterClass.InstanceVariable.IllegalOverrideException(
                        f"The variable {name} cannot be overridden in this context."
                    )
        self[name] = paramobj

    def __setitem__(self, attribute_name, paramobj):
        assert isinstance(paramobj, InstanceVariable)

        # Inform the InstanceVariable object of its attribute name in its containing class.
        paramobj.attribute_name = attribute_name

        super().__setitem__(attribute_name, paramobj)

# todo: introduce a new InstanceVariable type that handles typechecking of lists

class _NonDeepcopyingList(list):
    def __deepcopy__(self, memodict):
        return _NonDeepcopyingList([e for e in self])

# todo: refactor "if not hasattr(...):" type snippets to utilize the third argument of getattr()!


class VariableAttribute(OperationsNullDefinedObject, FlipsideObject, globaltype=True):

    _accepted_kwargs = {
        "immutable" : False,
        "static" : False,
        "print_accesses" : False,
        "cached_verbosity" : None
    }
    __slots__ = [
        "default",
        "typing",
        "not_typing",
        "validation_callback",
        "callbacks",
        "_promises_resolved",
        "__mpc_block_print_access_recursion__",
        "_verbosity"
    ] + list(_accepted_kwargs.keys())

    def __init__(self,
                 default=_None,
                 typing=None,
                 not_typing=None,
                 validation_callback=None,
                 **kwargs):
        self.default = default
        if not typing is None and not isinstance(typing, list):
            if isinstance(typing, tuple):
                typing = list(typing)
            else:
                typing = [typing]
        if not not_typing is None and not isinstance(not_typing, list):
            if isinstance(not_typing, tuple):
                not_typing = list(not_typing)
            else:
                not_typing = [not_typing]
        self.typing = typing if typing is not None else []
        self.not_typing = not_typing if not_typing is not None else []
        self.validation_callback = validation_callback
        self.callbacks = {
            "getter" : _NonDeepcopyingList(),
            "setter" : _NonDeepcopyingList(),
            "deller" : _NonDeepcopyingList()
        }
        self._promises_resolved = False
        self._defined_in_class = None
        self.attribute_name = None

        # This is necessary because without this, if the __repr__ function of an MPC relies on the value of a managed
        # attribute that is of the object's own type, we enter an infinite recursive loop when printing our __repr__.
        self.__mpc_block_print_access_recursion__ = False

        consumed = set()
        for kwargname, kwargval in kwargs.items():
            if kwargname not in self._accepted_kwargs:
                raise Exceptions.ManagedParameterClass.InstanceVariable.UnrecognizedArgumentException(
                    f"Unrecognized parameter {kwargname} provided to {self.__class__.__name__}. "+
                    f"Accepted parameters are: {list(self._accepted_kwargs.keys())}"
                )
            setattr(self, kwargname, kwargval)
            consumed.add(kwargname)
        for kwargname, kwargdefaultval in self._accepted_kwargs.items():
            if kwargname in consumed:
                continue
            setattr(self, kwargname, kwargdefaultval)

    def declare_verbosity_object(self, verbosity_object):
        self._verbosity = verbosity_object
        if self.print_accesses:
            self._verbosity.declare_class_definition_declared_custom_verbosity(
                Config.ManagedParameterClass.InstanceVariables.PRINT_ACCESSES_VERBOSITY
            )

    def _get_verbosity(self):
        if self.print_accesses:
            return self.PRINT_ACCESS_VERBOSITY



    def _get_defined_in_class(self):
        return self._defined_in_class
    def _set_defined_in_class(self, defined_in_class):
        self.verbosity = defined_in_class.verbosity
        self._defined_in_class = defined_in_class
    def _del_defined_in_class(self):
        del self._defined_in_class
    defined_in_class = property(_get_defined_in_class,_set_defined_in_class,_del_defined_in_class)

    def has_default_value(self):
        return self.default is not _None

    def validate(self, obj):
        if self.typing or self.not_typing:
            if not self.typecheck(obj):
                if self.verbosity < 0:
                    raise Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure.TypingConflictException()

                if self.verbosity > 0:
                    typenames = [typ.__name__ if not isinstance(typ, TypePromise) else repr(typ)
                                 for typ in self.typing]
                    typenames_str = f" typing=[{', '.join(typenames)}]" if typenames else ""

                    nottypenames = [typ.__name__ if not isinstance(typ, TypePromise) else repr(typ)
                                    for typ in self.not_typing]
                    nottypenames_str = f" not_typing=[{', '.join(nottypenames)}]" if nottypenames else ""

                    typingstr = ",".join(list(filter(None,[typenames_str,nottypenames_str])))

                    typepromise_str = ""
                    if self.verbosity > 1:
                        if TypePromise in [type(typ) for typ in self.typing+self.not_typing]:
                            typepromise_str = "Some of the types in the typing schema were TypePromises which were " + \
                                              "unable to be resolved at the time of this exception. If you are " + \
                                              "certain that the failing object is one of these types, please ensure " + \
                                              "that the classes referenced by the relevant TypePromise objects were " + \
                                              "registered as global types by passing the globaltype=True keyword " + \
                                              "argument to their class constructors."

                    defined_in_class_str = ""
                    if self.verbosity > 1:
                        if self.defined_in_class is not None:
                            defined_in_class_str = f"This parameter was defined in the class " + \
                                                   f"{self.defined_in_class.__name__}."

                    verbose_errstr = f"{typingstr}. {defined_in_class_str} {typepromise_str}"
                else:
                    verbose_errstr = f". Please increase the verbosity for more details."

                raise Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure.TypingConflictException(
                    f"The value provided for the \"{self.attribute_name}\" parameter had type " +
                    f"{obj.__class__.__name__}, which conflicts with the variable's typing schema" +
                    f"{verbose_errstr}"
                )
        if self.validation_callback:
            if hasattr(self.validation_callback, "__self__"): # if it has this, it is a bound method.
                validation_result = self.validation_callback(self, obj)
            else:
                validation_result = self.validation_callback(obj)
            if not validation_result:
                raise Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure(
                    f"The value {obj} failed the provided validation callback procedure." if self.verbosity >= 0 else ""
                )

        return True

    # todo: look into replacing this with the typing library for efficiency
    def typecheck(self, obj):
        # User has given no constraints on the typing of this object
        if not self.typing and not self.not_typing:
            return True

        # Resolve type promises, e.g. Types.get_global_type("MyWhateverType")
        if not self._promises_resolved:
            failed_resolve = False
            for i in range(len(self.typing)):
                typ = self.typing[i]
                if isinstance(typ, TypePromise):
                    self.typing[i] = typ.resolve()
                    if isinstance(self.typing[i], TypePromise):
                        failed_resolve = True
            for i in range(len(self.not_typing)):
                typ = self.not_typing[i]
                if isinstance(typ, TypePromise):
                    self.not_typing[i] = typ.resolve()
                    if isinstance(self.not_typing[i], TypePromise):
                        failed_resolve = True
            self._promises_resolved = not failed_resolve

        # Check that the provided value is a subclass of at least one of the specified types, if any
        if self.typing:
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

        # Check that the provided value is not a subclass of any of the specified not-types, if any
        if self.not_typing:
            for typ in self.not_typing:
                if isinstance(typ, TypePromise):
                    # pass the not-type check if the type is not yet resolved
                    continue
                if hasattr(obj, "__mpc_isinstance__"):
                    if obj.__mpc_isinstance__(typ):
                        return False
                else:
                    if isinstance(obj, typ):
                        return False

        # If the TypePromise is unresolved, then there is no chance that the object is of the type represented by
        # the TypePromise, unless the referenced type is not registered as a globaltype.

        return False

    # this function is just defined to fix those damn static analysis highlights.
    def __getattribute__(self, key):
        return object.__getattribute__(self, key)


# todo: get this class working!
class PrivateClassVariable(VariableAttribute, globaltype=True):
    pass


# These cannot be passed to a ManagedParameterClass object through the constructor, they are simply
# managed instance variables that will be enumerated in the varspec (and so can be lazy), but not in
# the argspec (and so won't be accepted as arguments to the class constructor).
# todo: implement private attribute
# todo: a fun challenge would be to implement a protected attribute. Maybe using something like a CSRF token?
class InstanceVariable(VariableAttribute, globaltype=True):
    pass


class CachedProperty(InstanceVariable, globaltype=True):
    __slots__ = ["getter", *InstanceVariable.__slots__]
    def __init__(self,
                 getter=None,
                 setter=None,
                 deller=None,
                 default=_None,
                 typing=None,
                 validation_callback=None,
                 **kwargs):
        super().__init__(default, typing, validation_callback, **kwargs)
        self.getter = getter
        self.setter = setter
        self.deller = deller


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

class Adapter(FlipsideObject):
    def __init__(self, to_or_from, targetclass, adapterfunc):
        self.to_or_from = to_or_from
        self.adapterfunc = adapterfunc
        if isinstance(targetclass, type):
            self._targetclass = targetclass
            self.register_inverse_adapter_binding(targetclass)
            self.targetclassname = targetclass.__name__
        elif isinstance(targetclass, str):
            self._targetclass = get_global_type(targetclass)
            if isinstance(self._targetclass, TypePromise):
                register_type_definition_callback(self._targetclass, self.register_inverse_adapter_binding)
            else:
                self.register_inverse_adapter_binding(self._targetclass)
            self.targetclassname = targetclass
        else:
            raise Exceptions.ManagedParameterClass.Adapters.InvalidAdapterDecoratorTargetSpecificationException(
                f"The argument passed to the MPC_Adapter{to_or_from} decorator must be either the class definition " +
                "of the adapter target, or the string-name of the adapter target (this second case is only allowed " +
                "if the adapter target class was specified with the globaltype=True keyword argument to the class " +
                "constructor)."
            )
        self.adapterfunc_owning_class = None

    def register_inverse_adapter_binding(self, adapter_targetcls):
        adapter_targetcls.inverse_adapter_bindings[self.to_or_from].append(self)

    @property
    def targetclass(self):
        if isinstance(self._targetclass, type):
            return self._targetclass
        if isinstance(self._targetclass, TypePromise):
            self._targetclass = self._targetclass.resolve()
        if isinstance(self._targetclass, TypePromise):
            return None
        return self._targetclass

def MPC_AdapterTo(target):
    def func_giver(func):
        func.__mpc_adapter__ = Adapter("To", target, func)
        return func
    return func_giver

def MPC_AdapterFrom(target):
    def func_giver(func):
        func.__mpc_adapter__ = Adapter("From", target, func)
        return func
    return func_giver

def MPC_GetterCallback(func):
    func.__mpc_callback__ = "getter"
    func.__inheritable__ = True
    return func

def MPC_SetterCallback(func):
    func.__mpc_callback__ = "setter"
    func.__inheritable__ = True
    return func

def MPC_DellerCallback(func):
    func.__mpc_callback__ = "deller"
    func.__inheritable__ = True
    return func

def MPC_NonInheriting_GetterCallback(func):
    func.__mpc_callback__ = "getter"
    func.__inheritable__ = False
    return func

def MPC_NonInheriting_SetterCallback(func):
    func.__mpc_callback__ = "setter"
    func.__inheritable__ = False
    return func

def MPC_NonInheriting_DellerCallback(func):
    func.__mpc_callback__ = "deller"
    func.__inheritable__ = False
    return func

class ManagedParameterClassMeta(FlipsideType):

    def __prepare__(name, bases, **kwargs):
        chainmap = ChainMap()
        for base in bases:
            if hasattr(base, "__mpc_chainmap__"):
                chainmap.maps.append(base.__mpc_chainmap__)
            else:
                chainmap.maps.append(ChainMap(base.__dict__))
        ret = {}
        ret["__mpc_chainmap__"] = chainmap.new_child(ret)
        return ret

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
                        inherited_callbacks = [callback for callback in base.mpc_callbacks[typ] if callback[1].__inheritable__]
                        attrs["inherited_callbacks"][typ] = [*attrs["inherited_callbacks"][typ], *inherited_callbacks]

        attrs["mpc_callbacks"] = attrs["inherited_callbacks"].copy()
        for typ in ["getter", "setter", "deller"]:
            attrs["mpc_callbacks"][typ] = attrs["mpc_callbacks"][typ].copy()


        attrs["inverse_adapter_bindings"] = {"To":[] , "From":[]}
        attrs["inherited_to_adapters"] = {}
        attrs["inherited_from_adapters"] = {}
        if "inherit_adapters" in kwargs and not kwargs["inherit_adapters"]:
            attrs["inherit_adapters"] = False
        else:
            attrs["inherit_adapters"] = True
            for base in bases:
                if hasattr(base, "mpc_to_adapters"):
                    attrs["inherited_to_adapters"] = {**attrs["inherited_to_adapters"], **base.mpc_to_adapters}
                if hasattr(base, "mpc_from_adapters"):
                    attrs["inherited_from_adapters"] = {**attrs["inherited_from_adapters"], **base.mpc_from_adapters}
        attrs["mpc_to_adapters"] = attrs["inherited_to_adapters"].copy()
        attrs["mpc_from_adapters"] = attrs["inherited_from_adapters"].copy()

        # In this case, the user has instructed this class definition to not inherit any of the
        # base classes' argspec parameters. This means that we do not want to inherit any Parameter
        # objects (except for ConfigParameters), but we want to keep inheriting all other InstanceVariable
        # objects.
        if "inherit_parameters" in kwargs and not kwargs["inherit_parameters"]:
            # First, we initialize the argspec and varspec to get rid of all Parameter inheritances.
            # ConfigParameter and InstanceVariable objects, as well as PrivateClassVariable objects,
            # still get inherited.
            attrs["argspec"] = Varspec()
            attrs["varspec"] = Varspec()
            for base in bases:
                if hasattr(base, "__mpc__"):
                    # We want all InstanceVariable objects that are not Parameters. However, we want to
                    # continue inheriting ConfigParameter and PrivateClassVariable objects.
                    for name, varobj in copy.deepcopy(base.varspec).items():
                        # PrivateClassVariable objects are never inherited, because by definition, they are private
                        # so their subclasses cannot use them.
                        if isinstance(varobj, PrivateClassVariable):
                            continue

                        # Parameter objects are not inherited, as the user specified inherit_parameters=False.
                        if isinstance(varobj, Parameter):
                            # However, ConfigParameter objects are still inherited, because the subclass is still an
                            # instance of the current class, and the same configuration options should apply.
                            if isinstance(varobj, ConfigParameter):
                                attrs["argspec"].add_variable(name, varobj, allow_overrides=False)
                            else:
                                continue

                        attrs["varspec"].add_variable(name, varobj, allow_overrides=False)

            do_redefine = "parameters"

        # In this case, we inherit none of the InstanceVariable objects from the parent classes.
        elif "inherit_variables" in kwargs and not kwargs["inherit_variables"]:
            attrs["argspec"] = Varspec()
            attrs["varspec"] = Varspec()
            do_redefine = "variables"

        # Otherwise, we inherit all InstanceVariable objects defined in the base classes.
        else:
            do_redefine = None

            attrs["argspec"] = Varspec()
            attrs["varspec"] = Varspec()
            for base in bases:
                if hasattr(base, "__mpc__"):
                    for varname, var in copy.deepcopy(base.varspec).items():
                        if isinstance(var, PrivateClassVariable):
                            do_redefine = "privateclassvariables"
                            continue
                        if isinstance(var, Parameter):
                            attrs["argspec"].add_variable(varname, var, allow_overrides=False)
                        attrs["varspec"].add_variable(varname, var, allow_overrides=False)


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

            # If we're just trying to redefine all PrivateClassVariable objects, then simply enumerate
            # all PrivateClassVariable objects into the redefine mapping.
            if do_redefine == "privateclassvariables":
                for base in bases:
                    if hasattr(base, "__mpc__"):
                        for varname, var in base.varspec.items():
                            if isinstance(var, PrivateClassVariable):
                                redefine[varname].append(var)

            # Otherwise, if we're trying to redefine all InstanceVariable objects or all Parameter objects,
            # enumerate all potentially relevant objects into the redefine mapping, then delete the ones that
            # are still present, since they must be worth keeping.
            else:
                redefine_varspec_name = "varspec" if do_redefine == "variables" else "argspec"
                for base in bases:
                    if hasattr(base, "__mpc__"):
                        for varname, var in getattr(base,redefine_varspec_name).items():
                            redefine[varname].append(var)
                for varname, var in attrs[redefine_varspec_name].items():
                    del redefine[varname]

            # Next, we check if any of the non-inherited variables were static. If they were, then it
            # is disallowed to prevent them from being inherited.
            for varname, varlist in redefine.items():
                for var in varlist:
                    if var.static:
                        raise Exceptions.ManagedParameterClass.InstanceVariable.StaticVariableOverrideException(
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
                    raise Exceptions.ManagedParameterClass.InstanceVariable.StaticVariableOverrideException(
                        f"The variable {varname}, inherited from {paramobj.defined_in_class}, cannot be overridden " +
                        f"in the class {name} because it was declared as static."
                    )

        return attrs

    @staticmethod
    def _initfunc(self, *args, **kwargs):
        super(VerbosityInterface, self).__init__()

        if len(args)+len(kwargs) > len(self.argspec):
            if len(self.argspec):
                valid_arguments_str = f"valid arguments are {list(self.argspec.keys())}."
            else:
                valid_arguments_str = "the class does not take any arguments."

            raise Exceptions.ManagedParameterClass.InitArgumentHandlingException(
                f"Too many arguments passed to class {self.__class__.__name__} - {valid_arguments_str}"
                if self.verbosity >= 0 else ""
            )

        for varname, var in self.varspec.items():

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

                setattr(self,"_"+varname,new_value)
            else:
                setattr(self,"_"+varname,_None)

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
                raise Exceptions.ManagedParameterClass.InitArgumentHandlingException(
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
                    raise Exceptions.ManagedParameterClass.InitArgumentHandlingException(
                        f"Argument {argname} does not have a default value, and was not assigned a value."
                    )

        if hasattr(self, "__mpc_init__"):
            self.__mpc_init__()
            for base in self.__mpc_bases__:
                if hasattr(base, "__mpc_init__"):
                    if base.__mpc_init__ is not self.__mpc_init__:
                        base.__mpc_init__(self)


    def __new__(mcs, name, bases, attrs, **kwargs):

        # First, we ensure that the implementer did not accidentally implement an __init__ function instead of placing
        # their post-instantiation code in the __mpc_init__ function as required by MPC. We exclude
        # _ManagedParameterClass from this constraint because we put the useless __init__ function in there to satisfy
        # static analyzers.
        if "__init__" in attrs and name != "ManagedParameterClass":
            if "__mpc_python_init_ok__" not in attrs or not attrs["__mpc_python_init_ok__"]:
                raise Exceptions.ManagedParameterClass.InitDisallowedInMPCImplementationsException(
                    "__init__ cannot be used in MPC implementations! Instead, declare the instance variables in the " +
                    "class definition and implement __mpc_init__(self). If you are *absolutely sure* you want to use " +
                    "an __init__ function, for instance if you are doing multiple-inheritance with an object that " +
                    "needs the presence of an __init__ function to work properly, then specify the " +
                    "\"__mpc_python_init_ok__ = True\" flag in the class definition. And please remember to call " +
                    "super().__init__(*args, **kwargs) at the beginning, if you want 1) the default values to be " +
                    "applied to your InstanceVariable objects, 2) your calling-arguments to be saved for " +
                    "pretty-printing of the class instance, and 3) the __mpc_init__ function and the __mpc_init__ " +
                    "functions of all parent classes to be called."
                )
        else:
            for base in bases:
                if getattr(base, "__mpc_python_init_ok__", False):
                    break
            else:
                attrs["__init__"] = mcs._initfunc

        # cull the appended classname prefixes from any "private" attributes (i.e., attributes starting with two
        # underscores, and not ending with two underscores). We don't want that in our framework.
        modify = {}
        cull_prefix = f"_{name}"
        for attrname, attr in attrs.items():
            if attrname.startswith(cull_prefix):
                modify[attrname] = attrname[len(cull_prefix):]
        for oldattrname, newattrname in modify.items():
            attrs[newattrname] = attrs[oldattrname]
            del attrs[oldattrname]

        if not len(bases):
            bases = (object, )
        attrs["__mpc_bases__"] = tuple(mcs._recursive_enumerate_mpc_bases(bases))
        mcs.resolve_inheritances(name, bases, attrs, **kwargs)

        variableattributes_defined_in_this_class_definition = mcs._do___new___stuff(attrs)

        if "__meta_new_callback__" in attrs:
            attrs["__meta_new_callback__"].__func__(mcs, name, bases, attrs, **kwargs)
        for base in attrs["__mpc_bases__"]:
            # by using __dict__ instead of __dir__, we only get the functions that are specified
            # in this specific class definition, instead of those that may be inherited from base
            # classes.
            if "__meta_new_callback__" in base.__dict__:
                base.__meta_new_callback__(mcs, name, bases, attrs, **kwargs)

        # this does two things: firstly it significantly speeds up the MPC objects' attribute accesses, including
        # the implicit accesses performed by the property access hooks. Secondly, it blocks the user from using any
        # instance variables not specified through the MPC VariableAttribute interface, forcing implementations to
        # only use managed attributes, improving readability and more thoroughly enforcing the management contract.
        # With this defined, the only way for an MPC subclass to interact with instance variables is through
        # declaring them as VariableAttributes!
        if Config.ManagedParameterClass.ENABLE_SLOTS_OPTIMIZATION:
            # We only need these two variables in the __slots__ - the rest of them are either defined earlier in
            # __new__ and so are class variables as far as the Python class constructor is concerned. These two need
            # to be placed in __slots__ because they are populated upon instantiation of the class object.
            __slots__ = ["mpc_display_args", "mpc_display_kwargs"]

        ret = FlipsideType.__new__(mcs, name, bases, attrs, **kwargs)

        if "__mpc_print_accesses__" in attrs:
            if type(ret.__mpc_print_accesses__) not in [list,tuple]:
                ret.__mpc_print_accesses__ = [ret.__mpc_print_accesses__]
            for access_print_attrname in ret.__mpc_print_accesses__:
                if not isinstance(access_print_attrname, str):
                    raise Exceptions.ManagedParameterClass.PrintAccessesAttributeNameException(
                        "The attribute names defined in __mpc_print_accesses__ must be strings, found " +
                        f"{type(access_print_attrname)} instead."
                    )
                ret.varspec[access_print_attrname].print_accesses = True

        for adaptername, adapter in list(attrs["mpc_to_adapters"].items())+list(attrs["mpc_from_adapters"].items()):
            if adapter.adapterfunc_owning_class is None:
                adapter.adapterfunc_owning_class = ret

        for typ in ["getter", "setter", "deller"]:
            for i in range(len(attrs["mpc_callbacks"][typ])):
                cls, func = attrs["mpc_callbacks"][typ][i]
                if cls is None:
                    attrs["mpc_callbacks"][typ][i] = (ret, func)

        for variableattribute in variableattributes_defined_in_this_class_definition:
            variableattribute.defined_in_class = ret
        return ret

    @classmethod
    def _do___new___stuff(mcs, attrs):

        variableattributes_defined_in_this_class_definition = mcs.consume_parameters(attrs)

        varspec = attrs["varspec"]

        for varname, var in varspec.items():
            if isinstance(var, get_global_type("CachedProperty")):
                attrs[varname] = property(
                    mcs.give_cached_getter(varname, var.getter, attrs),
                    mcs.give_cached_setter(varname, var.setter, attrs),
                    mcs.give_cached_deller(varname, var.deller, attrs)
                )
            else:
                attrs[varname] = property(
                    mcs.give_getter(varname, attrs),
                    mcs.give_setter(varname, attrs),
                    mcs.give_deller(varname, attrs)
                )
        return variableattributes_defined_in_this_class_definition

    @classmethod
    def consume_parameters(mcs, attrs):
        variableattributes_defined_in_this_class_definition = []

        argspec = attrs["argspec"]
        varspec = attrs["varspec"]

        remove = []
        for attrname, attr in attrs.items():
            if callable(attr) and hasattr(attr, "__mpc_callback__"):
                typ = attr.__mpc_callback__
                # This None will be replaced with the instantiated class definition
                attrs["mpc_callbacks"][typ].insert(0, (None, attr))

        for attrname, attr in attrs.items():
            if callable(attr):
                adapter = getattr(attr, "__mpc_adapter__", None)
                if adapter:
                    adapterdict = attrs["mpc_to_adapters"] if adapter.to_or_from == "To" else attrs["mpc_from_adapters"]
                    adapterdict[adapter.targetclassname] = adapter

            if not isinstance(attr, InstanceVariable):
                if attrname in argspec:
                    del argspec[attrname]
                if attrname in varspec:
                    del varspec[attrname]
                continue

            # At this point, because of resolve_inheritances, attrs["mpc_callbacks"] contains a dict with all of the
            # getter, setter, and deller callbacks currently valid for this class definition. We want them all to
            # apply to this InstanceVariable object.
            for typ in ["getter", "setter", "deller"]:
                attr.callbacks[typ].extend(attrs["mpc_callbacks"][typ])
            variableattributes_defined_in_this_class_definition.append(attr)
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
        return variableattributes_defined_in_this_class_definition

    @staticmethod
    def validate(operation_name, self, paramobj, attrname, ret, changes):
        if not len(changes):
            finalvalue = ret
        else:
            _, finalvalue = changes[-1]
        try:
            paramobj.validate(finalvalue)
        except Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure as e:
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

    # We need to define this because the target of a setvalue operation can be anything, including None or
    # the custom _None we use everywhere else
    class _print_access_Nonetype:
        pass
    @staticmethod
    def print_access(self, action_name, attrname, setvalue=_print_access_Nonetype):
        # We need to disable the variable's print_accesses while printing it, to avoid infinite recursion
        # if the variable's __repr__ relies on the value of the variable
        self.varspec[attrname].__mpc_block_print_access_recursion__ = True

        if setvalue is ManagedParameterClass._print_access_Nonetype:
            setvalue_str = ""
        else:
            setvalue_str = f" = {repr(setvalue)}"

        mro_index = -1
        original_reprfunc = self.__repr__
        self_reprfunc = original_reprfunc
        if self.verbosity > 0:
            selfrepr = None # This is greyed out in my IDE even though it's used in the print statement below?
            errstr = ""
            while True:
                try:
                    selfrepr = self_reprfunc()
                    break
                except Exceptions.ManagedParameterClass.InstanceVariable.UnassignedValueException:
                    mro_index += 1
                    new_repr_base = self.__class__.__mro__[mro_index]
                    if new_repr_base is object:
                        raise # If we can't even do object.__repr__ of this instance, there's something very wrong.
                    self_reprfunc = super(new_repr_base,self).__repr__
                    if self.verbosity > 1:
                        errstr = f" [Error in {original_reprfunc.__func__.__qualname__}, " + \
                                 f"falling back to {self_reprfunc.__func__.__qualname__}]"
            selfstr = f"( self: {selfrepr}{errstr} )"
        else:
            selfstr = ""

        printstr = f"{action_name} self.{attrname}{setvalue_str}   {selfstr}"
        print(printstr)

        self.varspec[attrname].__mpc_block_print_access_recursion__ = False

    @classmethod
    def do_preliminary_stuff(mcs, self, action_name, attrname, attrs, setvalue=_print_access_Nonetype):
        varobj = self.varspec[attrname]
        if (varobj.print_accesses or varobj.verbosity > 0) and not varobj.__mpc_block_print_access_recursion__:
            mcs.print_access(self, action_name, attrname, setvalue)
        if self.synchronize_child_verbosities and setvalue is not ManagedParameterClassMeta._print_access_Nonetype:
            if isinstance(setvalue, ManagedParameterClass) and setvalue.verbosity < self.verbosity:
                setvalue.verbosity = self.verbosity

    @classmethod
    def give_getter(mcs, attrname, attrs):
        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        callbacks = paramobj.callbacks["getter"]

        def getter(self):
            mcs.do_preliminary_stuff(self, "get", attrname, attrs)
            ret = getattr(self, _attrname)
            if ret is _None:
                err = Exceptions.ManagedParameterClass.InstanceVariable.UnassignedValueException(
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
            mcs.do_preliminary_stuff(self, "set", attrname, attrs, newval)
            if self.varspec[attrname].immutable and not getattr(self, _attrname) is _None:
                raise Exceptions.ManagedParameterClass.InstanceVariable.ImmutableVariableModificationException(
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
            mcs.do_preliminary_stuff(self, "del", attrname, attrs)
            if self.varspec[attrname].immutable and not getattr(self, _attrname) is _None:
                raise Exceptions.ManagedParameterClass.InstanceVariable.ImmutableVariableModificationException(
                    f"Cannot delete the value of the immutable variable {attrname}"
                )
            for cls, callback in callbacks:
                callback(self, attrname)

            setattr(self, _attrname, _None)

        return deller

    @classmethod
    def give_cached_getter(mcs, attrname, getterfunc, attrs):
        if getterfunc is None:
            return mcs.give_getter(attrname,attrs)

        _attrname = "_{}".format(attrname)
        mcs_getterfunc = mcs.give_getter(attrname, attrs)
        mcs_setterfunc = mcs.give_setter(attrname, attrs)

        def getter(self):
            mcs.do_preliminary_stuff(self, "get CachedProperty", attrname, attrs)
            ret = getattr(self, _attrname)
            if ret is _None:
                if self.varspec[attrname].print_accesses or self.verbosity > 1:
                    print(f"running getter function for cached parameter {attrname}...")
                try:
                    if hasattr(getterfunc, "__self__"): # If it has this, it is a bound method.
                        ret = getterfunc()
                    else:
                        ret = getterfunc(self)
                except Exception as e:
                    raise Exceptions.ManagedParameterClass.InstanceVariable.UnassignedValueException(
                        f"Failed to generate a new value for the CachedProperty {attrname}"
                    ) from e
                mcs_setterfunc(self, ret)
            return mcs_getterfunc(self)
        return getter

    @classmethod
    def give_cached_setter(mcs, attrname, setterfunc, attrs):
        if setterfunc is None:
            return mcs.give_setter(attrname, attrs)

        _attrname = "_{}".format(attrname)
        mcs_setterfunc = mcs.give_setter(attrname, attrs)

        def setter(self,newval):
            mcs.do_preliminary_stuff(self, "set CachedProperty", attrname, attrs, newval)
            if hasattr(setterfunc, "__self__"): # If it has this, it is a bound method.
                newval = setterfunc(newval)
            else:
                newval = setterfunc(self, newval)
            return mcs_setterfunc(self, newval)
        return setter


    @classmethod
    def give_cached_deller(mcs, attrname, dellerfunc, attrs):
        if dellerfunc is None:
            return mcs.give_deller(attrname, attrs)

        _attrname = "_{}".format(attrname)
        mcs_dellerfunc = mcs.give_deller(attrname, attrs)

        def deller(self):
            mcs.do_preliminary_stuff(self, "del CachedProperty", attrname, attrs)
            if hasattr(dellerfunc, "__self__"): # If it has this, it is a bound method.
                dellerfunc()
            else:
                dellerfunc(self)
            return mcs_dellerfunc(self)
        return deller


_private_attribute_pattern = re.compile(r"^_[^_].*(__.+_?)$")


class ManagedParameterClass(VerbosityInterface, metaclass=ManagedParameterClassMeta, globaltype=True):
    __mpc__ = True

    synchronize_child_verbosities = Config.ManagedParameterClass.DEFAULT_SYNCHRONIZE_CHILD_VERBOSITIES

    # todo: finish this so that adapters can figure out an adaption route that will let them hop multiple adapters,
    #       e.g. if A has an adapter to cast to B, and C has an adapter to cast from B, one should be able to cast A to C
    # def _breadth_first_adapter_tree_search(self,
    #                                        instance,
    #                                        cls,
    #                                        search_from_instance_towards_class=True):
    #     already_searched = set()
    #
    #     ret = []
    #     if search_from_instance_towards_class:
    #         # can I cast directly to cls
    #         # is cls in the set of adapters that can cast directly from me
    #         # add all those to the queue and repeat
    #         pass


    def cast_to(self, otherclass, *args, **kwargs):
        classname = otherclass.__name__
        try:
            adapter = self.mpc_to_adapters[classname]
        except KeyError:
            raise Exceptions.ManagedParameterClass.Adapters.MissingAdapterException(
                f"Could not find any adapter or combination of adapters to cast {self.__class__.__qualname__} to " +
                f"{classname}." if self.verbosity >= 0 else ""
            )
        ret = adapter.adapterfunc(self, *args, **kwargs)
        if type(ret) != otherclass:
            raise Exceptions.ManagedParameterClass.Adapters.InvalidAdapterReturnValueException(
                f"The adapter {adapter.adapterfunc.__qualname__} was expected to return an instance of type " +
                f"{classname}, but instead returned an instance of type {ret.__class__.__qualname__}."
                if self.verbosity >= 0 else ""
            )
        return ret

    @classmethod
    def cast_from(cls, otherinstance, *args, **kwargs):
        classname = otherinstance.__class__.__name__
        try:
            adapter = cls.mpc_from_adapters[classname]
        except KeyError:
            raise Exceptions.ManagedParameterClass.Adapters.MissingAdapterException(
                f"Could not find any adapter or combination of adapters to cast to {cls.__qualname__} from {classname}."
                if cls.verbosity >= 0 else ""
            )
        ret = adapter.adapterfunc(otherinstance, *args, **kwargs)
        if type(ret) != cls:
            raise Exceptions.ManagedParameterClass.Adapters.InvalidAdapterReturnValueException(
                f"The adapter {adapter.adapterfunc.__qualname__} was expected to return an instance of type {cls}, " +
                f"but instead returned an instance of type {ret.__class__.__qualname__}." if cls.verbosity >= 0 else ""
            )
        return ret

    def attribute_resolved(self, variablename):
        return getattr(self, f"_{variablename}") is not _None

    def __repr__(self, suppress_errors=True):
        args = self.mpc_display_args
        kwargs = self.mpc_display_kwargs
        argstrs = []
        for i in range(len(args)):
            try:
                valuestr = f"{args[i]}"
            except Exception as e:
                if suppress_errors:
                    valuestr = f"[Error displaying value of {list(self.argspec.keys())[i]}]"
                    # print(e)
                else:
                    raise
            argstrs.append(valuestr)
        kwargstrs = []
        for i in range(len(kwargs)):
            key,value = kwargs[list(kwargs.keys())[i]]
            try:
                valuestr = f"{key}={value}"
            except Exception as e:
                if suppress_errors:
                    valuestr = f"[Error displaying value of {key}]"
                    # print(e)
                else:
                    raise
            kwargstrs.append(valuestr)
        argstring = ", ".join(argstrs)
        kwargstring = ", ".join(kwargstrs)
        ret = "{}({})".format(self.__class__.__name__.rstrip("_"),
                              ", ".join(list(filter(None, [argstring, kwargstring]))))
        return ret

    def __getattribute__(self, key):
        global _private_attribute_pattern

        # We neuter Python's "private attribute" functionality, because it is unintuitive and unwanted
        # in this context. See also the __new__ method of the metaclass.
        match = _private_attribute_pattern.match(key)
        if match:
            key = match.groups()[0]

        return object.__getattribute__(self, key)

    # this function is just defined to fix those damn static analysis highlights.
    def __init__(self, *args, **kwargs):
        pass





















