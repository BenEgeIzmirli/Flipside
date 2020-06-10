from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from Flipside.Interfaces.TransparentWrapper import TransparentWrapper

__all__ = [
    "StateVariableDict"
]


class StateVariable(TransparentWrapper, globaltype=True):
    history = InstanceVariable([])



class StateVariableDict(ManagedParameterClass, globaltype=True):
    def __setitem__(self, key, value):
