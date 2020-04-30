from Flipside.ManagedParameterClass import *

class SyntaxAwarenessInterface(ManagedParameterClass,globaltype=True):

    def give_parent_region(self):
        raise NotImplementedError()
    def _give_parent_region(self):
        return self.give_parent_region()
    parent_region = CachedProperty(getter=_give_parent_region)

    def __bool__(self):
