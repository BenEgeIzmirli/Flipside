from Flipside.util.Stats import Choose
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from collections import OrderedDict

__all__ = [
    "MangleabilityInterface",
    "MangleHandler"
]


# todo: this needs to be thought out and completed!
class MangleabilityInterface(ManagedParameterClass,globaltype=True):

    @staticmethod
    def __mpc_meta_new_callback__(mcs,name,bases,attrs,**kwargs):
        callbacks = {}

        for attrname,attr in attrs.items():
            if not callable(attr):
                continue
            if not hasattr(attr,"mangle_handler"):
                continue
            callbacks[attrname] = (attr.mangle_controller_name,attr)

    mangle_weights = NotImplemented

    def mangle_once(self):
        callbacks = OrderedDict()

        # by using __dict__ instead of __dir__, we only get the functions that are specified
        # in this specific class definition, instead of those that may be inherited from base
        # classes.
        for attrname,attr in type(self).__dict__.items():
            if not callable(attr):
                continue
            if not hasattr(attr,"mangle_handler"):
                continue
            callbacks[attrname] = (attr.mangle_controller_name,attr)

        composite_weights = {}
        for callback_name,tup in callbacks.items():
            controller_name,callback = tup
            composite_weights[callback_name] = getattr(self,controller_name)[callback_name]

        if len(composite_weights):
            return callbacks[Choose(composite_weights)][1](self)
        else:
            return None


def MangleHandler(controller_name):
    def mangle_wrapper(func):
        func.mangle_handler = True
        func.mangle_controller_name = controller_name
        return func
    return mangle_wrapper
























