import Flipside.Types as Types
from collections import OrderedDict

class Argspec(OrderedDict, Types.Deepcopiable, globaltype=True):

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


class _NoDefault:
    pass

class Parameter(Types.FlipsideObject, globaltype=True):
    def __init__(self,
                 default=_NoDefault,
                 value_affects=[],
                 typing=None):
        self.is_kwarg = default is not _NoDefault
        self.default = default
        self.value_affects = value_affects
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
        if isinstance(obj, Types.get_global_type("LazyClass")):
            return True
        if not self.typing:
            return True
        return type(obj) in self.typing
