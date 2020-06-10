from Flipside.util.MagicMethods import *
from Flipside.Interfaces.LazyContainer import LazyContainer, StaticallyTypedLazyContainer
from Flipside.Interfaces.metainterfaces.Transparency import TransparentObjectInterface
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import ManagedParameterClassMeta
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import Parameter, InstanceVariable
import Flipside.util.Exceptions as Exceptions
import Flipside.util.Types as Types

__all__ = [
    "TransparentWrapper",
    "StaticallyTypedTransparentWrapper"
]


class TransparentWrapperMeta(ManagedParameterClassMeta, globaltype=True):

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
        def lazy_do(self, *args):
            if len(self._opclass_cache):
                opclass = self._opclass_cache[0]
            else:
                opclass = mcs.get_opclass()
                self._opclass_cache.append(opclass)
            ret = opclass(self, funcname, verbosity=self.verbosity)
            ret.set_args(*args)
            if self.verbosity > 2:
                # todo: convert these to logging calls
                print(f"Lazily evaluating {self}.{funcname}({', '.join([repr(arg) for arg in args])})")
            return ret
        return lazy_do

    @classmethod
    def do_constraining_operation(mcs, funcname):
        def do_now(self, *args):
            args = [arg.value if isinstance(arg, LazyContainer) else arg for arg in args]
            if self.verbosity > 2:
                # todo: convert these to logging calls
                print(f"Evaluating the value of {self}.{funcname}({', '.join([repr(arg) for arg in args])})")
            return getattr(self.value, funcname)(*args)
        return do_now

    @classmethod
    def hook_magic_methods(mcs, attrs, do_lazy_evaluation=True, all_methods_lazy=False):
        if do_lazy_evaluation:
            if all_methods_lazy:
                lazy_methods = LAZY_METHODS + CONSTRAINING_METHODS
                constraining_methods = []
            else:
                lazy_methods = LAZY_METHODS
                constraining_methods = CONSTRAINING_METHODS
        else:
            lazy_methods = []
            constraining_methods = LAZY_METHODS + CONSTRAINING_METHODS

        for attrname in lazy_methods:
            if attrname in attrs:
                attrs["_magic_methods_to_not_override"].append(attrname)
            else:
                if attrname not in attrs["_magic_methods_to_not_override"]:
                    attrs[attrname] = mcs.do_lazy_operation(attrname)

        for attrname in constraining_methods:
            if attrname in attrs:
                attrs["_magic_methods_to_not_override"].append(attrname)
            else:
                if attrname not in attrs["_magic_methods_to_not_override"]:
                    attrs[attrname] = mcs.do_constraining_operation(attrname)


class _TransparentWrapper(TransparentObjectInterface, metaclass=TransparentWrapperMeta):

    __tw_do_lazy_evaluation__ = True
    __tw_all_methods_lazy__ = False

    @staticmethod
    def __mpc_meta_new_callback__(mcs, name, bases, attrs, **kwargs):

        # This contains the lazy operation class as resolved by the get_opclass function. Looking up the opclass this
        # way is more efficient because the opclass will not change for any one class definition, so we can avoid the
        # function call to get_opclass for every lazy operation.
        attrs["_opclass_cache"] = []

        for base in bases:
            if hasattr(base, "_magic_methods_to_not_override"):
                attrs["_magic_methods_to_not_override"] = base._magic_methods_to_not_override.copy()
                break
        else:
            attrs["_magic_methods_to_not_override"] = []

        lazy = True
        all_lazy = False
        if "__tw_do_lazy_evaluation__" in attrs:
            lazy = attrs["__tw_do_lazy_evaluation__"]
            all_lazy = attrs["__tw_all_methods_lazy__"]
        else:
            for base in bases:
                base_lazy = getattr(base,"__tw_do_lazy_evaluation__",None)
                base_all_lazy = getattr(base,"__tw_all_methods_lazy__",None)
                if base_lazy is not None:
                    lazy = base_lazy
                    all_lazy = base_all_lazy
                    break

        mcs.hook_magic_methods(attrs, lazy, all_lazy)

    def give_dereferenced_value(self):
        return self.value

    def __repr__(self,suppress_errors=True):
        ret = super().__repr__(suppress_errors)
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


class TransparentWrapper(LazyContainer, _TransparentWrapper, globaltype=True):
    pass


class StaticallyTypedTransparentWrapper(StaticallyTypedLazyContainer, TransparentWrapper, globaltype=True):
    pass


# class StaticallyTypedTransparentWrapper(TransparentWrapper, globaltype=True):
#     datatype = NotImplemented
#
#     # @MPC_NonInheriting_SetterCallback
#     # def validate_datatype(self, attrname, tentative_value):
#     #     if self.datatype in [NotImplemented, None]:
#     #         raise Exceptions.TransparentWrapper.StaticTypingException(
#     #             "Implementers of StaticallyTypedLazyContainer must declare a non-None datatype attribute."
#     #         )
#     #     if hasattr(tentative_value, "__mpc_isinstance__"):
#     #         instance_check = tentative_value.__mpc_isinstance__(self.datatype)
#     #     else:
#     #         instance_check = isinstance(tentative_value, self.datatype)
#     #     if not instance_check:
#     #         raise Exceptions.TransparentWrapper.StaticTypingException(
#     #             f"{self.__class__.__name__} has a datatype of {self.datatype}, but the value evaluated to an " +
#     #             f"object of type {type(tentative_value)}."
#     #         )
#     #     return tentative_value
#     # todo: factor in endianness as well


class TransparentOperation(TransparentWrapper, globaltype=True):
    proxytype_attrname = "target"

    target = Parameter(typing=TransparentWrapper)
    opname = Parameter(typing=str)

    # this is hacky but should do the trick for magic methods, as no magic methods
    # currently exist that take more than two operands.
    arg0 = InstanceVariable()
    arg1 = InstanceVariable()

    arg_ct = InstanceVariable(typing=int)

    __mpc_python_init_ok__ = True
    def __init__(self, *args, verbosity=None, **kwargs):
        if verbosity is not None:
            self.verbosity = verbosity
        super().__init__(*args, **kwargs)

    def set_args(self, *args):
        if len(args) not in (0, 1, 2):
            raise Exceptions.TransparentWrapper.ArgumentCountException(str(len(args)))
        for i in range(len(args)):
            setattr(self, f"arg{i}", args[i])
        self.arg_ct = len(args)

    def arg_values(self):
        ret = []
        for i in range(self.arg_ct):
            arg = getattr(self, "arg{}".format(i))
            if isinstance(arg, LazyContainer):
                arg = arg.value
            ret.append(arg)
        return ret

    @property
    def datatype(self):
        val = self.target
        if isinstance(val, LazyContainer):
            return val.datatype
        return type(val)

    def validate_datatypes(self):
        target_datatype = self.datatype
        for i in range(self.arg_ct):
            arg = getattr(self, f"arg{i}")
            if isinstance(arg, LazyContainer):
                arg_datatype = arg.datatype
            else:
                arg_datatype = type(arg)
            # todo: handle cross-datatype stuff here, like a string multiplied by an int
            if arg_datatype != target_datatype:
                raise Exceptions.TransparentWrapper.DatatypeMixingException(
                    f"Cannot mix the datatypes {target_datatype} and {arg_datatype}"
                )
        return target_datatype

    def new_value(self):
        targetval = self.target.value
        self.validate_datatypes()
        return getattr(targetval, self.opname)(*self.arg_values())

    # def is_numeric(self):
    #     # There is no operation that can be applied to a Python number (aside from
    #     # __repr__ or __str__, which are avoided in this framework) to return a
    #     # string. So, if the target is numeric, this Op should also behave as if
    #     # it were numeric.
    #     if self._target.is_numeric():
    #         return True
    #
    #     # At this point, we are certain that the target of this operation is
    #     # non-numeric, that is, stringlike.
    #
    #     # __hash__ and __len__ are the only two magic methods that can be called
    #     # on a Python string to return a number.
    #     if self.opname in ["__hash__", "__len__"]:
    #         return True
    #     return False

    # todo: implement either masquerading or casting to simple types like int or str

    def __repr__(self, suppress_errors=True):
        target = self.target
        targetrepr = repr(target) if not hasattr(target, "__oprepr__") else target.__oprepr__()
        if self.opname in LAZY_METHOD_SINGULAR_OPERATIONS:
            return LAZY_METHOD_SINGULAR_OPERATIONS[self.opname].format(targetrepr)
        if self.opname in LAZY_METHOD_ORDER_OF_OPERATIONS:
            child = self.arg0
            childrepr = repr(child) if not hasattr(child, "__oprepr__") else child.__oprepr__()

            # TODO: investigate bug where the following:
            #        If(self["a"]<2, UInt(8, 1), UInt(8, 2))
            #    prints as:
            #        If(Op(Node(/a)[...nodevalue...], __lt__, 2), UInt(8, 1), UInt(8, 2))
            #    instead of:
            #        If(Node(/a)<2, UInt(8, 1), UInt(8, 2))
            if isinstance(child, TransparentOperation):
                my_precedence = LAZY_METHOD_ORDER_OF_OPERATIONS[self.opname]["precedence"]
                if child.opname in LAZY_METHOD_ORDER_OF_OPERATIONS:
                    child_precedence = LAZY_METHOD_ORDER_OF_OPERATIONS[child.opname]["precedence"]
                else:
                    child_precedence = 20
                if my_precedence > child_precedence:
                    childrepr = f"({childrepr})"
            fmt = LAZY_METHOD_ORDER_OF_OPERATIONS[self.opname]["string_representation"]
            return fmt.format(targetrepr, childrepr)
        return super().__repr__()
