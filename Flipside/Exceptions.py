
class UnresolvedDependencyError(Exception):
    pass

class CyclicalDependencyError(Exception):
    pass

class SolidificationError(Exception):
    pass