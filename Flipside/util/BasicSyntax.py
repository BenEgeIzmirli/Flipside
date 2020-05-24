
# This file contains syntax elements that can be passed as arguments to certain
# DataClass objects. For instance, instead of specifying SInt(8,-(2**7),0)
# (indicating a signed 8-bit integer with a value of 0 or less), one can instead
# specify SInt(8,MINVAL,0).

class MAXVALtype(type):
    @classmethod
    def __repr__(mcs):
        return mcs.__name__
    @classmethod
    def __str__(mcs):
        return mcs.__name__
class MAXVAL(metaclass=MAXVALtype):
    def __repr__(self):
        return self.__name__
    def __str__(self):
        return self.__name__

class MINVALtype(type):
    @classmethod
    def __repr__(mcs):
        return mcs.__name__
    @classmethod
    def __str__(mcs):
        return mcs.__name__
class MINVAL(metaclass=MINVALtype):
    def __repr__(self):
        return self.__name__
    def __str__(self):
        return self.__name__
