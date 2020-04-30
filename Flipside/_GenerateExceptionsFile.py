import sys
_MODULE = sys.modules[__name__]
_EXCEPTIONS_FILENAME = _MODULE.__path__[0]+"\\Exceptions.py"
from Flipside._ExceptionTree import _EXCEPTION_TREE


def _register_exception_in_module_namespace(exc_name,bases):
    exc_cls = type(exc_name,bases,{})
    setattr(_MODULE,exc_name,exc_cls)

def _register_exception_tree(exc_tree,base=Exception):
    ret = [exc_tree.__name__]
    _register_exception_in_module_namespace(exc_tree.__name__,(base,))
    for attrname,attr in exc_tree.__dict__.items():
        if attrname.startswith("__"):
            continue
        ret.extend(_register_exception_tree(attr,exc_tree))
    return ret
