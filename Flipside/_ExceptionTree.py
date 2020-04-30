

class _EXCEPTION_TREE:
    class BaseManagedParameterClassException:
        class InheritanceConflictException: pass
        class ImmutableVariableReassignmentException: pass
        class InitDisallowedInMPCImplementationsException: pass
        class BaseInstanceVariableValidationFailureException:
            class TypingConflictException: pass
            class ValidationCallbackFailureException: pass

