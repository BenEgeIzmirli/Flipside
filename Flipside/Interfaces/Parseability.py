from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from Flipside.Interfaces.metainterfaces.DependencyManagement import AcyclicDependencyTreeNode

__all__ = ["ParseabilityInterface"]


# todo: this neds to inherit from AcyclicDependencyTreeNode because it relies on self.dependencies in the parse_mode setter

class ParseabilityInterface(ManagedParameterClass):

    # Some LazyContainer objects represent values that are inherently nondeterministic. For instance, a UInt(8)
    # represents a random unsigned integer value in the range [0,256). Others represent values that are deterministic
    # with respect to any external references they may have - for instance in Len(NumberToAscii(self["numeric"])),
    # NumberToAscii will always return the same value given some value contained in self["numeric"], and Len will
    # always return the same value given the same value of NumberToAscii(self["numeric"]).
    #
    # In parsing mode, if we have nested DataClasses as in the example above, we do not want to generate a value
    # for the inner DataClass if it is nondeterministic, as it would lead to nondeterministic parsing behavior.
    # For instance, Len(NumberToAscii(UInt(8))) would yield a number in the range [1,3) which would break our
    # parsing logic. So, we must allow value generation for parseable objects with deterministic values, but not
    # for parseable objects with nondeterministic values.
    nondeterministic = False

    def _set_parse_mode(self, newval):
        self._parse_mode = newval
        if isinstance(self, AcyclicDependencyTreeNode):
            for attr in self.dependencies.values():
                # We can shortcut like this because the setter is recursive, so if parse_mode already has the desired
                # value for this dependency, then all child dependencies will also have the desired value.
                if attr.parse_mode != newval:
                    attr.parse_mode = newval
    parse_mode = CachedProperty(setter=_set_parse_mode, default=False, typing=bool)
    # todo: replace this with CachedParameter, after MPC is updated to support setters in CachedParameters

    # with this function, the .value attribute of this object will raise an UnassignedValueException if we are in
    # parsing mode, if:
    #     - this object is nondeterministic, OR
    #     - any recursively-enumerated dependency of this object is nondeterministic
    def should_generate_values(self):
        if self.nondeterministic:
            return not self.parse_mode
        return True

    # This function should create a Data object (a bitarray with extra functionality), add its bits to the object,
    # and return the object.
    def give_dataobj(self):
        raise NotImplementedError()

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
    # instance, for an ascii representation of a numeric object, even if the final representation is an ascii string,
    # when the user references the object they will be referring to the integer value represented by the ascii.
    def match_validate(self,dataobj):
        raise NotImplementedError()






















