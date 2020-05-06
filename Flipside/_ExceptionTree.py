if __name__ == "__main__":
    raise ImportError("Do not execute this file! Execute _GenerateExceptionsFile.py to generate the "+
                      "Exceptions.py file, then import that instead.")


def ExceptionDomain(cls):
    cls.__is_exception_domain__ = True
    return cls

@ExceptionDomain
class FlipsideExceptions:

    @ExceptionDomain
    class ManagedParameterClassExceptions:
        class InheritanceConflict: pass
        class InitDisallowedInMPCImplementations: pass
        class InitArgumentHandling: pass
        class MissingAdapterException: pass

        @ExceptionDomain
        class InstanceVariableExceptions:
            class ImmutableVariableModification: pass
            class StaticVariableOverride: pass
            class IllegalOverride: pass
            class UnrecognizedArgument: pass
            class UnassignedValue: pass
            class ValidationFailure:
                class TypingConflict: pass
                class ValidationCallbackFailure: pass

    @ExceptionDomain
    class LazyContainerExceptions:
        class OpclassResolutionException: pass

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
class UnresolvedDatatypeException(Exception):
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