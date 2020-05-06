from Flipside.Interfaces.DependencyManagement import *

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

    _parse_mode = InstanceVariable(False, typing=[bool])

    def _get_parse_mode(self):
        return self._parse_mode
    def _set_parse_mode(self ,newval):
        self._parse_mode = newval
        if isinstance(self,DependencyManagementInterface):
            for attr in self.dependencies.values():
                # We can shortcut like this because the setter is recursive, so if parse_mode already has the desired
                # value for this dependency, then all child dependencies will also have the desired value.
                if attr.parse_mode != newval:
                    attr.parse_mode = newval
    parse_mode = property(_get_parse_mode ,_set_parse_mode)

    # with this function, the .value attribute of this object will raise an UnassignedValue exception if we are in
    # parsing mode, if this object is nondeterministic. It will also raise a
    def should_generate_values(self):
        if self.nondeterministic:
            return not self.parse_mode
        return True

    # This function should create a Data object (a bitarray with extra functionality), add its bits to the object,
    # and return the object.
    def give_dataobj(self):
        raise NotImplementedError()
