from Flipside.util.ExceptionTree import *

@ExceptionDomain
class Data(ExcTree):
    class InvalidIntegerException(ExcTree): pass
    class InvalidBitnumException(ExcTree): pass

@ExceptionDomain
class Traversable(ExcTree):
    class NegativeIndexException(ExcTree): pass
    class IndeterminateIndexException(ExcTree): pass
    class ChildNotFoundException(ExcTree): pass
    class NodeRemovalException(ExcTree): pass
    class NodeReplacementException(ExcTree): pass
    class DisallowedAbsoluteIndexingException(ExcTree): pass
    class NodeTraversalException(ExcTree):
        __exctree_extra_instance_variables__ = { "node" : None, "newtoken" : None, "remaining_identifier" : None }
    class NodeNotFoundException(ExcTree):
        __exctree_extra_instance_variables__ = { "node" : None, "newtoken" : None, "remaining_identifier" : None }
    class RootNodeAssignmentException(ExcTree): pass

    @ExceptionDomain
    class Token(ExcTree):
        class ParsingException(ExcTree): pass

@ExceptionDomain
class ManagedParameterClass(ExcTree):
    @FatalException
    class InvalidDecoratorUseException(ExcTree): pass

    class InheritanceConflictException(ExcTree): pass
    class InitDisallowedInMPCImplementationsException(ExcTree): pass
    class InitArgumentHandlingException(ExcTree): pass
    class PrintAccessesAttributeNameException(ExcTree): pass

    @ExceptionDomain
    class Adapters(ExcTree):
        @FatalException
        class InvalidAdapterReturnValueException(ExcTree): pass
        @FatalException
        class InvalidAdapterDecoratorTargetSpecificationException(ExcTree): pass
        class MissingAdapterException(ExcTree): pass

    @ExceptionDomain
    class InstanceVariable(ExcTree):
        @FatalException
        class InvalidTypingSpecification(ExcTree): pass
        @FatalException
        class InvalidDataContainerSpecification(ExcTree): pass
        class ImmutableVariableModificationException(ExcTree): pass
        class StaticVariableOverrideException(ExcTree): pass
        class IllegalOverrideException(ExcTree): pass
        class UnrecognizedArgumentException(ExcTree): pass
        class UnassignedValueException(ExcTree): pass
        class ValidationFailure(ExcTree):
            @FatalException
            class InitializationTypingConflictException(ExcTree): pass
            class TypingConflictException(ExcTree): pass
            class ValidationCallbackFailureException(ExcTree): pass

@ExceptionDomain
class Interfaces(ExcTree):
    class UnintegratedLazyParameterInParsingModeException(ExcTree): pass

    @ExceptionDomain
    class DependencyManagement(ExcTree):
        class CyclicalDependencyException(ExcTree): pass

    @ExceptionDomain
    class LazyContainer(ExcTree):
        class NonGenerationModeUninitializedValueException(ExcTree): pass
        class OpclassResolutionException(ExcTree): pass
        class UnresolvedDatatypeException(ExcTree): pass
        class NoProxyAttrnameException(ExcTree): pass
        class StaticTypeException(ExcTree): pass

@ExceptionDomain
class TransparentWrapper(ExcTree):
    class StaticTypingException(ExcTree): pass
    class ArgumentCountException(ExcTree): pass
    class DatatypeMixingException(ExcTree): pass
    class GenerationFromOperationObjectException(ExcTree): pass
    class

@ExceptionDomain
class Node(ExcTree):
    class FailedNodeException(ExcTree): pass

    @ExceptionDomain
    class NodeExpiry(ExcTree):
        class ExpiryTypeException(ExcTree): pass
        class ExpiryToNodeWrapperException(ExcTree): pass

@ExceptionDomain
class Region(ExcTree):
    class NodeValueReassignmentInParsingModeException(ExcTree): pass
    class InvalidValueAssignmentException(ExcTree): pass











@ExceptionDomain
class DatatypeMixingError(Exception):
    pass

@ExceptionDomain
class UnresolvedDependencyError(Exception):
    pass

@ExceptionDomain
class SolidificationError(Exception):
    pass

@ExceptionDomain
class EmptyNodeError(Exception):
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