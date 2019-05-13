from Flipside.LazyClass import *
from Flipside.Exceptions import EmptyNodeError
from random import betavariate
from Flipside.Config import Config
from Flipside.UnicodeSubstitutions import *
from Flipside.Stats import *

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
@BaseClass
class _Int(DataClass):
    argspec = (
        ("bitnum",),
        (
            ("lower" , None),
            ("upper" , None),
            ("lean" , 0.0),
            ("extremophilia" , 1.0)
        )
    )

    def masquerade(self,wrapper=None,elements=[]):
        if wrapper is None:
            return
        if not hasattr(wrapper,"bitnum"):
            wrapper.bitnum = self.bitnum
        else:
            if self.bitnum > wrapper.bitnum:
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
        strict = self.config.INTEGER_STRICTNESS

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

def Len(thing):
    return Op(thing,"__len__")

@BaseClass
class Bytes(DataClass):
    argspec = (
        ("b",),
        (
            ("strict" , None),
        )
    )

    def new_value(self):
        if not isinstance(self.b,bytes):
            if not isinstance(self.b,bytearray):
                raise Exception("Bytes object requires either a bytes or a bytearray object.")
            self.b = bytes(self.b)

        if self.config.BYTES_STRICTNESS == 1.0:
            return self.b
        b = bytearray(self.b)
        indices = np.arange(len(b))
        np.random.shuffle(indices)
        newvals = np.random.randint(0,256,int(len(b)*(-(self.config.BYTES_STRICTNESS-1))/2))
        for i in range(len(newvals)):
            b[indices[i]] = newvals[i]
        return bytes(b)


AcceptableEncodings = [
    "APL-ISO-IR-68",
    "CP424",
    "IBMGRAPH",
    "US-ASCII-QUOTES",
    "windows-1250",
    "windows-1251",
    "windows-1252",
    "windows-1253",
    "windows-1254",
    "windows-1255",
    "windows-1256",
    "windows-1257",
    "windows-1258",
    "windows-874",
    "CP864",
    "CP037",
    "CP1026",
    "CP500",
    "CP875",
    "DINGBATS",
    "KEYBOARD",
    "SYMBOL",
    "symbol",
    "zdingbat",
    "JAPANESE",
    "GSM0338"
]
class String(Bytes):
    argspec = (
        ("s",),
        (
            ("encoding" , "ascii"),
        )
    )

    def new_value(self):
        if self.encoding != "ascii" and self.encoding not in AcceptableEncodings:
            raise Exception("Invalid encoding {}. Must be one of the following:\n{}".format(self.encoding,AcceptableEncodings))

        fuzz_encoding = self.config.UNICODE_ENCODING
        if fuzz_encoding and fuzz_encoding not in AcceptableEncodings:
            raise Exception("Invalid fuzz encoding {}. Must be one of the following:\n{}".format(fuzz_encoding,AcceptableEncodings))
        if isinstance(self.s,str):
            b = bytearray(self.s,self.encoding)
        else:
            b = bytearray(self.s)

        assert self.encoding == "ascii" # just for now...

        if not fuzz_encoding:
            fuzz_encoding = Choose(list(BESTFIT_SUBSTITUTIONS_BY_CHARSET.keys()))
        indices = ModificationIndices(len(b),self.config.UNICODE_ENCODING_STRICTNESS)
        for i in range(len(indices)):
            index = indices[i]
            asc = b[index]
            if asc not in BESTFIT_SUBSTITUTIONS_BY_CHARSET[fuzz_encoding]:
                continue
            substitutions = BESTFIT_SUBSTITUTIONS_BY_CHARSET[fuzz_encoding][asc]
            code_point = int(Choose(substitutions)["Unicode"],16)
            substitution = code_point # todo: actually do the encoding stuff
            b[index:index+1] = bytearray([substitution>>8,substitution&0xff])
            for j in range(len(indices)):
                if indices[j] > index:
                    indices[j] += 1
        self.b = bytes(b)
        return Bytes.new_value(self)

class RandomString(String):
    charset = {i:1. for i in range(256)}
    argspec = (
        ("length",),
        (
            ("encoding" , "ascii"),
        )
    )

    def new_value(self):
        if not isinstance(self.length,int):
            raise Exception("Length of a RandomString object must be an int or int-representing LazyClass instance.")
        length = self.length
        length_strictness = self.config.RANDOMSTRING_LENGTH_STRICTNESS
        if length_strictness < 1.0:
            bitnum = 0
            while 2**bitnum < 2*length:
                bitnum += 1
            length = UInt(bitnum,length,length_strictness)
        chars = list(self.charset.keys())
        weights = np.array(list(self.charset.values()))
        weights /= sum(weights)
        self.s = bytes(list(np.random.choice(chars,length,p=weights)))
        return String.new_value(self)


class RandomPrintableAscii(RandomString):
    charset = {i:1. for i in range(0x20,0x7d)}

class RandomUrlChars(RandomString):
    # From RFC 3986 section 2
    gen_delims = {ord(c):1. for c in ":/?#[]@"}
    sub_delims = {ord(c):1. for c in "!$&'()*+,;="}
    nums = {ord(c):3. for c in "0123456789"}
    uppers = {c:3. for c in range(0x41,0x5b)}
    lowers = {c:3. for c in range(0x61,0x7b)}
    charset = {**gen_delims,**sub_delims,**nums,**uppers,**lowers}

@BaseClass
class Empty(DataClass):
    def new_value(self):
        raise EmptyNodeError()

class Enum(LazyWrapper):
    argspec = (
        (),
        (
            ("choices",[]),
        )
    )
    def new_value(self):
        return Choose(self.choices)

def Maybe(one_in_x):
    if Config.INNOVATION_STRICTNESS == 1.0:
        return False
    return not int(random()*(-one_in_x/(Config.INNOVATION_STRICTNESS-1)))

def RepeatAboutNTimes(n):
    if Config.INNOVATION_STRICTNESS == 1.0:
        return False
    n *= -(Config.INNOVATION_STRICTNESS-1)
    return bool(int(random()*(n+1)))

def Choose(items,weights=None):
    if isinstance(items,dict):
        itemdict = items
        items = np.array(list(itemdict.keys()))
        weights = np.array(list(itemdict.values()))
        weights /= sum(weights)
    return np.random.choice(items,p=weights)

