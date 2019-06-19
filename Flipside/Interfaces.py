class Deepcopiable:
    def deepcopy(self):
        raise NotImplementedError(str(type(self)))

class Configurable:
    pass

# New organization for configuration. Design considerations:
#    - Each module should specify its own configuration variables
#    - reg["a"]["b"].CONFIG_NAME should be assignable
#    - JSON.JSON_string.STRING_STRICTNESS should be assignable
#    - Region objects should be able to implement custom mangling
# So:
#    - Configuration parameters should not be Region-level but