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

    def masquerade(self,wrapper=None):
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

class String(Bytes):
    argspec = (
        ("s",),
        (
            ("input_encoding" , "ascii"),
            ("output_encoding" , "utf-8")
        )
    )

    def new_value(self):
        # TODO: add modification operations similar to mangle
        # TODO: add "add random Unicode" or "remove random Unicode" operations
        if self.config.STRING_STRICTNESS == 1.0:
            if isinstance(self.s,str):
                self.b = self.s.encode(self.output_encoding)
            else:
                self.b = bytes(self.s)
            return super().new_value()
        b = [bytes(c,self.input_encoding) for c in self.s]
        indices = ModificationIndices(len(b),self.config.STRING_STRICTNESS)
        for i in range(len(indices)):
            op = Choose(self.config.STRING_OPERATIONS)
            if op == "swap_unicode_confusables":
                index = indices[i]
                cp = ord(self.s[index])
                if cp < 128:
                    asc = cp
                else:
                    uni = "\\u{:0>4}".format(cp)
                    if uni not in UNICODE_TO_ASCII:
                        continue
                    asc = np.random.choice(list(UNICODE_TO_ASCII[uni]))
                if asc not in ASCII_TO_UNICODE:
                    continue
                code_point = np.random.choice(list(ASCII_TO_UNICODE[asc]))
                fmt = Choose(self.config.UNICODE_ENCODING_STYLE)
                if fmt is None:
                    cp = code_point.encode('utf-8').decode('unicode_escape')
                else:
                    cp = fmt.format(code_point[2:4], code_point[4:6])
                b[index] = bytes(cp,self.output_encoding)
            elif op == "insert_zerowidth_unicode":
                index = np.random.choice(np.arange(len(b)))
                code_point = "\\u{}".format(np.random.choice(ZERO_WIDTH))
                fmt = Choose(self.config.UNICODE_ENCODING_STYLE)
                if fmt is None:
                    cp = code_point.encode('utf-8').decode('unicode_escape')
                else:
                    cp = fmt.format(code_point[2:4],code_point[4:6])
                b.insert(index,bytes(cp,self.output_encoding))
        self.b = b''.join(b)
        return super().new_value()

class RandomAscii(String):
    charset = {chr(i):1. for i in range(128)}
    argspec = (
        ("length",),
        (
            ("output_encoding" , "utf-8"),
        )
    )

    def new_value(self):
        if not isinstance(self.length,int):
            raise Exception("Length of a RandomString object must be an int or int-representing LazyClass instance.")
        self.input_encoding = "ascii"
        length = self.length
        length_strictness = self.config.RANDOMSTRING_STRICTNESS
        if length_strictness < 1.0:
            bitnum = 0
            while 2**bitnum < 2*length:
                bitnum += 1
            length = UInt(bitnum,length,length_strictness)
        chars = list(self.charset.keys())
        weights = np.array(list(self.charset.values()))
        weights /= sum(weights)
        self.s = "".join(list(np.random.choice(chars,length,p=weights)))
        return String.new_value(self)


class RandomPrintableAscii(RandomAscii):
    charset = {chr(i):1. for i in range(0x20,0x7d)}

class RandomUrlChars(RandomAscii):
    # From RFC 3986 section 2
    gen_delims = {c:1. for c in ":/?#[]@"}
    sub_delims = {c:1. for c in "!$&'()*+,;="}
    nums = {c:3. for c in "0123456789"}
    uppers = {chr(c):3. for c in range(0x41,0x5b)}
    lowers = {chr(c):3. for c in range(0x61,0x7b)}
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

