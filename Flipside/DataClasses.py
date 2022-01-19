from Flipside.LazyClass import *
from Flipside.LazyClass import _None
from Flipside.Exceptions import EmptyNodeError
from random import betavariate
import numpy as np
import struct
from Flipside.Config import Config
from Flipside.UnicodeSubstitutions import *
from Flipside.Stats import *
from Flipside.Syntax import *


# TODO: make Number documentation with visuals for strict, lean, etc (also tests)
class Number(DataClass, baseclass=True):
    _basetype = NotImplemented

    bitnum = Parameter(
        typing=[int],
        value_affects=["length"]
    )
    lower = Parameter(
        default=None,
        value_affects=["value"],
        typing=[int,type(None),MAXVALtype,MINVALtype]
    )
    upper = Parameter(
        default=None,
        value_affects=["value"],
        typing=[int,type(None),MAXVALtype,MINVALtype]
    )
    endianness = ConfigParameter(
        default=Config.get("ENDIANNESS"),
        value_affects=["value"],
        typing=[str]
    )
    NUMBER_LEAN = ConfigParameter(
        default=Config.get("NUMBER_LEAN"),
        value_affects=["value"],
        typing=[int,float]
    )
    NUMBER_EXTREMOPHILIA = ConfigParameter(
        default=Config.get("NUMBER_EXTREMOPHILIA"),
        value_affects=["value"],
        typing=[int,float]
    )

    def bitlength(self):
        return self.bitnum

    def is_numeric(self):
        return True

    def _beta_coefficients(self):
        a = b = 1. - np.arctan(self.NUMBER_EXTREMOPHILIA * (np.pi / 2)) / (np.pi / 2)
        if self.NUMBER_LEAN > 0:
            a += abs(self.NUMBER_LEAN)
        else:
            b += abs(self.NUMBER_LEAN)
        return (a, b)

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

class IntegerAbstract(Number, baseclass=True):

    INTEGER_STRICTNESS = StrictnessConfigParameter(Config.get("INTEGER_STRICTNESS"))

    def _randint(self, lower, upper):
        # random.betavariate returns a float value between 0 and 1.

        # If self._basetype is int-based, we want to scale this to a value between
        # lower-0.5 and upper+0.5, and round to the nearest int.
        if issubclass(self._basetype, int):
            return self._basetype(np.round(betavariate(*self._beta_coefficients()) * (upper - lower + 1) + lower - 0.5))

        # Otherwise, we have a float-type value, so we can scale the random.betavariate
        # output directly between lower and upper.
        return self._basetype(betavariate(*self._beta_coefficients()) * (upper - lower) + lower)

    def new_value(self):
        self.validate()
        bitnum = self.bitnum
        lower = self.lower
        upper = self.upper
        if self._match is not _None:
            lower = upper = self._match
        strict = self.INTEGER_STRICTNESS
        if strict == 1.0:
            if lower == upper:
                return lower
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

    def do_match(self, dataobj, strict=True):
        # TODO: this call to validate() may introduce unnecessary overhead.
        self.validate()
        if dataobj.bitlength() < self.bitnum:
            return None
        match_int = int.from_bytes(dataobj[:self.bitnum].tobytes(), byteorder=self.endianness)
        lower = self.lower
        upper = self.upper
        if self._match is not _None:
            lower = upper = self._match
        if strict:
            if match_int >= lower and match_int <= upper:
                return (match_int,self.bitnum)
        else:
            #self.lower = self.upper = match_int
            return (match_int,self.bitnum)
        return None

# Usage:
#
# UInt(N) - random N-bit number
# UInt(N,V) - Specifically the number V represented in N bits
# UInt(N,V1,V2) - An N-bit number between V1 and V2
#
# Any value of V, V1, or V2 can also be MAXVAL, which will always take the value 2**N-1.
#
class UInt(IntegerAbstract, evaluate=True):
    _basetype = int

    def validate_bounds(self):
        if not (type(self.lower) == type(self.upper) == int):
            raise Exception("The lower and upper bounds must either be ints, or LazyClass objects that solidify to int values.")
        if not self.lower <= self.upper:
            raise Exception("The lower bound must be smaller than or equal to the upper bound.")
        if not self.lower >= 0:
            raise Exception("The lower bound of a UInt object must be positive. To represent negative numbers, use SInt.")
        if not 2 ** self.bitnum > self.upper:
            raise Exception("Unable to reperesent the number {} in an unsigned integer with {} bits.".format(self.upper,self.bitnum))

    minval = 0

    _maxval = None
    @property
    def maxval(self):
        if self._maxval is None:
            self._maxval = 2 ** self.bitnum - 1
        return self._maxval

# Usage:
#
# SInt(N) - random N-bit number
# SInt(N,V) - Specifically the number V represented in N bits
# SInt(N,V1,V2) - An N-bit number between V1 and V2
#
# Any value of V, V1, or V2 can also be MINVAL or MAXVAL, which will always take the value 2**N-1.
#
class SInt(IntegerAbstract, evaluate=True):
    _basetype = int

    def validate_bounds(self):
        if not (type(self.lower) == type(self.upper) == int):
            raise Exception("The lower and upper bounds must either be ints, or LazyClass objects that solidify to int values.")
        if not self.lower <= self.upper:
            raise Exception("The lower bound must be smaller than or equal to the upper bound.")
        if not 2 ** (self.bitnum-1) > self.upper:
            raise Exception("Unable to reperesent the number {} in a signed integer with {} bits.".format(self.upper,self.bitnum))
        if not -(2 ** (self.bitnum-1)) <= self.lower:
            raise Exception("Unable to reperesent the number {} in a signed integer with {} bits.".format(self.lower,self.bitnum))

    _minval = None
    @property
    def minval(self):
        if self._minval is None:
            self._minval = -(2 ** (self.bitnum-1))
        return self._minval

    _maxval = None
    @property
    def maxval(self):
        if self._maxval is None:
            self._maxval = 2 ** (self.bitnum-1) - 1
        return self._maxval

class Bytes(DataClass, baseclass=True, evaluate=True):
    b = Parameter(
        typing=[bytes,bytearray]
    )
    BYTES_STRICTNESS = StrictnessConfigParameter(Config.get("BYTES_STRICTNESS"))
    BYTES_OPERATIONS = MangleControllerConfigParameter(
        default = {
            "modify_randomly" : 1.0
        }
    )

    mangled_bytearray = InstanceVariable(typing=[bytearray])

    # for parsing, use matched value if any
    def do_match(self,dataobj, strict=True):
        if dataobj.bitlength()//8 < len(self.b):
            return None
        match = dataobj[:len(self.b)*8]
        match_bytes = match.tobytes()
        if strict:
            if match_bytes == bytes(self.b):
                return (match_bytes,match.bitlength())
        else:
            #self.b = match_bytes
            return (match_bytes, match.bitlength())
        return None

    def bitlength(self):
        if isinstance(self._b,LazyClass):
            return self._b.length
        return len(self.b)*8

    def is_numeric(self):
        return False

    # for generation, use matched value if any
    def new_value(self):
        if self.solidified["value"]:
            pass
        return self.b

    @MangleHandler("BYTES_OPERATIONS")
    def modify_randomly(self):
        b = bytearray(self.b)
        for index in ModificationIndices(len(b),self.BYTES_STRICTNESS):
            b[index] = np.random.randint(0,256)
        # import traceback
        # if not hasattr(self, "num_calls"):
        #     self.num_calls = 1
        #     print("111111111111111111111111")
        #     # print(traceback.print_stack())
        #     # print("111111111111111111111111")
        # else:
        #     self.num_calls = 1
        #     print("222222222222222222222222")
        # #     print(traceback.print_stack())
        # #     print("222222222222222222222222")
        # # print(f"in Bytes.modify_randomly, modifying self.b from {self.b} to {bytes(b)}")

        #self.b = bytes(b)
        return bytes(b)

class String(Bytes, inherit_parameters=False, evaluate=True):

    # The only constraint is that it must be possible to cast the input to a string.
    s = Parameter(
        validation_callback=lambda s: str(s) is not None
    )

    mangled_string = InstanceVariable(typing=[str])

    STRING_STRICTNESS = StrictnessConfigParameter(Config.get("STRING_STRICTNESS"))

    STRING_INPUT_ENCODING = ConfigParameter(
        default=Config.get("STRING_INPUT_ENCODING"),
        typing=[str]
        # todo: add a validation callback for all acceptable input encodings
    )

    STRING_OUTPUT_ENCODING = ConfigParameter(
        default=Config.get("STRING_OUTPUT_ENCODING"),
        typing=[str]
        # todo: add a validation callback for all acceptable input encodings
    )

    STRING_OPERATIONS = MangleControllerConfigParameter(
        default = {
            "swap_unicode_confusables" : 1.0,
            "insert_zerowidth_unicode" : 1.0,
            "insert_json_escape_chars" : 1.0,
            "remove_randomly" : 1.0,
            "urlencode_randomly" : 1.0
            # "insert_invalid_unicode" : 1.0 # todo
        }
    )

    UNICODE_ENCODING_STYLE = MangleControllerConfigParameter(
        default = {
            None : 1.0,       # Encode code point into output encoding
            "U+{}{}" : 1.0,   # JavaScript
            "\\u{}{}" : 1.0,  # Python
            "%u{}%u{}" : 1.0, # URL (deprecated)
            "%u{}{}" : 1.0    # IIS
        }
    )

    STRING_JSON_ESCAPE_CHARS = ConfigParameter(
        default = [
            "\\b", "\\f", "\\n", "\\r", "\\t", "\\\"", "\\\\"
        ],
        typing=[list,dict]
    )

    # todo: cache this result for optimization
    def convert_to_bytes(self):
        if isinstance(self.s,str):
            b = self.s.encode(self.STRING_OUTPUT_ENCODING)
        else:
            b = bytes(self.s)
        return b

    def _get_bytelist_and_mod_indices(self):
        b = [bytes(c, self.STRING_INPUT_ENCODING) for c in self.s]
        indices = ModificationIndices(len(b), self.STRING_STRICTNESS)
        return (b,indices)

    # todo: add a validation step to LazyClass that ensures that, even if inherit_parameters=False,
    #       the user cannot define Parameters with names that conflict with any of the base classes
    def typecast_to_super(self):
        self.b = self.mangled_bytes

    def new_value(self):
        # todo: look into creating a per-class initialization function
        self.mangled_string = self.s
        mangled_bytes = self.convert_to_bytes()
        self.mangled_bytes = mangled_bytes
        return mangled_bytes

    def bitlength(self):
        if isinstance(self._s,LazyClass):
            return self._s.length
        return len(self.s)

    @MangleHandler("STRING_OPERATIONS")
    def swap_unicode_confusables(self):
        s = self.s
        b, indices = self._get_bytelist_and_mod_indices()
        for i, index in enumerate(indices):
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
            fmt = Choose(self.UNICODE_ENCODING_STYLE)
            if fmt is None:
                cp = code_point.encode('utf-8').decode('unicode_escape')
            else:
                cp = fmt.format(code_point[2:4], code_point[4:6])
            b[index] = bytes(cp, self.STRING_OUTPUT_ENCODING)
        return b"".join(b)

    @MangleHandler("STRING_OPERATIONS")
    def insert_zerowidth_unicode(self):
        b, indices = self._get_bytelist_and_mod_indices()
        for i, index in enumerate(indices):
            # index = np.random.choice(np.arange(len(b)))
            code_point = "\\u{}".format(np.random.choice(ZERO_WIDTH))
            fmt = Choose(self.UNICODE_ENCODING_STYLE)
            if fmt is None:
                cp = code_point.encode('utf-8').decode('unicode_escape')
            else:
                cp = fmt.format(code_point[2:4], code_point[4:6])
            b.insert(index, bytes(cp, self.STRING_OUTPUT_ENCODING))
        return b"".join(b)

    @MangleHandler("STRING_OPERATIONS")
    def insert_json_escape_chars(self):
        b, indices = self._get_bytelist_and_mod_indices()
        for i, index in enumerate(indices):
            json_escape_char = Choose(self.STRING_JSON_ESCAPE_CHARS)
            b.insert(index,bytes(json_escape_char,self.STRING_OUTPUT_ENCODING))
        return b"".join(b)

    @MangleHandler("STRING_OPERATIONS")
    def urlencode_randomly(self):
        b, indices = self._get_bytelist_and_mod_indices()
        for i, index in enumerate(indices):
            byteint = ord(b[index])
            byte = "{:0>4}".format(hex(byteint)[2:])
            if byteint > 127:
                encoding = Choose(self.UNICODE_ENCODING_STYLE)
                if encoding is None:
                    encoding = "%u{}{}"
                urlencoded = encoding.format(byte[:2],byte[2:])
            else:
                urlencoded = "%{}".format(byte[2:])
            b[index] = bytes(urlencoded,self.STRING_INPUT_ENCODING)
        return b"".join(b)

class _EscapedString(String):

    ESCAPEDSTRING_STRICTNESS = StrictnessConfigParameter(Config.get("ESCAPEDSTRING_STRICTNESS"))

    _ESCAPE_CONTROLLER = MangleControllerConfigParameter(default={"escape_characters":1.0})

    # Given a character (as a str object), return True if this is a character that should
    # be escaped according to the escaping ruleset. Otherwise return False.
    def filter_rule(self,char):
        raise NotImplemented

    # given a character (as a str object), return the escaped version of this character
    # (as a str object).
    def escape(self,char):
        raise NotImplemented

    def typecast_to_super(self):
        return

    def new_value(self):
        return self.convert_to_bytes()

    @MangleHandler("_ESCAPE_CONTROLLER")
    def escape_characters(self):
        original = self.s

        # enumerate all indices into the original string that need to be escaped, versus
        # those that should not be escaped. For instance, if we are doing JSON escaping,
        # the \ character should be escaped to be \\.
        valid_escape_indices = []
        invalid_escape_indices = []
        for i,c in enumerate(original):
            if self.filter_rule(c):
                valid_escape_indices.append(i)
            else:
                invalid_escape_indices.append(i)

        # Choose which indices to escape. We pass in the negative of the ESCAPEDSTRING_
        # STRICTNESS, because if the strictness is 1, we want to escape all of the
        # valid-indexed characters, while if it's -1, we want to escape only the invalid
        # (should-not-be-escaped) characters.
        shuffled_valid_indices = [
            valid_escape_indices[index] for index in ModificationIndices(
                len(valid_escape_indices),
                -self.ESCAPEDSTRING_STRICTNESS
            )
        ]

        # Similarly, we pass the positive value of the ESCAPEDSTRING_STRICTNESS here
        # because we want to escape none of the invalid (should-not-be-escaped) characters
        # if the strictness is 1, and escape all of them if the strictness is -1.
        shuffled_invalid_indices = [
            invalid_escape_indices[index] for index in ModificationIndices(
                len(invalid_escape_indices),
                self.ESCAPEDSTRING_STRICTNESS
            )
        ]

        ret = list(original)
        all_escape_indices = set(shuffled_valid_indices + shuffled_invalid_indices)
        for index in all_escape_indices:
            ret[index] = self.escape(ret[index])
        return "".join(ret).encode(self.STRING_OUTPUT_ENCODING)

class JsonEncodedString(_EscapedString, evaluate=True):
    # todo: go through the JSON spec and enumerate this more thoroughly, including
    #       what to do with e.g. the null byte or invalid Unicode characters
    escaped_chars = {
        "\"" : "\\\"",
        "\\" : "\\\\",
        "/" : "\\/",
        "\b" : "\\b",
        "\f" : "\\f",
        "\n" : "\\n",
        "\r" : "\\r",
        "\t" : "\\t"
    }

    def filter_rule(self,char):
        return char in self.escaped_chars

    def escape(self,char):
        if char in self.escaped_chars:
            return self.escaped_chars[char]
        return "\\{}".format(char)

    def do_match(self,dataobj, strict=True):
        datastr = dataobj.tobytes().decode(self.STRING_INPUT_ENCODING)
        i = 0
        while i < len(datastr):
            c = datastr[i]
            if c == "\x00":
                break
            if c == "\\":
                if datastr[i:i+2] not in self.escaped_chars.values():
                    break
                i += 1
            elif c in self.escaped_chars:
                break
            i += 1

        if i > len(datastr): # the string ended with a "\\" character
            i = len(datastr)-1
        retlen = len(datastr[:i].encode(self.STRING_INPUT_ENCODING))
        return (dataobj[:len(retlen)],len(retlen))


# https://tools.ietf.org/html/rfc3986#page-12
class UrlEncodedString(_EscapedString, evaluate=True):
    nums = set("0123456789")
    uppers = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    lowers = set("abcdefghijklmnopqrstuvwxyz")
    unreserved = nums | uppers | lowers | {'-','.','_','~'}

    URLENCODING_CHARACTER_SET = ConfigParameter(
        default = Config.get("URLENCODING_CHARACTER_SET"),
        typing = [str]
        # todo: incorporate validity callback that ensures that the specified encoding is valid
    )

    def filter_rule(self,char):
        return char not in self.unreserved

    def escape(self,char):
        charbytes = char.encode(self.URLENCODING_CHARACTER_SET)
        charhex = ["{:0>2}".format(hex(b)[2:]) for b in charbytes]
        return "".join(["%{}".format(ch) for ch in charhex])

    def do_match(self,dataobj, strict=True):
        datastr = dataobj.tobytes().decode(self.STRING_INPUT_ENCODING)
        i = 0
        while i < len(datastr):
            c = datastr[i]
            if c == "\x00":
                break
            if c == "%":
                try:
                    int(datastr[i+1:i+3],16)
                except:
                    break
                i += 2
            elif c in self.unreserved:
                break
            i += 1

        if i > len(datastr): # the string ended with a "%" character without two characters after it
            i -= 3
        if i < 0:
            i = 0
        retlen = len(datastr[:i].encode(self.STRING_INPUT_ENCODING))
        return (dataobj[:len(retlen)],len(retlen))

#
# class _RandomString(String, inherit_parameters=False):
#     charset = NotImplemented
#
#     num_chars = Parameter(
#         typing=[int,STARtype,PLUStype,QMARKtype]
#     )
#
#     RANDOMSTRING_LENGTH_STRICTNESS = StrictnessConfigParameter(Config.get("RANDOMSTRING_LENGTH_STRICTNESS"))
#
#     RANDOMSTRING_MAXLENGTH_MULTIPLIER = ConfigParameter(
#         default = 2,
#         typing = [int,float],
#         validation_callback = lambda multiplier: multiplier >= 1
#     )
#
#     _RANDOMSTRING_CONTROLLER = MangleControllerConfigParameter(default={"mangle_length":1.0})
#
#
#     def bitlength(self):
#         # todo: make this relative to the input and output encoding values
#         return self.num_chars * 8
#
#     def do_match(self,dataobj, strict=True):
#         # todo: make this relative to the input and output encoding values
#         if dataobj.bitlength()//8 < self.num_chars:
#             return None
#         for i in range(self.length//8):
#             if chr(int(dataobj.get_byte(i),2)) not in self.charset:
#                 break
#         else:
#             bitlength = self.num_chars*8
#             return (dataobj[:bitlength].tobytes(),bitlength)
#         return None
#
#     def _give_n_random_chars(self, n):
#         chars = np.array(list(self.charset.keys()))
#         weights = np.array(list(self.charset.values()))
#         weights /= sum(weights)
#         return ''.join([c for c in np.random.choice(chars,n,p=weights)])
#
#     def typecast_to_super(self):
#         self.s = self.randomstr
#
#     def new_value(self):
#         self.randomstr = self._give_n_random_chars(self.num_chars)
#         return self.randomstr.encode(self.STRING_OUTPUT_ENCODING)
#
#     @MangleHandler("_RANDOMSTRING_CONTROLLER")
#     def mangle_length(self):
#         if np.random.randint(0,2): # shrink the random string potentially down to 0 length
#             remove_indices = ModificationIndices(
#                 self.num_chars,
#                 self.RANDOMSTRING_LENGTH_STRICTNESS
#             )
#             s = {i:self.randomstr[i] for i in range(len(self.randomstr))}
#             for i in remove_indices:
#                 del s[i]
#             self.randomstr = "".join([s[k] for k in sorted(s.keys())])
#             return self.randomstr.encode(self.STRING_OUTPUT_ENCODING)
#         else: # grow the random string potentially up to RANDOMSTRING_MAXLENGTH_MULTIPLIER*num_chars length
#             grow_amount = ModificationCount(
#                 (self.RANDOMSTRING_MAXLENGTH_MULTIPLIER-1)*self.num_chars,
#                 self.RANDOMSTRING_LENGTH_STRICTNESS
#             )
#             self.randomstr = self.randomstr + self._give_n_random_chars(grow_amount)
#             return self.randomstr.encode(self.STRING_OUTPUT_ENCODING)

class _RandomBytes(Bytes, inherit_parameters=False, evaluate=True):

    num_bytes = Parameter(
        typing=[int,STARtype,PLUStype,QMARKtype]
    )

    RANDOMBYTES_LENGTH_STRICTNESS = StrictnessConfigParameter(Config.get("RANDOMBYTES_LENGTH_STRICTNESS"))

    RANDOMBYTES_MAXLENGTH_MULTIPLIER = ConfigParameter(
        default = 2,
        typing = [int,float],
        validation_callback = lambda multiplier: multiplier >= 1
    )

    _RANDOMBYTES_CONTROLLER = MangleControllerConfigParameter(default={"mangle_length":1.0})

    def bitlength(self):
        return self.num_bytes * 8

    def do_match(self,dataobj, strict=True):
        if dataobj.bitlength()//8 < self.num_bytes:
            return None
        bitlength = self.bitlength()
        return (dataobj[:bitlength].tobytes(),bitlength)

    def _give_n_random_bytes(self, n):
        bts = np.array(list(range(256)))
        weights = np.array([1.]*256)/256.
        ret = b''.join([bytes([c]) for c in np.random.choice(bts,n,p=weights)])
        return ret

    def typecast_to_super(self):
        self.b = self._value

    def new_value(self):
        out = self._give_n_random_bytes(self.num_bytes)
        self.randombts = out
        return out

    @MangleHandler("_RANDOMBYTES_CONTROLLER")
    def mangle_length(self):
        if np.random.randint(0,2): # shrink the random byte array potentially down to 0 length
            remove_indices = ModificationIndices(
                self.num_bytes,
                self.RANDOMBYTES_LENGTH_STRICTNESS
            )
            b = {i:self.randombts[i] for i in range(len(self.randombts))}
            for i in remove_indices:
                del b[i]
            self.randombts = b"".join([bytes([b[k]]) for k in sorted(b.keys())])
            return self.randombts
        else: # grow the random string potentially up to RANDOMBYTES_MAXLENGTH_MULTIPLIER*num_chars length
            grow_amount = ModificationCount(
                (self.RANDOMBYTES_MAXLENGTH_MULTIPLIER-1)*self.num_bytes,
                self.RANDOMBYTES_LENGTH_STRICTNESS
            )
            self.randombts = self.randombts + self._give_n_random_bytes(grow_amount)
            return self.randombts

class RandomBytes(_RandomBytes):
    pass

# class RandomAscii(_RandomString, evaluate=True):
#     charset = {c:1. for c in bytes(list(range(1,128))).decode('ascii')}
#
# class RandomAsciiWhitespace(_RandomString, evaluate=True):
#     charset = {c:1. for c in bytes([0x20, 0x09, 0x0a, 0x0d]).decode('ascii')}
#
# class RandomPrintableAscii(_RandomString, evaluate=True):
#     charset = {c:1. for c in bytes([0x20,0x7d]).decode('ascii')}
#
# class RandomUrlChars(_RandomString, evaluate=True):
#     # From RFC 3986 section 2
#     gen_delims = {c:1. for c in ":/?#[]@"}
#     sub_delims = {c:1. for c in "!$&'()*+,;="}
#     nums = {c:3. for c in "0123456789"}
#     uppers = {c:3. for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}
#     lowers = {c:3. for c in "abcdefghijklmnopqrstuvwxyz"}
#     charset = {**gen_delims,**sub_delims,**nums,**uppers,**lowers}

class Empty(DataClass, baseclass=True):
    def new_value(self):
        raise EmptyNodeError()
    def bitlength(self):
        raise EmptyNodeError()

class Enum(LazyWrapper):
    choices = Parameter(default=[])
    weights = Parameter(default=None)
    _choice = None
    def choose(self):
        self._choice = Choose(self.choices, self.weights)
    def new_value(self):
        if self._choice is None:
            self.choose()
        return self._choice
    def bitlength(self):
        if self._choice is None:
            self.choose()
        # todo: this will error if the Enum is not between LazyClass objects
        return self._choice.bitlength

def Maybe(one_in_x):
    if Config.INNOVATION_STRICTNESS == 1.0:
        return False
    return not int(random()*(-one_in_x/(Config.INNOVATION_STRICTNESS-1)))

def RepeatAboutNTimes(n):
    if Config.INNOVATION_STRICTNESS == 1.0:
        return False
    n *= -(Config.INNOVATION_STRICTNESS-1)
    return bool(int(random()*(n+1)))

# def Len(thing):
#     return Op(thing,"__len__")

class Len(LazyWrapper):
    target = Parameter(value_affects=["value"],typing=[LazyClass])
    def new_value(self):
        return self._target.length

# class Conditional(LazyWrapper):
#     pass
#
# class If(Conditional):
#     condition = Parameter(value_affects=["length","value"],)
#
#     # This should either be DataClass or Region typed. But, I can't specify Region in the
#     # typing schema because I can't import from the DataClass.Region namespace. This should
#     # be addressed by allowing arbitrary functions in the typing schema
#     thenclause = Parameter(value_affects=["length","value"],)
#     elseclause = Parameter(default=None,value_affects=["length","value"],)
#
#     def new_value(self):
#         if self.condition:
#             return self.thenclause
#         else:
#             if self.elseclause is not None:
#                 return self.elseclause
#             return b''
#
#     def bitlength(self):
#         if self.condition:
#             return self._thenclause.length
#         if self._elseclause is not None:
#             return self._elseclause.length
#         return 0

# class Switch(DataClass):
#     input = Parameter(value_affects_length=True)
#
#     cases = Parameter()














