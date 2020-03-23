import Flipside.Types as Types
from Flipside.Exceptions import *
from collections import OrderedDict

class Varspec(OrderedDict, Types.Deepcopiable, globaltype=True):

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
        return Varspec(self.items())


class _NoDefault:
    pass

# These cannot be passed to a ManagedParameterClass object through the constructor, they are simply
# managed instance variables that will be enumerated in the varspec (and so can be lazy), but not in
# the argspec.
class InstanceVariable(Types.FlipsideObject, globaltype=True):
    def __init__(self,
                 default=_NoDefault,
                 value_affects=["length","value"], # only relevant for LazyClass within the Flipside framework.
                 typing=None,
                 validation_callback=None):
        self.default = default
        self.value_affects = value_affects
        self.typing = typing
        self.validation_callback = validation_callback

        if typing and self.has_default_value():
            self.validate(default)

    def has_default_value(self):
        return self.default is not _NoDefault

    def validate(self,obj):
        if self.typing:
            if not self.typecheck(obj):
                raise TypingConflictException("The value with type {} conflicts with typing schema of {}".format(
                    type(obj), self.typing
                ))
        if self.validation_callback:
            if not self.validation_callback(obj):
                raise ValidationCallbackFailureException("The value {} does not pass the provided validation callback procedure".format(obj))
        return True

    def typecheck(self,obj):
        # If we have a LazyClass instance, its type is still indeterminate, so we pass the typecheck.
        # If its resolved type is incompatible with the typing schema, this will be caught when its
        # value is accessed, through the lazy getter or setter for the attribute.
        if isinstance(obj, Types.get_global_type("LazyClass")):
            return True
        if not self.typing:
            return True
        for i in range(len(self.typing)):
            typ = self.typing[i]
            if isinstance(typ,Types.TypePromise):
                self.typing[i] = typ.resolve()
        return type(obj) in self.typing

# These can be passed to a ManagedParameterClass object through the constructor.
class Parameter(InstanceVariable, globaltype=True):
    def __init__(self,
                 default=_NoDefault,
                 value_affects=["length","value"],
                 typing=None,
                 validation_callback=None):
        super().__init__(default,value_affects,typing,validation_callback)
        self.is_kwarg = self.has_default_value()

class ConfigParameter(InstanceVariable, globaltype=True):
    # we require a default value for all ConfigParameters, so that every DataClass
    # object works out-of-the-box by just specifying the desired value, and also
    # so that all ConfigParameters are kwargs instead of regular args.
    def __init__(self, default, value_affects=["length","value"], typing=None, validation_callback=None):
        self.is_kwarg = True
        super().__init__(default,value_affects,typing,validation_callback)

class StrictnessConfigParameter(ConfigParameter, globaltype=True):
    def __init__(self, default=1.0):
        validation_callback = lambda strictness: -1.0 <= strictness and strictness <= 1.0
        super().__init__(default,typing=[int,float],validation_callback=validation_callback)

class MangleControllerConfigParameter(ConfigParameter, globaltype=True):
    def __init__(self,default):
        # all keys must be strings or None, and all values must be either integers or floats.
        validation_callback=lambda d: False not in [type(k) in (str,type(None)) and type(v) in (int, float) for k, v in d.items()]
        super().__init__(default,typing=[dict],validation_callback=validation_callback)
