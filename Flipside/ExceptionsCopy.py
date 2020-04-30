import sys
_MODULE = sys.modules[__name__]

# def _register_exception_in_module_namespace(exc_name,bases):
#     exc_cls = type(exc_name,bases,{})
#     setattr(_MODULE,exc_name,exc_cls)
#
# def _register_exception_tree(exc_tree,base=Exception):
#     ret = [exc_tree.__name__]
#     _register_exception_in_module_namespace(exc_tree.__name__,(base,))
#     for attrname,attr in exc_tree.__dict__.items():
#         if attrname.startswith("__"):
#             continue
#         ret.extend(_register_exception_tree(attr,exc_tree))
#     return ret
#
# class _EXCEPTION_NAMESPACE:
#     class BaseManagedParameterClassException:
#         class InheritanceConflictException: pass
#         class ImmutableVariableReassignmentException: pass
#         class InitDisallowedInMPCImplementationsException: pass
#         class BaseInstanceVariableValidationFailureException:
#             class TypingConflictException: pass
#             class ValidationCallbackFailureException: pass
#
# __all__ = _register_exception_tree(_EXCEPTION_NAMESPACE)

# class BaseManagedParameterClassException(Exception):
#     pass
#
# class InheritanceConflictException(BaseManagedParameterClassException):
#     pass
#
# class ImmutableVariableReassignmentException(BaseManagedParameterClassException):
#     pass
#
# class InitDisallowedInMPCImplementationsException(BaseManagedParameterClassException):
#     pass

# class BaseInstanceVariableValidationFailureException(BaseManagedParameterClassException):
#     pass
#
# class TypingConflictException(BaseInstanceVariableValidationFailureException):
#     pass
#
# class ValidationCallbackFailureException(BaseInstanceVariableValidationFailureException):
#     pass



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

class UnassignedValueException(Exception):
    def __init__(self,*args,**kwargs):
        self.attrname = None
        super().__init__(*args,**kwargs)

class CyclicalParsedNodeChainException(Exception):
    pass

class BacktrackException(Exception):
    pass

class UningestedValueInParsingModeException(Exception):
    def __init__(self,*args,**kwargs):
        self.failedobject = None
        super().__init__(*args,**kwargs)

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

class MissingAdapterException(Exception):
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

class LazyContainerOpclassResolutionException(Exception):
    pass

class PromiseResolutionException(Exception):
    pass