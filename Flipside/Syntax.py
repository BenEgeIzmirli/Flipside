
# syntax_elements = [
#     "MAXVAL",
#     "MINVAL",
#     "STAR",
#     "PLUS",
#     "QMARK"
# ]
# for e in syntax_elements:
#     metaclass = type(e+"_type",(type,),{"__repr__":,"__str__":lambda self:e})


class SyntaxMeta(type):
    def __new__(mcs, name, bases=(), attrs={}):
        attrs["__repr__"] = lambda self: name
        attrs["__str__"] = lambda self: name
    @classmethod
    def __repr__(mcs):
        return mcs.__name__
    @classmethod
    def __str__(mcs):
        return mcs.__name__


MAXVALtype = type("MAXVALtype",(SyntaxMeta,),{})
MAXVAL = MAXVALtype("MAXVAL")

MINVALtype = type("MINVALtype",(SyntaxMeta,),{})
MINVAL = MINVALtype("MINVAL")

STARtype = type("STARtype",(SyntaxMeta,),{})
STAR = STARtype("STAR")

PLUStype = type("PLUStype",(SyntaxMeta,),{})
PLUS = PLUStype("PLUS")

QMARKtype = type("QMARKtype",(SyntaxMeta,),{})
QMARK = QMARKtype("QMARK")

