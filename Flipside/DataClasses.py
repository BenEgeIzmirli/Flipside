from Flipside.LazyClass import *
from Flipside.Exceptions import EmptyNodeError
from random import betavariate
from Flipside.Config import Config
from Flipside.UnicodeSubstitutions import *
from Flipside.Stats import *
from Flipside.Syntax import *

# TODO: make Number documentation with visuals for strict, lean, etc (also tests)
# TODO: investigate whether custom BaseClass implementation can be replaced with ABC module
@BaseClass
class Number(DataClass):
    _basetype = NotImplemented

    bitnum = Parameter(typing=[int])

    lower = Parameter(default=None,typing=[int,type(None),MAXVALtype,MINVALtype])
    upper = Parameter(default=None,typing=[int,type(None),MAXVALtype,MINVALtype])
    lean = Parameter(default=0.,typing=[int,float])
    extremophilia = Parameter(default=1.,typing=[int,float])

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
        return self._basetype(betavariate(*self._beta_coefficients()) * (upper - lower + 1)) + lower

    def validate(self):
        assert self.bitnum >= 0
        if self.lower is None: # First use case, random number in bit range
            self.lower = self.minval
            self.upper = self.maxval
        else:
            if self.lower is MAXVAL:
                self.lower = self.maxval
            elif self.lower is MINVAL:
                self.lower = self.minval
            if self.upper is None: # Second use case, specifically the value in self.lower
                self.upper = self.lower
            else: # Third use case, value between self.lower and self.upper
                if self.upper is MAXVAL:
                    self.upper = self.maxval
                elif self.upper is MINVAL:
                    self.upper = self.minval

        self.validate_bounds()

    @property
    def minval(self):
        raise NotImplementedError()

    @property
    def maxval(self):
        raise NotImplementedError()

    def validate_bounds(self):
        raise NotImplementedError()

    def match(self, dataobj):
        # TODO: this call to validate() may introduce unnecessary overhead.
        self.validate()
        ret = Match(dataobj)
        if dataobj.length() < self.bitnum:
            return ret
        match_int = int(dataobj[:self.bitnum].to01(),2)
        if match_int >= self.lower and match_int <= self.upper:
            ret.length = self.bitnum
        return ret

@BaseClass
class IntegerAbstract(Number):
    pass

# Usage:
#
# UInt(N) - random N-bit number
# UInt(N,V) - Specifically the number V represented in N bits
# UInt(N,V1,V2) - An N-bit number between V1 and V2
#
# Any value of V, V1, or V2 can also be MAXVAL, which will always take the value 2**N-1.
#
class UInt(IntegerAbstract):
    _basetype = int

    def validate_bounds(self):
        if not (type(self.lower) == type(self.upper) == int):
            raise Exception("The lower and upper bounds must either be ints, or LazyClass objects that solidify to int values.")
        if not self.lower <= self.upper:
            raise Exception("The lower bound must be smaller than the upper bound.")
        if not self.lower >= 0:
            raise Exception("The lower bound of a UInt object must be positive. To represent negative numbers, use SInt.")
        if not 2 ** self.bitnum > self.upper:
            raise Exception("Unable to reperesent the number {} with {} bits.".format(self.upper,self.bitnum))

    minval = 0

    _maxval = None
    @property
    def maxval(self):
        if self._maxval is None:
            self._maxval = 2 ** self.bitnum - 1
        return self._maxval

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
    b = Parameter(typing=[bytes,bytearray])

    def match(self,dataobj):
        ret = Match(dataobj)
        if dataobj.length()//8 < len(self.b):
            return ret
        match = dataobj[:len(self.b)*8]
        match_bytes = match.tobytes()
        if match_bytes == bytes(self.b):
            ret.length = match.length()
        return ret

    def new_value(self):
        if not isinstance(self.b,bytes):
            if not isinstance(self.b,bytearray):
                raise Exception("Bytes object requires either a bytes or a bytearray object.")
            self.b = bytes(self.b)

        if self.config.BYTES_STRICTNESS == 1.0:
            return self.b
        b = bytearray(self.b)
        # indices = np.arange(len(b))
        # np.random.shuffle(indices)
        # newvals = np.random.randint(0,256,int(len(b)*(-(self.config.BYTES_STRICTNESS-1))/2))
        # for i in range(len(newvals)):
        for index in ModificationIndices(len(b),self.config.BYTES_STRICTNESS):
            b[index] = np.random.randint(0,256)
        return bytes(b)

class String(Bytes,inherit_parameters = False):

    s = Parameter() # type : flexible, can be str, or anything that can be cast to bytes

    input_encoding = Parameter(default="ascii",typing=[str])

    def new_value(self):
        if self.config.STRING_STRICTNESS == 1.0:
            if isinstance(self.s,str):
                self.b = self.s.encode(self.config.STRING_OUTPUT_ENCODING)
            else:
                self.b = bytes(self.s)
            return super().new_value()
        s = self.s if isinstance(self.s,str) else self.s.decode(self.input_encoding)
        b = [bytes(c,self.input_encoding) for c in s]
        indices = ModificationIndices(len(b),self.config.STRING_STRICTNESS)
        for i in range(len(indices)):
            op = self.config.STRING_OPERATIONS
            index = indices[i]
            if op == "swap_unicode_confusables":
                cp = ord(s[index])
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
                fmt = self.config.UNICODE_ENCODING_STYLE
                if fmt is None:
                    cp = code_point.encode('utf-8').decode('unicode_escape')
                else:
                    cp = fmt.format(code_point[2:4], code_point[4:6])
                b[index] = bytes(cp,self.config.STRING_OUTPUT_ENCODING)
            elif op == "insert_zerowidth_unicode":
                #index = np.random.choice(np.arange(len(b)))
                code_point = "\\u{}".format(np.random.choice(ZERO_WIDTH))
                fmt = self.config.UNICODE_ENCODING_STYLE
                if fmt is None:
                    cp = code_point.encode('utf-8').decode('unicode_escape')
                else:
                    cp = fmt.format(code_point[2:4],code_point[4:6])
                b.insert(index,bytes(cp,self.config.STRING_OUTPUT_ENCODING))
            elif op == "insert_json_escape_chars":
                #index = np.random.choice(np.arange(len(b)))
                json_escape_char = self.config.STRING_JSON_ESCAPE_CHARS
                b.insert(index,bytes(json_escape_char,self.config.STRING_OUTPUT_ENCODING))
            elif op == "urlencode_randomly":
                byteint = ord(b[index])
                byte = "{:0>4}".format(hex(byteint)[2:])
                if byteint > 127:
                    encoding = self.config.UNICODE_ENCODING_STYLE
                    if encoding is None:
                        encoding = "%u{}{}"
                    urlencoded = encoding.format(byte[:2],byte[2:])
                else:
                    urlencoded = "%{}".format(byte[2:])
                b[index] = bytes(urlencoded,self.input_encoding)


        self.b = b''.join(b)
        return super().new_value()

class _EscapedString(String):
    def filter_rule(self,charord):
        raise NotImplemented
    def escape(self,charord):
        raise NotImplemented
    def new_value(self):
        original = super().new_value()

        valid_escape_indices = []
        invalid_escape_indices = []
        for i,c in enumerate(original):
            if self.filter_rule(c):
                valid_escape_indices.append(i)
            else:
                invalid_escape_indices.append(i)

        shuffled_valid_indices = [
            valid_escape_indices[index] for index in ModificationIndices(
                len(valid_escape_indices),
                -self.config.ESCAPEDSTRING_STRICTNESS
            )
        ]
        shuffled_invalid_indices = [
            invalid_escape_indices[index] for index in ModificationIndices(
                len(invalid_escape_indices),
                self.config.ESCAPEDSTRING_STRICTNESS
            )
        ]

        ret = []
        all_escape_indices = set(shuffled_valid_indices+shuffled_invalid_indices)
        for index in range(len(original)):
            if index in all_escape_indices:
                ret.append(self.escape(original[index]))
            else:
                ret.append(bytes(chr(original[index]),self.config.STRING_OUTPUT_ENCODING))
        self.s = b''.join(ret)
        return super().new_value()

class JsonEncodedString(_EscapedString):
    escaped_chars = {
        0x22 : b"\\\"",
        0x5c : b"\\\\",
        0x2f : b"\\/",
        0x08 : b"\\b",
        0x0c : b"\\f",
        0x0a : b"\\n",
        0x0d : b"\\r",
        0x09 : b"\\t"
    }
    def filter_rule(self,charord):
        return charord in self.escaped_chars

    def escape(self,charord):
        if charord in self.escaped_chars:
            return self.escaped_chars[charord]
        return bytes(charord,self.config.STRING_OUTPUT_ENCODING)

# https://tools.ietf.org/html/rfc3986#page-12
class UrlEncodedString(_EscapedString):
    nums = {ord(c) for c in "0123456789"}
    uppers = {c for c in range(0x41,0x5b)}
    lowers = {c for c in range(0x61,0x7b)}
    unreserved = nums | uppers | lowers | {ord('-'),ord('.'),ord('_'),ord('~')}

    def filter_rule(self,charord):
        return charord not in self.unreserved
    def escape(self,charord):
        charhex = "{:0>4}".format(hex(charord)[2:])
        if charord<128:
            return bytes("%{}".format(charhex[2:]),'ascii')
        return bytes("%{}%{}".format(charhex[:2],charhex[2:]),'ascii')

class _RandomString(String,inherit_parameters = False):
    charset = NotImplemented

    length = Parameter(typing=[int,STARtype,PLUStype,QMARKtype])

    def match(self,dataobj):
        ret = Match(dataobj)
        if dataobj.length()//8 < self.length:
            return ret
        for i in range(self.length):
            if chr(int(dataobj.get_byte(i),2)) not in self.charset:
                break
        else:
            ret.length = self.length*8
            return ret
        return ret

    @property
    def new_value(self):
        self.input_encoding = "ascii"
        length = self.length
        length_strictness = self.config.RANDOMSTRING_LENGTH_STRICTNESS
        if length_strictness < 1.0:
            maxlength = self.config.RANDOMSTRING_MAXLENGTH_MULTIPLIER*length
            bitnum = 0
            while 2**bitnum <= maxlength:
                bitnum += 1
            with self.config.set("INTEGER_STRICTNESS",length_strictness):
                length = UInt(bitnum,length).value
        charset = self.charset#{k:v for k,v in self.charset.items() if k != self.terminator}
        chars = list(charset.keys())
        weights = np.array(list(charset.values()))
        weights /= sum(weights)
        self.s = b''.join(
            [bytes(cp,self.config.STRING_OUTPUT_ENCODING)
             for cp in np.random.choice(chars,length,p=weights)]
        )
        return super().new_value()

class RandomAscii(_RandomString):
    charset = {chr(i):1. for i in range(1,128)}

class RandomAsciiWhitespace(RandomAscii):
    charset = {
        chr(0x20) : 1.0,
        chr(0x09) : 1.0,
        chr(0x0a) : 1.0,
        chr(0x0d) : 1.0
    }

class RandomPrintableAscii(RandomAscii):
    charset = {chr(i):1. for i in range(0x20,0x7d)}

class RandomUrlChars(_RandomString):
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
    choices = Parameter(default=[])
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

