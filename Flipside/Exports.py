import sys
__all__ = ["Export"]

if __name__ == "__main__":
    raise ImportError("Do not execute this file! It is meant to manage other modules' namespaces.")

def Export(obj):
    if hasattr(obj, "__module__") and obj.__module__ != "__main__":
        module = sys.modules[obj.__module__]
    else:
        module = None
    if module is not None:
        if "__all__" not in module.__dict__:
            # todo: can __all__ be a set?
            module.__all__ = []
        module.__all__.append(obj.__name__)
    return obj