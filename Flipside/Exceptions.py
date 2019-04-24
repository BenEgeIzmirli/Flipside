
class UnresolvedDependencyError(Exception):
    pass

class CyclicalDependencyError(Exception):
    pass

class SolidificationError(Exception):
    pass

class EmptyNodeError(Exception):
    pass

class FailedNode(Exception):
    pass