from Flipside.util.Stats import Choose
from Flipside.Interfaces.Parseability import *

class DataClass(DependencyManagementInterface,
                ParseabilityInterface,
                StaticallyTypedLazyContainer,
                globaltype=True):

    __transparently_dereference_for_user__ = True

    # If this is True, then when the user accesses a managed attribute, if the attribute contains a DataClass
    # or a ThrowawayNodeWrapper (or any future classes that declare __transparently_dereference_for_user__),
    # the object will have its value evaluated immediately upon access.
    __do_dereferencing__ = True

    # given a Data object, evaluate how many bits you can claim as yours from the parsing tape. The consumed bits
    # will later be validated by match_validate.
    #
    # Return None for a negative consume operation (for instance, not enough bits, or you were expecting a GUID
    # but the data is not in GUID format, etc), and a nonnegative integer for a successful consume operation that
    # consumes 0 or more bits from the tape.
    def match_consume(self,dataobj):
        raise NotImplementedError()

    # given a Data object, evaluate whether the data contained within it is valid for your object type. For instance,
    # if you are expecting the contents of the consumed bits to be a hexadecimal ascii string corresponding to a
    # particular number, check whether the string is all ascii characters (if that wasn't already checked by
    # match_consume), then check whether the integer version of that number is equal to the number you were expecting.
    #
    # Return None for a negative validation result, and the internal value for a positive validation result.
    # The internal value should be what the user "means" when they reference this object in the flipfunction. For
    # instance, for a numeric object, even if the final representation is an ascii string, when the user references
    # the object they will be referring to the integer value represented by the ascii.
    def match_validate(self,dataobj):
        raise NotImplementedError()


    # todo: replace these with the MangleabilityInterface
    mangle_weights = NotImplemented

    def mangle_once(self):
        callbacks = OrderedDict()

        # by using __dict__ instead of __dir__, we only get the functions that are specified
        # in this specific class definition, instead of those that may be inherited from base
        # classes.
        for attrname,attr in type(self).__dict__.items():
            if not callable(attr):
                continue
            if not hasattr(attr,"mangle_handler"):
                continue
            callbacks[attrname] = (attr.mangle_controller_name,attr)

        composite_weights = {}
        for callback_name,tup in callbacks.items():
            controller_name,callback = tup
            composite_weights[callback_name] = getattr(self,controller_name)[callback_name]

        if len(composite_weights):
            return callbacks[Choose(composite_weights)][1](self)
        else:
            return None



    def getter_callback(self,attrname,tentative_value):
        if self.__do_dereferencing__:
            # If the value has this attribute, we want to pretend to the DataClass implementer that the value is not
            # a LazyContainer object, but rather just the value it contains. This shouldn't be necessary, but it is
            # an optimization - if we let every single arithmetic operation performed by new_value within every DataClass
            # create a new Op object, then it would incur a lot of overhead. And plus, we don't want to fuzz those
            # operations, only the ones the user specifies.
            if hasattr(tentative_value,"__transparently_dereference_for_user__"):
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


def MangleHandler(controller_name):
    def mangle_wrapper(func):
        func.mangle_handler = True
        func.mangle_controller_name = controller_name
        return func
    return mangle_wrapper
























