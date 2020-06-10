from Flipside.Interfaces.LazyContainer import *
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from Flipside.util.Data import Data
from numpy.random import randint

__all__ = [
    "int_stlc",
    "variable_bitnum_int_modulo_stlc",
    "int4_modulo_stlc",
    "nondeterministic_int4"
]

class int_stlc(StaticallyTypedLazyContainer):
    datatype = int
    bitnum = Parameter(typing=int)
    lower = Parameter(typing=int)
    upper = Parameter(typing=int)

    def new_value(self):
        return randint(self.lower ,self.upper)

    def match_consume(self ,dataobj):
        if len(dataobj) < self.bitnum:
            return None
        return self.bitnum

    def match_validate(self ,dataobj):
        j = dataobj.to_int()
        if j< self.lower or j > self.upper:
            return None
        return j

    def give_dataobj(self):
        ret = Data()
        ret.add(self.value, self.bitnum)
        return ret


class variable_bitnum_int_modulo_stlc(StaticallyTypedLazyContainer):
    datatype = int

    bitnum = Parameter(typing=[int])

    i = Parameter(typing=[int])

    def new_value(self):
        return (self.i + 5) % 10

    def match_consume(self, dataobj):
        if len(dataobj) < self.bitnum:
            return None
        return self.bitnum

    def match_validate(self, dataobj):
        j = dataobj.to_int()
        if j == (self.i + 5) % 10:
            return j
        return None

    def give_dataobj(self):
        ret = Data()
        ret.add(self.value, self.bitnum)
        return ret


class int4_modulo_stlc(variable_bitnum_int_modulo_stlc):
    bitnum = 4


class nondeterministic_int4(StaticallyTypedLazyContainer):
    datatype = int
    nondeterministic = True
    bitnum = 4
    i = Parameter(typing=[int])

    def new_value(self):
        return randint(0, self.i)

    def match_consume(self, dataobj):
        if len(dataobj) < self.bitnum:
            return None
        return self.bitnum

    def match_validate(self, dataobj):
        j = dataobj.to_int()
        if j >= 0 and j < self.i:
            return j
        return None

    def give_dataobj(self):
        ret = Data()
        ret.add(self.value, self.bitnum)
        return ret
