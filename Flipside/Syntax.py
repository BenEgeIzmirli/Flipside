# This file contains syntax elements that can be passed as arguments to certain
# DataClass objects. For instance, instead of specifying SInt(8,-(2**7),0)
# (indicating a signed 8-bit integer with a value of 0 or less), one can instead
# specify SInt(8,MINVAL,0).

# todo: In the future, these syntax elements will also be supported more generally,
#   so that specifications such as UInt(8)*STAR (indicating 0 or more 8-bit unsigned
#   integers) will be allowed. This will go towards supporting a more generic
#   parsing and generation functionality.

# This is a more concise way of doing the following to define syntax classes:
#     class MAXVALtype(type):
#         @classmethod
#         def __repr__(mcs):
#             return mcs.__name__
#         @classmethod
#         def __str__(mcs):
#             return mcs.__name__
#     class MAXVAL(metaclass=MAXVALtype):
#         def __repr__(self):
#             return self.__name__
#         def __str__(self):
#             return self.__name__
def make_syntax_classes(name):
    namefunc = lambda self: self.__name__
    attrs = {"__str__":namefunc,"__repr__":namefunc}
    metacls = type(name+"type",(type,),attrs)
    cls = metacls(name,(),attrs)
    return (cls,metacls)


MAXVAL,MAXVALtype = make_syntax_classes("MAXVAL")
MINVAL,MINVALtype = make_syntax_classes("MINVAL")
STAR,STARtype = make_syntax_classes("STAR")
PLUS,PLUStype = make_syntax_classes("PLUS")
QMARK,QMARKtype = make_syntax_classes("QMARK")