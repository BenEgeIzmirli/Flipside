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
        class ImmutableVariableModification: pass
        class StaticVariableOverride: pass
        class InitDisallowedInMPCImplementations: pass
        class InitArgumentHandling: pass
        class MissingAdapterException: pass

        @ExceptionDomain
        class InstanceVariableExceptions:
            class UnrecognizedArgument: pass
            class UnassignedValueException: pass
            class ValidationFailure:
                class TypingConflict: pass
                class ValidationCallbackFailure: pass

    @ExceptionDomain
    class LazyContainerExceptions:
        class OpclassResolutionException: pass


class OtherExceptions:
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

    class DatatypeMixingError(Exception):
        pass

    class FutureReferenceException(Exception):
        pass

    class TypeNameClashException(Exception):
        pass

    class TypeNotFoundException(Exception):
        pass

    class ParseFailedException(Exception):
        pass

    class NonterminalEnumerationException(Exception):
        pass

    class CyclicalParsedNodeChainException(Exception):
        pass

    class BacktrackException(Exception):
        pass

    class UningestedValueInParsingModeException(Exception):
        def __init__(self, *args, **kwargs):
            self.failedobject = None
            super().__init__(*args, **kwargs)

    class UnintegratedLazyParameterInParsingModeException(Exception):
        pass

    class IngestionFailedException(Exception):
        pass

    class UnsupportedSyntaxForParsingModeException(Exception):
        pass

    class NodeValueReassignmentInParsingModeException(Exception):
        pass

    class DependencyResolutionException(Exception):
        pass

    class ArgumentCountException(Exception):
        pass

    class StaticTypingException(Exception):
        pass

    class UnresolvedDatatypeException(Exception):
        pass

    class NonGenerationModeUninitializedValueException(Exception):
        pass

    class GenerationFromOperationObjectException(Exception):
        pass

    class BacktrackableParseFailureException(Exception):
        pass

    class BacktrackZoneDepletionException(Exception):
        pass

    class FatalParseError(Exception):
        pass

    class BacktrackVariableHistoryDepletionException(Exception):
        pass

    class PromiseResolutionException(Exception):
        pass