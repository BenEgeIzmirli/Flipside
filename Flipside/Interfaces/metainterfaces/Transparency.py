from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *

__all__ = ["TransparentObjectInterface","TransparencyConsumer"]


class TransparentObjectInterface(ManagedParameterClass, globaltype=True):

    transparently_dereference = InstanceVariable(True,typing=[bool])

    def give_dereferenced_value(self):
        raise NotImplementedError()


class TransparencyConsumer(ManagedParameterClass, globaltype=True):
    # If this is True, then when the user accesses a managed attribute, if the attribute contains a TransparentObject
    # (in Flipside, this means either a DataClass or a NodePromise), the attribute lookup will return the
    # dereferenced (transparently wrapped) value of the object instead of the object itself. For instance, given
    # a NodePromise that is transparently wrapping a Node object, if the NodePromise is assigned to a managed
    # attribute "var" on a TransparencyConsumer instance, and if transparently_dereference is set to True on
    # the NodePromise and do_dereferencing is set to True on the transparency consumer, then accessing ".var" on
    # the TransparencyConsumer instance will return the node contained by the NodePromise instead of the NodePromise
    # itself.
    do_dereferencing = InstanceVariable(True,typing=[bool])

    @MPC_GetterCallback
    def maybe_dereference_transparent_object(self,attrname,tentative_value):
        # We need to shortcut in case the attribute is the TransparencyConsumer's do_dereferencing attribute.
        # Otherwise, the do_dereferencing attribute will be subject to this callback, and the
        # "if self.do_dereferencing:" line below will trigger an infinite recursion.
        if attrname == "do_dereferencing":
            return tentative_value

        if self.do_dereferencing:
            # If the value has this attribute, we want to pretend to the DataClass implementer that the value is not
            # a LazyContainer object, but rather just the value it contains. This shouldn't be necessary, but it is
            # an optimization - if we let every single arithmetic operation performed by new_value within every DataClass
            # create a new Op object, then it would incur a lot of overhead. And plus, we don't want to fuzz those
            # operations, only the ones the user specifies.
            if isinstance(tentative_value, TransparentObjectInterface) and tentative_value.transparently_dereference:
                # note that this will raise a NonGenerationModeUninitializedValueException if parse_mode is True and
                # the LazyContainer object has not been solidified. The only way to solidify LazyContainer objects in
                # parse_mode is to set their values manually, as done by the ParseScope.
                return tentative_value.give_dereferenced_value()
        return tentative_value
