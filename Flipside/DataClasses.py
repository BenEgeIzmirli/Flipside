from Flipside.LazyClass import *
from Flipside.Exceptions import EmptyNodeError
from random import betavariate
import numpy as np

class MAXVALmeta(type):
    def __repr__(self):
        return "MAXVAL"
    def __str__(self):
        return "MAXVAL"

class MAXVAL(metaclass=MAXVALmeta):
    def __repr__(self):
        return "MAXVAL"
    def __str__(self):
        return "MAXVAL"

# TODO: make _Int documentation with visuals for strict, lean, etc (also tests)
class _Int(LazyPrimitive):
    argspec = [
        ("bitnum" , None),
        ("lower" , None),
        ("upper" , None),
        ("strict" , 1.0),
        ("lean" , 0.0),
        ("extremophilia" , 1.0)
    ]

    def masquerade(self,wrapper=None):
        if wrapper is None:
            return
        if hasattr(wrapper,"bitnum"):
            if wrapper.bitnum != self.bitnum:
                raise Exception("Can't mix integers with different bitnums ({} and {}).".format(wrapper.bitnum,self.bitnum))
        else:
            wrapper.bitnum = self.bitnum

    def _beta_coefficients(self):
        a = b = 1. - np.arctan(self.extremophilia) / (np.pi / 2)
        if self.lean > 0:
            a += abs(self.lean)
        else:
            b += abs(self.lean)
        return (a, b)

    def _randint(self, lower, upper):
        return int(betavariate(*self._beta_coefficients()) * (upper - lower + 1)) + lower

# Usage:
#
# UInt(N) - random N-bit number
# UInt(N,V) - Specifically the number V represented in N bits
# UInt(N,V1,V2) - An N-bit number between V1 and V2
#
# Any value of V, V1, or V2 can also be MAXVAL, which will always take the value 2**N-1.
#
class UInt(_Int):
    def validate(self):
        assert self.bitnum > 0
        if self.lower is None: # First use case, random number in bit range
            self.lower = 0
            self.upper = 2 ** self.bitnum - 1
        else:
            if self.lower is MAXVAL:
                self.lower = 2 ** self.bitnum - 1
            if self.upper is None: # Second use case, specifically the value in self.lower
                self.upper = self.lower
            else: # Third use case, value between self.lower and self.upper
                if self.upper is MAXVAL:
                    self.upper = 2 ** self.bitnum - 1

        if not (type(self.lower) == type(self.upper) == int):
            raise Exception("The lower and upper bounds must either be ints, or LazyClass objects that solidify to int values.")
        if not self.lower <= self.upper:
            raise Exception("The lower bound must be smaller than the upper bound.")
        if not self.lower >= 0:
            raise Exception("The lower bound of a UInt object must be positive. To represent negative numbers, use SInt.")
        if not 2 ** self.bitnum > self.upper:
            raise Exception("Unable to reperesent the number {} with {} bits.".format(self.upper,self.bitnum))

    def new_value(self):
        self.validate()
        bitnum = self.bitnum
        lower = self.lower
        upper = self.upper
        strict = self.strict

        if strict == 1.0:
            return self._randint(lower,upper)
        percent_in_bounds = (upper-lower+1)/(2**bitnum)
        if percent_in_bounds == 1.0:
            return self._randint(lower,upper)

        # low = percent_in_bounds*(-strict) if strict < 0.0 else 0.0
        # high = percent_in_bounds+(1-percent_in_bounds)*strict if strict > 0.0 else 1.0
        # if np.random.uniform(low=low,high=high) <= percent_in_bounds:
        #     return self._randint(lower,upper)

        if np.random.uniform() >= (strict + 1) / 2:
            total_oob = lower + (2**bitnum-1-upper)
            percent_oob_below_bounds = lower/total_oob
            if np.random.uniform() < percent_oob_below_bounds:
                return self._randint(0,lower-1)
            return self._randint(upper+1,2**bitnum-1)
        return self._randint(lower,upper)

# This could be a subclass of LazyWrapper but it is not because
# it is not intended to be added to a Data object directly. It is
# only meant to lazily evaluate the length of the thing passed
# to it.
class Len(LazyPrimitive):
    argspec = [
        ("thing" , None),
        ("strict" , 1.0),
        ("lean" , 0.0),
        ("extremophilia" , 1.0)
    ]

    def new_value(self):
        # TODO: fuzz the Len value
        return len(self.thing)

class Bytes(LazyPrimitive):
    argspec = [
        ("b" , None),
        ("strict" , 1.0)
    ]

    def masquerade(self,wrapper=None):
        pass

    def new_value(self):
        if not isinstance(self.b,bytes):
            if not isinstance(self.b,bytearray):
                raise Exception("Bytes object requires either a bytes or a bytearray object.")
            self.b = bytes(self.b)

        if self.strict == 1.0:
            return self.b
        b = bytearray(self.b)
        indices = np.arange(len(b))
        np.random.shuffle(indices)
        newvals = np.random.randint(0,256,int(len(b)*(-(self.strict-1))/2))
        for i in range(len(newvals)):
            b[indices[i]] = newvals[i]
        return bytes(b)

class String(Bytes):
    argspec = [
        ("s" , None),
        ("strict" , 1.0),
        ("encoding" , "ascii")
    ]

    def new_value(self):
        if isinstance(self.s,str):
            self.b = bytes(self.s,self.encoding)
        else:
            self.b = self.s
        return Bytes.new_value(self)

class RandomString(Bytes):
    argspec = [
        ("length" , None),
        ("charset" , [i for i in range(256)]),
        ("strict" , 1.0),
        ("encoding" , "ascii")
    ]

    def new_value(self):
        if not isinstance(self.length,int):
            raise Exception("Length of a RandomString object must be an int or int-representing LazyClass instance.")
        self.b = bytes(list(np.random.choice(self.charset,self.length)))
        return Bytes.new_value(self)


class RandomAscii(RandomString):
    argspec = [
        ("length" , None),
        ("charset" , [i for i in range(0x20,0x7d)]),
        ("strict" , 1.0),
        ("encoding" , "ascii")
    ]

class Empty(LazyPrimitive):
    def new_value(self):
        raise EmptyNodeError()

def Choose(*items,weights=None):
    if weights == None:
        element = items[np.random.randint(0,len(items))]
    else:
        assert len(weights) == len(items)
        dart = np.random.uniform(0.0,sum(weights))
        i = 0
        for w in weights:
            dart -= w
            if dart <= 0.0:
                break
            i += 1
        element = items[i]
    return element

