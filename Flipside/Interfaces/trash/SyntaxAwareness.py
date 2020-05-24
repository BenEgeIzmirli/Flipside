from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *

__all__ = ["SyntaxAwarenessInterface"]


class SyntaxAwarenessInterface(ManagedParameterClass,globaltype=True):

    def give_parent_region(self):
        raise NotImplementedError()
    def _give_parent_region(self):
        return self.give_parent_region()
    parent_region = CachedProperty(getter=_give_parent_region)

    def __bool__(self):
