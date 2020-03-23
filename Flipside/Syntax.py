import numpy
from Flipside.Exceptions import NonterminalEnumerationException
from Flipside.Types import FlipsideType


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
#         def __init__(self,rootnode=None):
#             self.rootnode = rootnode
#         def __repr__(self):
#             return self.__name__
#         def __str__(self):
#             return self.__name__
#         def __iter__(self):
#             # iterable function definition here

iter_funcdefs = {}

def make_syntax_classes(name, iterfunc=None):
    namefunc = lambda self: self.__name__

    def initfunc(self, *args, rootnode=None, **kwargs):
        self.rootnode = rootnode
    attrs = {"__init__":initfunc,"__str__":namefunc,"__repr__":namefunc}
    if iterfunc is not None:
        attrs["__iter__"] = iterfunc
    metacls = type(name+"type",(FlipsideType,),attrs)
    cls = metacls(name,(),attrs)
    return (cls,metacls)


MAXVAL,MAXVALtype = make_syntax_classes("MAXVAL")
MINVAL,MINVALtype = make_syntax_classes("MINVAL")

def _stariter(self,avgval):
    if avgval < 0:
        raise NonterminalEnumerationException("Cannot have a negative number of iterations on this STAR element.")
    self._iterct = 0
    if self._matching_mode:
        while True:
            yield self._iterct
            self._iterct += 1
    else:
        # If the user specifies STAR(0), they don't want this field generated, but they want it to be able to be matched for.
        if avgval > 0:
            # With this technique, the mean will always be avgval.
            shape,scale = numpy.sqrt(avgval*10),numpy.sqrt(avgval/10)
            maxiter = int(numpy.random.gamma(shape,scale))
            for i in range(maxiter):
                yield i

STAR,STARtype = make_syntax_classes("STAR",_stariter)

def _plusiter(self,avgval):
    if avgval < 1:
        raise NonterminalEnumerationException("Cannot have a negative or zero number of iterations on this PLUS element.")
    self._iterct = 1
    if self._matching_mode:
        while True:
            yield self._iterct
            self._iterct += 1
    else:
        # If the user specifies PLUS(1), they only ever want this field generated once.
        if avgval == 1:
            yield 1
        else:
            # With this technique, the mean will always be avgval.
            shape,scale = numpy.sqrt((avgval-1)*10),numpy.sqrt((avgval-1)/10)
            maxiter = int(numpy.random.gamma(shape,scale)+1)
            for i in range(1,maxiter+1):
                yield i

PLUS,PLUStype = make_syntax_classes("PLUS",_plusiter)
QMARK,QMARKtype = make_syntax_classes("QMARK")

