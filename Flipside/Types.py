from Flipside.Exceptions import *
import builtins



_global_typedict = {} if "_global_typedict" not in dir(builtins) else builtins._global_typedict

class TypePromise:
    def __init__(self,typename):
        self.typename = typename
        self._resolved = None
    def resolve(self):
        if self._resolved is None:
            if self.typename not in _global_typedict:
                return self
            self._resolved = _global_typedict[self.typename]
        return self._resolved
    def __repr__(self):
        return f"TypePromise({self.typename})"

def get_global_type(typename):
    if typename not in _global_typedict:
        return TypePromise(typename)
        #raise TypeNotFoundException("The framework does not have the {} type registered".format(typename))
    return _global_typedict[typename]

def instancecheck(instance,typename):
    typ = get_global_type(typename)
    if isinstance(typ,TypePromise):
        return False
    return isinstance(instance,typ)

class _FlipsideMetaclass(type):
    def __new__(mcs, name, bases, attrs, **kwargs):
        ret = super().__new__(mcs, name, bases, attrs)
        if "globaltype" in kwargs and kwargs["globaltype"]:
            if name in _global_typedict:
                raise TypeNameClashException("A type with the name {} has already been defined.".format(name))
            _global_typedict[name] = ret
        return ret

class FlipsideType(_FlipsideMetaclass, metaclass=_FlipsideMetaclass, globaltype=True):
    pass

class FlipsideObject(object, metaclass=FlipsideType, globaltype=True):
    pass

class Deepcopiable(FlipsideObject, globaltype=True):
    def deepcopy(self):
        raise NotImplementedError(str(type(self)))

