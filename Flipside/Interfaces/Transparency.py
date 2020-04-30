from Flipside.ManagedParameterClass import *

class TransparentObjectInterface(ManagedParameterClass, globaltype=True):

    transparently_dereference = InstanceVariable(True,typing=[bool])

    def give_dereferenced_value(self):
        raise NotImplementedError()


class TransparencyConsumer(ManagedParameterClass, globaltype=True):
    # If this is True, then when the user accesses a managed attribute, if the attribute contains a TransparentObject
    # (in Flipside, this means either a DataClass or a NodePromise), the object will have its value evaluated
    # immediately upon access.
    do_dereferencing = InstanceVariable(True,typing=[bool])

    def getter_callback(self,attrname,tentative_value):
        if self.__do_dereferencing__:
            # If the value has this attribute, we want to pretend to the DataClass implementer that the value is not
            # a LazyContainer object, but rather just the value it contains. This shouldn't be necessary, but it is
            # an optimization - if we let every single arithmetic operation performed by new_value within every DataClass
            # create a new Op object, then it would incur a lot of overhead. And plus, we don't want to fuzz those
            # operations, only the ones the user specifies.
            if isinstance(tentative_value, TransparentObject) and tentative_value.transparently_dereference:
                # note that this will raise a NonGenerationModeUninitializedValueException if parse_mode is True and
                # the LazyContainer object has not been solidified. The only way to solidify LazyContainer objects in
                # parse_mode is to set their values manually, as done by the ParseScope.
                try:
                    return tentative_value.value
                except NonGenerationModeUninitializedValueException:
                    if isinstance(tentative_value,DataClass):
                        assert tentative_value.nondeterministic
                        raise UnintegratedLazyParameterInParsingModeException(
                            f"The argument {attrname} passed to the DataClass instance {repr(self)} was a DataClass\n"+
                            "object that was declared to be nondeterministic. This is disallowed in parsing mode."
                        )
                    raise
        return tentative_value
