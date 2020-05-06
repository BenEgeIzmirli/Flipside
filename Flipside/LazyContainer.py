from Flipside.MagicMethods import *
from Flipside.ManagedParameterClass import *
from Flipside.ManagedParameterClass import ManagedParameterClassMeta, OperationsNullDefinedObject
from Flipside.Exceptions import *
from Flipside.Data import *


class LazyContainerMeta(ManagedParameterClassMeta, globaltype=True):

    __opclass__ = Types.get_global_type("Op")

    @classmethod
    def get_opclass(mcs):
        if isinstance(mcs.__opclass__, Types.TypePromise):
            mcs.__opclass__ = mcs.__opclass__.resolve()
            if isinstance(mcs.__opclass__, Types.TypePromise):
                raise LazyContainerExceptions.OpclassResolution(
                    "The framework was unable to find the specified __opclass__ class definition " +
                    f"(\"{mcs.__opclass__.typename}\") at runtime."
                )
        return mcs.__opclass__

    @classmethod
    def do_lazy_operation(mcs, funcname):
        def lazy_do(self, *args):
            ret = mcs.get_opclass()(self, funcname)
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


class LazyContainer(ManagedParameterClass, OperationsNullDefinedObject, metaclass=LazyContainerMeta, globaltype=True):
    @staticmethod
    def __meta_new_callback__(mcs, name, bases, attrs, **kwargs):
        for base in bases:
            if hasattr(base, "_magic_methods_to_not_override"):
                attrs["_magic_methods_to_not_override"] = base._magic_methods_to_not_override.copy()
                break
        else:
            attrs["_magic_methods_to_not_override"] = []

        mcs.hook_magic_methods(attrs)

    @property
    def datatype(self):
        if not self.solidified:
            raise LazyContainerExceptions.UnresolvedDatatype()
        val = self._value
        if isinstance(val, LazyContainer):
            return val.datatype
        return type(val)

    def __mpc_isinstance__(self, othertype):
        assert isinstance(othertype, type)
        if issubclass(othertype, LazyContainer):
            return isinstance(self, othertype)
        try:
            datatype = self.datatype
        except (InstanceVariableExceptions.UnassignedValueException, LazyContainerExceptions.UnresolvedDatatype):
            # If the datatype is unresolved, we can pretend everything's ok. The typing mismatch will be caught later.
            return True
        return issubclass(datatype, othertype)

    @property
    def solidified(self):
        return self.attribute_resolved("value")

    # set to True if it has started to solidify, but has not finished. This allows the detection of cyclical
    # dependency loops.
    _being_solidified = InstanceVariable(False, typing=[bool])

    def _getvalue(self):
        if not self.should_generate_values():
            if not self.attribute_resolved("value"):
                raise NonGenerationModeUninitializedValueException(
                    "It was attempted to access the value of this LazyContainer object, but should_generate_values() " +
                    "indicated that a new value should not be generated for this object."
                )
            return self.value
        if self._being_solidified:
            raise CyclicalDependencyError("value of " + repr(self))
        self._being_solidified = True
        try:
            return self.new_value()
        except CyclicalDependencyError as e:
            raise_cyclical = str(e)
        finally:
            self._being_solidified = False
        raise CyclicalDependencyError("value of " + repr(self) + " -> " + raise_cyclical)

    value = CachedProperty(getter=_getvalue)

    def should_generate_values(self):
        return True

    def new_value(self):
        raise NotImplementedError()

    def __repr__(self):
        ret = super(LazyContainer, self).__repr__()
        if self.attribute_resolved("value"):
            if hasattr(self._value, "__iter__"):
                if len(self._value) > 10:
                    ret += " [{}...]".format(self._value[:8])
                else:
                    ret += " [{}]".format(self._value)
            else:
                ret += " [{}]".format(self._value)
        return ret

class _StaticallyTypedLazyContainer(LazyContainer, globaltype=True):
    datatype = NotImplemented

    value = CachedProperty(getter=LazyContainer._getvalue)

    def setter_callback(self, attrname, tentative_value):
        if self.datatype in [NotImplemented, None]:
            raise StaticTypingException("Implementers of StaticallyTypedLazyContainer must declare a non-None datatype attribute.")
        if hasattr(tentative_value, "__mpc_isinstance__"):
            instance_check = tentative_value.__mpc_isinstance__(self.datatype)
        else:
            instance_check = isinstance(tentative_value, self.datatype)
        if not instance_check:
            raise StaticTypingException(f"{self.__class__.__name__} has a datatype of {self.datatype}, " +
                                        f"but the value evaluated to an object of type {type(tentative_value)}.")
        return tentative_value


class StaticallyTypedLazyContainer(_StaticallyTypedLazyContainer, globaltype=True, inherit_callbacks=False):
    # bitnum must be specified if the type of this container is an int. Bitnum should be a property that has a
    # value corresponding to the number of bits to use to represent this number on the final Data object.
    bitnum = NotImplemented

    # todo: factor in endianness as well

#
# class ProxyTypedLazyContainerMeta(LazyContainerMeta, globaltype=True):
#
#     def __new__(mcs, name, bases, attrs, **kwargs):
#         if "proxytype_attrname" in attrs:
#             proxytype_attrname = attrs["proxytype_attrname"]
#         else:
#             proxytype_attrname = None
#             for base in bases:
#                 if "proxytype_attrname" in dict(base):
#                     proxytype_attrname = getattr(base, "proxytype_attrname")
#         for attrname in IOPS_TO_OPS:
#             if attrname not in attrs:
#                 attrs[attrname] = mcs.do_iop(IOPS_TO_OPS[attrname], proxytype_attrname)
#         return super().__new__(mcs, name, bases, attrs, **kwargs)
#
#     @classmethod
#     def do_iop(mcs, funcname, proxytype_attrname):
#         def do_lazy_iop(self, *args):
#             ret = mcs.get_opclass()(getattr(self, proxytype_attrname), funcname)
#             ret.set_args(*args)
#             setattr(self, proxytype_attrname, ret)
#             return ret
#         return do_lazy_iop


class ProxyTypedLazyContainer(StaticallyTypedLazyContainer, globaltype=True):
    proxytype_attrname = None

    @property
    def datatype(self):
        if self.proxytype_attrname is None:
            raise LazyContainerExceptions.NoProxyAttrname(
                "ProxyTypedLazyContainer implementers must specify the proxy attribute name " +
                "which will determine the object's type."
            )
        # try:
        proxytype_attr = getattr(self, self.proxytype_attrname)
        # except UnassignedValueException:
        #     raise UnresolvedDatatypeException()
        if isinstance(proxytype_attr, LazyContainer):
            return proxytype_attr.datatype

        return type(proxytype_attr)


class Op(ProxyTypedLazyContainer, globaltype=True):

    __transparently_dereference_for_user__ = True

    proxytype_attrname = "target"

    target = Parameter()
    opname = Parameter(typing=[str])

    # this is hacky but should do the trick for magic methods, as no magic methods
    # currently exist that take more than two operands.
    arg0 = InstanceVariable()
    arg1 = InstanceVariable()

    arg_ct = InstanceVariable(typing=[int])

    def set_args(self, *args):
        if len(args) not in (0, 1, 2):
            raise ArgumentCountException(str(len(args)))
        for i in range(len(args)):
            setattr(self, f"arg{i}", args[i])
        self.arg_ct = len(args)

    def args(self):
        return [getattr(self, "arg{}".format(i)) for i in range(self.arg_ct)]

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
                raise DatatypeMixingError(f"Cannot mix the datatypes {target_datatype} and {arg_datatype}")
        return target_datatype

    # def determine_bitnum(self):
    #     stack = [self]
    #     bitnum = None
    #     while len(stack):
    #         lc = stack.pop()
    #         if isinstance(lc, ProxyTypedLazyContainer):
    #             stack.append(getattr(lc, lc.proxytype_attrname))
    #         elif isinstance(lc, StaticallyTypedLazyContainer):
    #             if lc.datatype is int:
    #                 if bitnum is None:
    #                     bitnum = lc.bitnum
    #                 elif bitnum != lc.bitnum:
    #                     raise Exception() # todo handle this better
    #         elif isinstance(lc, LazyContainer):
    #             raise Exception("Can't do dynamically typed lazycontainers")
    #     return bitnum

    def new_value(self):
        targetval = self.target.value
        self.validate_datatypes()

        return getattr(targetval, self.opname)(*self.args())

    def give_dataobj(self):
        raise GenerationFromOperationObjectException(
            "Do not assign the values of operations directly to Nodes, because it leaves the output value's typing\n"+
            "ambiguous. Use arithmetic/logical operands only to obtain a value, and feed it into another DataClass\n"+
            "object. For instance, instead of self[\"a\"] = self[\"b\"]+1, specify self[\"a\"] = UInt(8, self[\"b\"]+1)."
        )
        # ret = Data()
        # if self.datatype is int:
        #     ret.add(self.value, self.bitnum)
        # # todo: improve this and add support for other datatypes
        # return ret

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

    def __repr__(self):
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
            if isinstance(child, Op):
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
