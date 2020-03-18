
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

class DataClassMixingError(Exception):
    pass

class FutureReferenceException(Exception):
    pass

class TypeNameClashException(Exception):
    pass

class TypeNotFoundException(Exception):
    pass

class TypingConflictException(Exception):
    pass

class ValidationCallbackFailureException(Exception):
    pass

class ParseFailedException(Exception):
    pass

class NonterminalEnumerationException(Exception):
    pass