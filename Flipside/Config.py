
class _ConfigParamLazyProxy:
    def __init__(self, config_obj, param_name):
        self.config = config_obj
        self.param = param_name

    def get(self):
        return getattr(self.config, self.param)

    def __repr__(self):
        return f"{type(self).__name__}({self.param}) [{self.get()}]"

class Config:

    ENDIANNESS = 'big'
    NUMBER_LEAN = 0.
    NUMBER_EXTREMOPHILIA = 1.
    INTEGER_STRICTNESS = 1.
    BYTES_STRICTNESS = 1.
    STRING_STRICTNESS = 1.
    STRING_INPUT_ENCODING = 'ascii'
    STRING_OUTPUT_ENCODING = 'utf-8'
    ESCAPEDSTRING_STRICTNESS = 1.
    URLENCODING_CHARACTER_SET = 'utf-8'
    RANDOMBYTES_LENGTH_STRICTNESS = 1.
    TREE_MANGLE_STRICTNESS = 0.5
    TREE_MANGLE_OPERATIONS = {
        "move_swap": 1.,
        "move_randomly": 1.,
        "duplicate_consecutive": 1.,
        "duplicate_randomly": 1.
    }


    ########## Do not edit below this line, the rest is boilerplate ##########


    _custom_params = {}
    _custom_param_old_values = {}

    def __init__(self, **kwargs):
        for param_name, param_value in kwargs.items():
            if param_name not in type(self).__dict__:
                raise Exception(f"Unrecognized configuration parameter {param_name}")
        self._custom_params = kwargs
        self._custom_param_old_values = {param_name: getattr(type(self), param_name) for param_name in kwargs}

    def __enter__(self):
        for param_name, param_value in self._custom_params.items():
            setattr(type(self), param_name, param_value)

    def __exit__(self, exc_type, exc_val, exc_tb):
        for param_name, param_value in self._custom_param_old_values.items():
            setattr(type(self), param_name, param_value)

    @classmethod
    def get(cls, param_name):
        return _ConfigParamLazyProxy(cls, param_name)