
class UnresolvedDependencyError(Exception):
    pass

class CyclicalDependencyError(Exception):
    pass

class SolidificationError(Exception):
    pass

class EmptyNodeError(Exception):
    pass

class FailedNode(Exception):
    def __init__(self,*args,**kwargs):
        self.original = None
        super().__init__(*args,**kwargs)

class DataClassMixingError(Exception):
    pass

class FutureReferenceException(Exception):
    pass