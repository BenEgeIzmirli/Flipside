
# This should be a negative value for production builds
DEFAULT_VERBOSITY = 0


class ManagedParameterClass:
    # This is an optimization that speeds up all MPC instances but can interfere with multiple inheritance of MPC types
    # with non-MPC types.
    ENABLE_SLOTS_OPTIMIZATION = False

    # Disabling this setting will diminish the framework's performance, but will cause the framework to ignore Python's
    # built-in "private variable" functionality, where any variables preceded by two underscores and not proceeded by
    # two underscores will be automatically renamed - for instance, an attribute named __a in a class named Test would
    # be renamed to _Test__a. This is potentially unwanted, so it can be disabled here.
    NEUTER_PRIVATE_VARIABLE_FUNCTIONALITY = True

    # # This should be a negative value for production builds
    # DEFAULT_VERBOSITY = 0
    #
    # # This should be True for production builds. Can also be True for debug builds as long as DEFAULT_VERBOSITY is
    # # nonnegative.
    # PREFER_NEGATIVE_VERBOSITIES = True


    DEFAULT_SYNCHRONIZE_CHILD_VERBOSITIES = True

    class InstanceVariables:
        # todo: flesh out this "flavor" functionality
        FLAVOR = "custom"
        PRINT_ACCESSES_VERBOSITY = 2