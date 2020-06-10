from Flipside.util.Types import *
import sys
import textwrap

__all__ = [
    "FatalException",
    "AbstractException",
    "ExceptionDomain",
    "ExcTree",
]


class ExceptionDomainMisuseException(Exception):
    pass


def _short_circuited_call_method(self,*args,**kwargs):
    raise ExceptionDomainMisuseException("It is illegal to instantiate an exception class marked as an AbstractException.\\n" +
                                   "Exception domains are abstract base classes and may only be used for exception handling.")

# todo: This is basically just a guideline at this point... I need to find a way to make FatalException non-catchable.
#       Maybe with sys.exit()?
def FatalException(cls):
    cls.__is_fatal_exception__ = True
    return cls

def AbstractException(cls):
    # this short circuiting ensures that an ExceptionDomainMisuseException is raised if the user tries
    # to instantiate an AbstractException object.
    cls.__is_abstract_exception__ = True
    return cls

def ExceptionDomain(cls):
    if not hasattr(cls,"__is_exctree__"):
        cls = type(cls.__name__,(ExcTree,),cls.__dict__.copy())
    cls.__is_exception_domain__ = True

    # this is deprecated, because the Export() functionality breaks static analyzers and also makes the code
    # more difficult to read. Unfortunate, because I was fond of the Export functionality, but oh well.
    #
    # # Only export the name if the base of the exception tree is in the root namespace of the module
    # parent = cls.__exception_tree_parent__
    # rootnode = cls if parent is None else parent
    # if parent is not None:
    #     while parent is not None:
    #         rootnode = parent
    #         parent = parent.__exception_tree_parent__
    # if rootnode is not None and rootnode.__name__ not in sys.modules[rootnode.__module__].__dict__:
    #     return Export(AbstractException(cls))

    return AbstractException(cls)


class ExcTreeMeta(FlipsideType):

    # This function returns a list of parent classes roughly equivalent to __mro__ but not including
    # the class' own class definition.
    @staticmethod
    def enumerate_parent_classes(cls):
        if cls.__all_exception_tree_parents__ is None:
            parent = cls.__exception_tree_parent__
            if parent is None:
                cls.__all_exception_tree_parents__ = []
                return cls.__all_exception_tree_parents__
            ret = [parent]
            ret.extend(parent.enumerate_parent_classes(parent))
            cls.__all_exception_tree_parents__ = ret
        return cls.__all_exception_tree_parents__
    def __instancecheck__(cls, instance):
        if not hasattr(type(instance),"__is_exctree__"):
            return False
        return issubclass(type(instance),cls)
    def __subclasscheck__(cls, subclass):
        if not hasattr(subclass,"__is_exctree__"):
            return False
        return cls in [subclass,*subclass.enumerate_parent_classes(subclass)]
    def __new__(mcs,name,bases,attrs,**kwargs):
        # short_circuit = "__is_abstract_exception__" in attrs and attrs["__is_abstract_exception__"]
        # for attrname, attr in filter(lambda tup:not tup[0].startswith("__"), attrs.items()):
        #     if isinstance(attr,type):
        #         newattrs = dict(attr.__dict__)
        #         newattrs["__is_abstract_exception__"] = getattr(attr,"__is_abstract_exception__",False)
        #         attrs[attrname] = ExcTreeMeta(attrname,(ExcTree,),newattrs,**kwargs)

        # We do this so that each ExcTree can have a unique type. This is necessary because the
        # __exception_tree_parent__ attribute has to be an instance variable of the class definition,
        # not of the
        # rettype = type(f"{name}Meta",
        #                       (ExcTreeMeta,),
        #                       {
        #                           "__exception_tree_parent__" : None,
        #                           "__all_exception_tree_parents__" : None,
        #                           "__init_short_circuited__" : False
        #                       })
        default_values = {
            "__exception_tree_parent__" : None,
            "__all_exception_tree_parents__" : None,
            "__is_abstract_exception__" : False,
            "__is_exception_domain__" : False
        }
        for attrname, default_value in default_values.items():
            attrs[attrname] = default_value

        if "__exctree_extra_instance_variables__" in attrs:
            extra_instance_variables = attrs["__exctree_extra_instance_variables__"].copy()
        else:
            extra_instance_variables = {}
        for cls in bases:
            extra_instance_variables = {**extra_instance_variables, **(cls.__exctree_extra_instance_variables__
                                        if hasattr(cls, "__exctree_extra_instance_variables__") else {})}

        attrs["__slots__"] = list(extra_instance_variables.keys())

        ret = super().__new__(mcs,name,bases,attrs)
        for iv_name, iv_default_value in extra_instance_variables.items():
            setattr(ret, iv_name, iv_default_value)
        for attrname, attr in attrs.items():
            if isinstance(attr,type) and not attrname.startswith("__"):
                if not hasattr(attr,"__is_exctree__"):
                    attr = type(attrname,(ExcTree,),attr.__dict__.copy())
                    setattr(ret,attrname,attr)
                if attr.__is_exception_domain__:
                    setattr(sys.modules[attr.__module__],attrname,attr)
                setattr(attr,"__exception_tree_parent__", ret)
        # if not short_circuit:
        #     ret.__init_short_circuited__ = False
        return ret


# todo: research a way to specify a "detailed exception information" method such that the implementer can raise an
#       exception with detailed_exception_string=some_format_string, detailed_exception_args=[some_format_args] and
#       this detailed exception format string will only be evaluated and generated if and when the exception is
#       being displayed to the user.

class ExcTree(FlipsideObject,Exception,metaclass=ExcTreeMeta,globaltype=True):
    __is_exctree__ = True
    __exctree_extra_instance_variables__ = {}

    textwrapper = textwrap.TextWrapper()
    textwrapper.width = 100
    textwrapper.initial_indent = "|   "
    textwrapper.subsequent_indent = "|   "

    def __init__(self, *args, pretty_print=False):
        if len(args)>0 and type(args[0]) != str:
            Exception.__init__(self,*args)
            return
        msg = None if len(args)==0 else args[0]
        if self.__is_abstract_exception__:
            _short_circuited_call_method(self,msg)

        exception_hierarchy = ".".join(
            list(
                reversed(
                    list(
                        cls.__name__ for cls in self.__class__.enumerate_parent_classes(self.__class__)
                    )
                )
            )+[self.__class__.__name__]
        )
        if msg is None:
            msg = "\n\n{}\n{}".format("="*len(exception_hierarchy),exception_hierarchy)
        else:
            msg = "\n\n{}\n| {}:\n".format("="*(3+len(exception_hierarchy)),
                                             exception_hierarchy)+"\n".join(self.textwrapper.wrap(msg))
        Exception.__init__(self,msg)

    # This is just to get rid of those pesky static analysis highlights.
    def __getattribute__(self, key):
        return object.__getattribute__(self, key)