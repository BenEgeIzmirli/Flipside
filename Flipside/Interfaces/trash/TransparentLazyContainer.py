from Flipside.util.MagicMethods import *
from Flipside.Interfaces.LazyContainer import LazyContainer
from Flipside.Interfaces.metainterfaces.Transparency import TransparentObjectInterface
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import ManagedParameterClassMeta
import Flipside.util.Exceptions as Exceptions
import Flipside.util.Types as Types


class TransparentLazyContainerMeta(ManagedParameterClassMeta, globaltype=True):

    __opclass__ = Types.get_global_type("TransparentOperation")

    @classmethod
    def get_opclass(mcs):
        if isinstance(mcs.__opclass__, Types.TypePromise):
            mcs.__opclass__ = mcs.__opclass__.resolve()
            if isinstance(mcs.__opclass__, Types.TypePromise):
                raise Exceptions.Interfaces.LazyContainer.OpclassResolutionException(
                    "The framework was unable to find the specified __opclass__ class definition " +
                    f"(\"{mcs.__opclass__.typename}\") at runtime."
                )
        return mcs.__opclass__

    @classmethod
    def do_lazy_operation(mcs, funcname):
        _opclass = []
        def lazy_do(self, *args):
            opclass = _opclass[0] if len(_opclass) else mcs.get_opclass()
            ret = opclass(self, funcname)
            ret.set_args(*args)
            return ret
        return lazy_do

    @classmethod
    def do_constraining_operation(mcs, funcname):
        def do_now(self, *args):
            args = [arg.value if isinstance(arg, LazyContainer) else arg for arg in args]
            return getattr(self.value, funcname)(*args)
        return do_now

    @classmethod
    def hook_magic_methods(mcs, attrs):
        for attrname in LAZY_METHODS:
            if attrname in attrs:
                attrs["_magic_methods_to_not_override"].append(attrname)
            else:
                if attrname not in attrs["_magic_methods_to_not_override"]:
                    attrs[attrname] = mcs.do_lazy_operation(attrname)
        for attrname in CONSTRAINING_METHODS:
            if attrname not in attrs:
                attrs["_magic_methods_to_not_override"].append(attrname)
            else:
                if attrname not in attrs["_magic_methods_to_not_override"]:
                    attrs[attrname] = mcs.do_constraining_operation(attrname)


class TransparentLazyContainer(LazyContainer,
                               TransparentObjectInterface,
                               metaclass=TransparentLazyContainerMeta,
                               globaltype=True):
    @staticmethod
    def __mpc_meta_new_callback__(mcs, name, bases, attrs, **kwargs):
        for base in bases:
            if hasattr(base, "_magic_methods_to_not_override"):
                attrs["_magic_methods_to_not_override"] = base._magic_methods_to_not_override.copy()
                break
        else:
            attrs["_magic_methods_to_not_override"] = []

        mcs.hook_magic_methods(attrs)

    def __repr__(self,suppress_errors=True):
        ret = super(LazyContainer, self).__repr__(suppress_errors)
        if self.attribute_resolved("value"):
            try:
                if hasattr(self._value, "__iter__"):
                    if len(self._value) > 10:
                        ret += f" [{self._value[:8]}...]"
                    else:
                        ret += f" [{self._value}]"
                else:
                    ret += f" [{self._value}]"
            except:
                if suppress_errors:
                    ret += " [Error displaying value]"
                else:
                    raise
        return ret
