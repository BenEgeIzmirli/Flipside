import builtins
import sys
from collections import defaultdict
import Flipside.Config as Config
# from Flipside.util.Verbosity import VerbosityType, VerbosityObject

__all__ = [
    "TypePromise",
    "get_global_type",
    "register_type_definition_callback",
    "instancecheck",
    "FlipsideType",
    "FlipsideObject",
    "ismetaclass"
]


# This can't be defined in Exceptions.py because it relies on Types.py for the ExcTree class definition.
class TypeNameClashException(Exception):
    pass

_global_typedict = {} if "_global_typedict" not in dir(builtins) else builtins._global_typedict
_global_type_callbacks = defaultdict(list) if "_global_type_callbacks" not in dir(builtins) else builtins._global_type_callbacks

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
    return _global_typedict[typename]

def register_type_definition_callback(typepromise, callback):
    _global_type_callbacks[typepromise.typename].append(callback)

def instancecheck(instance,typename):
    typ = get_global_type(typename)
    if isinstance(typ,TypePromise):
        return False
    return isinstance(instance,typ)


class FlipsideTypeMeta(type):
    def __new__(mcs, name, bases, attrs, **kwargs):

        # todo: replace this logic with Export(). To do this, comment the four lines below...
        if "__module__" in attrs and attrs["__module__"] != "__main__":
            module = sys.modules[attrs["__module__"]]
        else:
            module = None

        if "verbosity" not in attrs:
            if name in ("FlipsideType", "FlipsideObject"):
                attrs["verbosity"] = Config.DEFAULT_VERBOSITY
            else:
                attrs["verbosity"] = max(base.verbosity for base in bases
                                         if issubclass(base, FlipsideType)
                                         or issubclass(base, FlipsideObject))

        ret = super().__new__(mcs, name, bases, attrs)

        if "globaltype" in kwargs and kwargs["globaltype"]:
            if name in _global_typedict:
                raise TypeNameClashException("A type with the name {} has already been defined.".format(name))
            _global_typedict[name] = ret
            if name in _global_type_callbacks:
                for callback in _global_type_callbacks[name]:
                    callback(ret)
            # todo: ... and comment the five lines below, and replace them with just "Export(ret)"
            # todo: Actually, I think it's best to just make it so globaltype doesn't automatically make the
            #       object exportable. The @Export decorator improves readability.
            if module is not None:
                if "__all__" not in module.__dict__:
                    module.__all__ = []
                if name not in module.__all__:
                    module.__all__.append(name)

        return ret


class FlipsideType(FlipsideTypeMeta, metaclass=FlipsideTypeMeta, globaltype=True):
    pass


class FlipsideObject(metaclass=FlipsideType, globaltype=True):
    pass





# This is a utility function to test whether an object is a metaclass. Technically, any callable object
# can be used as a metaclass in Python, but the term "metaclass" usually refers to an object that uses
# "type" as a base, or inherits from an object that uses "type" as a base. For reference, see the
# commented code snippet below.
def ismetaclass(obj):
    return type in getattr(obj,"__mro__",())
#
# def print_classifications(obj):
#     print(getattr(obj,"__name__",repr(obj)))
#     print( "    __mro__: {}".format(getattr(obj,'__mro__',None)))
#     print( "    __bases__: {}".format(getattr(obj,'__bases__',None)))
#     print(f"    object: {isinstance(obj,object)}")
#     print(f"    class: {isinstance(obj,type)}")
#     print(f"    metaclass: {ismetaclass(obj)}")
#     print()
#
# class typemeta(type):
#     pass
# class T(metaclass=typemeta):
#     pass
# t = T()
#
# print_classifications(typemeta)
# print_classifications(T)
# print_classifications(t)
#
# Outputs:
#     typemeta
#         __mro__: (<class '__main__.typemeta'>, <class 'type'>, <class 'object'>)
#         __bases__: (<class 'type'>,)
#         object: True
#         class: True
#         metaclass: True
#     T
#         __mro__: (<class '__main__.T'>, <class 'object'>)
#         __bases__: (<class 'object'>,)
#         object: True
#         class: True
#         metaclass: False
#     <__main__.T object at 0x000001C10715AF60>
#         __mro__: None
#         __bases__: None
#         object: True
#         class: False
#         metaclass: False
