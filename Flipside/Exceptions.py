
from Flipside.ExceptionTree import *


@ExceptionDomain
class FlipsideExceptions(ExcTree):

    @ExceptionDomain
    class ManagedParameterClassExceptions(ExcTree):
        class InheritanceConflict(ExcTree): pass
        class InitDisallowedInMPCImplementations(ExcTree): pass
        class InitArgumentHandling(ExcTree): pass
        class MissingAdapterException(ExcTree): pass

        @ExceptionDomain
        class InstanceVariableExceptions(ExcTree):
            class ImmutableVariableModification(ExcTree): pass
            class StaticVariableOverride(ExcTree): pass
            class IllegalOverride(ExcTree): pass
            class UnrecognizedArgument(ExcTree): pass
            class UnassignedValue(ExcTree): pass
            class ValidationFailure(ExcTree):
                class TypingConflict(ExcTree): pass
                class ValidationCallbackFailure(ExcTree): pass

    @ExceptionDomain
    class LazyContainerExceptions(ExcTree):
        class OpclassResolution(ExcTree): pass
        class UnresolvedDatatype(ExcTree): pass
        class NoProxyAttrname(ExcTree): pass


ManagedParameterClassExceptions = FlipsideExceptions.ManagedParameterClassExceptions
InstanceVariableExceptions = ManagedParameterClassExceptions.InstanceVariableExceptions
LazyContainerExceptions = FlipsideExceptions.LazyContainerExceptions

@ExceptionDomain
class UnresolvedDependencyError(Exception):
    pass

@ExceptionDomain
class CyclicalDependencyError(Exception):
    pass

@ExceptionDomain
class SolidificationError(Exception):
    pass

@ExceptionDomain
class EmptyNodeError(Exception):
    pass

@ExceptionDomain
class FailedNode(Exception):
    pass

@ExceptionDomain
class DatatypeMixingError(Exception):
    pass

@ExceptionDomain
class FutureReferenceException(Exception):
    pass

@ExceptionDomain
class TypeNameClashException(Exception):
    pass

@ExceptionDomain
class TypeNotFoundException(Exception):
    pass

@ExceptionDomain
class ParseFailedException(Exception):
    pass

@ExceptionDomain
class NonterminalEnumerationException(Exception):
    pass

@ExceptionDomain
class CyclicalParsedNodeChainException(Exception):
    pass

@ExceptionDomain
class BacktrackException(Exception):
    pass

@ExceptionDomain
class UningestedValueInParsingModeException(Exception):
    def __init__(self, *args, **kwargs):
        self.failedobject = None
        super().__init__(*args, **kwargs)

@ExceptionDomain
class UnintegratedLazyParameterInParsingModeException(Exception):
    pass

@ExceptionDomain
class IngestionFailedException(Exception):
    pass

@ExceptionDomain
class UnsupportedSyntaxForParsingModeException(Exception):
    pass

@ExceptionDomain
class NodeValueReassignmentInParsingModeException(Exception):
    pass

@ExceptionDomain
class DependencyResolutionException(Exception):
    pass

@ExceptionDomain
class ArgumentCountException(Exception):
    pass

@ExceptionDomain
class StaticTypingException(Exception):
    pass

@ExceptionDomain
class NonGenerationModeUninitializedValueException(Exception):
    pass

@ExceptionDomain
class GenerationFromOperationObjectException(Exception):
    pass

@ExceptionDomain
class BacktrackableParseFailureException(Exception):
    pass

@ExceptionDomain
class BacktrackZoneDepletionException(Exception):
    pass

@ExceptionDomain
class FatalParseError(Exception):
    pass

@ExceptionDomain
class BacktrackVariableHistoryDepletionException(Exception):
    pass

@ExceptionDomain
class PromiseResolutionException(Exception):
    pass