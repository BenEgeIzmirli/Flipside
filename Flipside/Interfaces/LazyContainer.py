from Flipside.Interfaces.metainterfaces.DependencyManagement import AcyclicDependencyTreeNode
from Flipside.util.MagicMethods import OperationsNullDefinedObject
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import CachedProperty
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import MPC_AdapterTo
import Flipside.util.Exceptions as Exceptions

__all__ = [
    "LazyContainer",
    "StaticallyTypedLazyContainer",
]

class LazyContainer(AcyclicDependencyTreeNode,
                    OperationsNullDefinedObject,
                    globaltype=True):

    proxytype_attrname = "value"

    def should_generate_values(self):
        return True

    def new_value(self):
        raise NotImplementedError()

    @property
    def solidified(self):
        return self.attribute_resolved("value")

    def _getvalue(self):
        if not self.should_generate_values():
            if not self.solidified:
                raise Exceptions.Interfaces.LazyContainer.NonGenerationModeUninitializedValueException(
                    "It was attempted to access the value of this LazyContainer object, but should_generate_values() " +
                    "indicated that a new value should not be generated for this object."
                )
            return self.value
        ret = self.new_value()
        ret_datatype = ret.datatype if isinstance(ret, LazyContainer) else type(ret)
        if isinstance(self,StaticallyTypedLazyContainer) and ret_datatype != self.datatype:
            raise Exceptions.Interfaces.LazyContainer.StaticTypeException(
                f"The new_value function of the StaticallyTypedLazyContainer object {self} returned a value ({ret}) " +
                f"which was incongruous with its statically defined datatype of {self.datatype}."
            )
        return ret

    value = CachedProperty(getter=_getvalue)

    @property
    def datatype(self):
        if self.solidified:
            return type(self._value)
        val = getattr(self,f"_{self.proxytype_attrname}")
        if isinstance(val, StaticallyTypedLazyContainer):
            return val.datatype
        else:
            raise Exceptions.Interfaces.LazyContainer.UnresolvedDatatypeException(
                f"It was attempted to determine the datatype of the object {self} before the object was solidified."
            )

    def __mpc_isinstance__(self, typetuple):
        if any(issubclass(othertype, LazyContainer) for othertype in typetuple):
            return True
        try:
            datatype = self.datatype
        except (Exceptions.ManagedParameterClass.InstanceVariable.UnassignedValueException,
                Exceptions.Interfaces.LazyContainer.UnresolvedDatatypeException):
            # If the value isn't yet assigned, or if the datatype is unresolved, we can pretend everything's ok. The
            # typing mismatch will be caught later.
            return True
        return issubclass(datatype, typetuple)

    # # This is added for compatibility with the Region object in Flipside. I know it's not ideal, but I feel that
    # # it's the most elegant solution. Otherwise, Region would have to monkey-patch all LazyContainer objects with
    # # the parent_region attribute while somehow bypassing the __slots__ restriction... which seems way less
    # # elegant than this.
    # __slots__ = ["parent_node",*AcyclicDependencyTreeNode.__slots__]
    # @MPC_AdapterTo("object_contained_within_a_region")
    # def regionobject_adapter(self, parent_node):
    #     self.parent_node = parent_node
    #     return self


class StaticallyTypedLazyContainer(LazyContainer, globaltype=True):
    datatype = NotImplemented

























