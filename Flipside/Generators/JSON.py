from Flipside.Region import Region
from Flipside.DataClasses import *
from Flipside.Generators.URL import BaseURLClass
import re

class JSON_ws(Region):
    RANDOMSTRING_LENGTH_STRICTNESS = 0.
    RANDOMSTRING_MAXLENGTH_MULTIPLIER = 10
    def flip(self):
        if Maybe(3):
            self["ws:"] = RandomAsciiWhitespace(1)

class JSON_StructuralCharacter(Region):
    def flip(self, char):
        self["ws:"] = JSON_ws()
        self["char"] = String(char)
        self["ws:"] = JSON_ws()

class JSON_begin_array(JSON_StructuralCharacter):
    def flip(self):
        super().flip("\x5b")
class JSON_begin_object(JSON_StructuralCharacter):
    def flip(self):
        super().flip("\x7b")
class JSON_end_array(JSON_StructuralCharacter):
    def flip(self):
        super().flip("\x5d")
class JSON_end_object(JSON_StructuralCharacter):
    def flip(self):
        super().flip("\x7d")
class JSON_name_separator(JSON_StructuralCharacter):
    def flip(self):
        super().flip("\x3a")
class JSON_value_separator(JSON_StructuralCharacter):
    def flip(self):
        super().flip("\x2c")

class JSON_url(BaseURLClass):
    INNOVATION_STRICTNESS = 0.9
    STRING_STRICTNESS = 0.95
    UNICODE_ENCODING_STYLE = "\\u{}{}"

class JSON_string(Region):
    @staticmethod
    def jsonify(s):
        s = s.replace("\x22", "\\\"")
        s = s.replace("\x5c", "\\\\")
        s = s.replace("\x2f", "\\/")
        s = s.replace("\x08", "\\b")
        s = s.replace("\x0c", "\\f")
        s = s.replace("\x0a", "\\n")
        s = s.replace("\x0d", "\\r")
        s = s.replace("\x09", "\\t")
        return s

    def flip(self, s, try_URL=True):
        self["quotation-mark:"] = String("\"")
        if try_URL:
            try:
                result = urlparse(s)
                if result.scheme and result.netloc:
                    scheme = result.scheme
                    host = result.netloc.split(".")
                    path = list(filter(None, result.path.split("/") if result.path else []))
                    query = {}
                    if result.query:
                        for q in result.query.split("&"):
                            k, v = q.split("=")
                            query[k] = v
                    fragment = {}
                    if result.fragment:
                        for f in result.fragment.split("&"):
                            k, v = f.split("=")
                            query[k] = v

                    self["string"] = JSON_url(
                        scheme=scheme,
                        host=host,
                        path=path,
                        query=query,
                        fragment=fragment
                    )
                else:
                    self["string"] = String(self.jsonify(s))
            except:
                self["string"] = String(self.jsonify(s))
        else:
            self["string"] = String(self.jsonify(s))
        self["quotation-mark:"] = String("\"")

class JSON_value(Region):
    isnumeric = re.compile("^(-?[0-9]+(?:.[0-9]+)?(?:[eE][-+]?[0-9]+)?)$")
    isfloat = re.compile("^-?[0-9]+(.[0-9]+)?(?:[eE][-+]?[0-9]+)?$")

    def flip(self, valueobj):
        if valueobj == False:
            self["false-value"] = String("false")
        elif valueobj == True:
            self["true-value"] = String("true")
        elif valueobj == None:
            self["null-value"] = String("null")
        elif isinstance(valueobj, dict):
            self["object-value"] = JSON_object(valueobj)
        elif isinstance(valueobj, list):
            self["array-value"] = JSON_array(valueobj)
        elif type(valueobj) in [int, float]:
            self["numeric-value"] = JSON_number(valueobj)
        elif isinstance(valueobj, str):
            #             isnumeric = JSON_value.isnumeric.match(valueobj)
            #             if isnumeric:
            #                 try:
            #                     isfloat = JSON_value.isfloat.match(valueobj)
            #                     if isfloat:
            #                         self["string-value"] = JSON_number(float(valueobj))
            #                     else:
            #                         self["string-value"] = JSON_number(int(valueobj))
            #                 except:
            #                     self["string-value"] = JSON_string(valueobj)
            #             else:
            #                 self["string-value"] = JSON_string(valueobj)
            self["string-value"] = JSON_string(valueobj)
        else:
            raise Exception("Unsure how to deal with value {} of type {}".format(valueobj, type(valueobj)))

class JSON_member(Region):
    def flip(self, name, value):
        self["quote:"] = String("\"")
        self["name"] = String(name)
        self["quote:"] = String("\"")
        self["name-separator"] = JSON_name_separator()
        self["value"] = JSON_value(value)

class JSON_array(Region):
    def flip(self, objlist):
        self["begin-array"] = JSON_begin_array()
        first = True
        for value in objlist:
            if first:
                first = False
            else:
                self["value-separator:"] = JSON_value_separator()
            self["value:"] = JSON_value(value)
        self["end-array"] = JSON_end_array()

class JSON_number(Region):
    def flip(self, number):
        # TODO: deal with this better
        self["number"] = String(str(number))

class JSON_object(Region):
    # STRING_STRICTNESS = 0.9
    # UNICODE_ENCODING_STYLE = "\\u{}{}"
    # TREE_MANGLE_STRICTNESS = 0.9
    def flip(self, objdict):
        self["begin-object"] = JSON_begin_object()
        first = True
        for name, value in objdict.items():
            if first:
                first = False
            else:
                self["value-separator:"] = JSON_value_separator()
            self["member:"] = JSON_member(name, value)
        self["end-object"] = JSON_end_object()
