import Flipside.Types as Types
from Flipside.Exceptions import *
from Flipside.Config import _ConfigParamLazyProxy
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

class InstanceVariable(Types.FlipsideObject, globaltype=True):
    def __init__(self,
                 default=_NoDefault,
                 value_affects=["length","value"],
                 typing=None,
                 validation_callback=None,
                 print_accesses=False):
        self.default = default
        self.value_affects = value_affects
        self.typing = typing
        self.validation_callback = validation_callback
        self.print_accesses = print_accesses
        self._print_accesses_lock = False

        if typing and self.has_default_value():
            self.validate(default)

    def has_default_value(self):
        return self.default is not _NoDefault

    def validate(self,obj):
        # # If we have a _ConfigParamLazyProxy object, we resolve its value before the typecheck and validation callback
        # if isinstance(obj, _ConfigParamLazyProxy):
        #     obj = obj.get()

        # If we have a _ConfigParamLazyProxy object, we pass the typecheck and validation callback, since its value is
        # not yet resolved.
        if isinstance(obj, _ConfigParamLazyProxy):
            return True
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
        return type(obj) in self.typing

class Parameter(InstanceVariable, globaltype=True):
    def __init__(self,
                 default=_NoDefault,
                 value_affects=["length","value"],
                 typing=None,
                 validation_callback=None,
                 print_accesses=False):
        super().__init__(default,value_affects,typing,validation_callback,print_accesses)
        self.is_kwarg = self.has_default_value()

class ConfigParameter(InstanceVariable, globaltype=True):
    # we require a default value for all ConfigParameters, so that every DataClass
    # object works out-of-the-box by just specifying the desired value, and also
    # so that all ConfigParameters are kwargs instead of regular args.
    def __init__(self,
                 default,
                 value_affects=["length","value"],
                 typing=None,
                 validation_callback=None,
                 print_accesses=False):
        self.is_kwarg = True
        super().__init__(default,value_affects,typing,validation_callback,print_accesses)

class StrictnessConfigParameter(ConfigParameter, globaltype=True):
    def __init__(self, default=1.0, print_accesses=False):
        validation_callback = lambda strictness: -1.0 <= strictness and strictness <= 1.0
        super().__init__(default,typing=[int,float],validation_callback=validation_callback,print_accesses=print_accesses)

class MangleControllerConfigParameter(ConfigParameter, globaltype=True):
    def __init__(self, default, print_accesses=False):
        # all keys must be strings or None, and all values must be either integers or floats.
        validation_callback=lambda d: False not in [type(k) in (str,type(None)) and type(v) in (int, float) for k, v in d.items()]
        super().__init__(default,typing=[dict],validation_callback=validation_callback,print_accesses=print_accesses)
