

class ManagedParameterClass:
    # This is an optimization that speeds up all MPC instances but can interfere with multiple inheritance of MPC types
    # with non-MPC types.
    ENABLE_SLOTS_OPTIMIZATION = False

    # This should be a negative value for production builds
    DEFAULT_VERBOSITY = 0

    # This should be True for production builds. Can also be True for debug builds as long as DEFAULT_VERBOSITY is
    # nonnegative.
    PREFER_NEGATIVE_VERBOSITIES = True


    DEFAULT_SYNCHRONIZE_CHILD_VERBOSITIES = True

    class InstanceVariables:
        # todo: flesh out this "flavor" functionality
        FLAVOR = "custom"
        PRINT_ACCESSES_VERBOSITY = 2