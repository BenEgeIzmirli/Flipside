if __name__ != "__main__":
    raise ImportError("Do not import this script! It is used to generate the Exceptions.py file, import that instead.")


# Change this to True to make the Exceptions.py file dynamically resolve its exception namespace from the
# _ExceptionTree.py file. This breaks static analysis tooling, so it's only useful in production.
DYNAMIC_RESOLUTION = False

# if this is True, the final Exceptions.py file will contain a bunch of functionally useless template code under
# each exception domain to cater to static analyzers and tab-complete in IDEs. Does nothing if DYNAMIC_RESOLUTION
# is set to True.
CATER_TO_STATIC_ANALYZERS = True

dynamic_resolution_filecontent = """

from Flipside._ExceptionTree import BaseFlipsideException,OtherExceptions
import sys
_MODULE = sys.modules[__name__]

def _register_exception_in_module_namespace(exc_name,bases):
    exc_cls = type(exc_name,bases,{})
    setattr(_MODULE,exc_name,exc_cls)
    return exc_cls

def _register_exception_tree(exc_tree,base=Exception):
    ret = [exc_tree.__name__]
    base = _register_exception_in_module_namespace(exc_tree.__name__,(base,))
    for attrname,attr in exc_tree.__dict__.items():
        if attrname.startswith("__"):
            continue
        ret.extend(_register_exception_tree(attr,base))
    return ret

def _register_other_exceptions(exc_container):
    ret = []
    for attrname,attr in exc_container.__dict__.items():
        if attrname.startswith("__"):
            continue
        setattr(_MODULE,attr.__name__,attr)
        ret.append(attr.__name__)
    return ret

__all__ = _register_exception_tree(BaseFlipsideException)+_register_other_exceptions(OtherExceptions)

"""

import sys
import os
my_module = sys.modules[__name__]
my_folderpath = os.path.dirname(my_module.__file__)
my_foldername = os.path.basename(my_folderpath)

# sanity check
if my_foldername != "Flipside":
    raise Exception("Do not run this script outside of the Flipside base directory!")

exceptionsfile_filename = my_folderpath + "/Exceptions.py"

if DYNAMIC_RESOLUTION:
    with open(exceptionsfile_filename,"w") as f:
        f.write(dynamic_resolution_filecontent)
    sys.exit()

from Flipside.trash._ExceptionTree import FlipsideExceptions,OtherExceptions

baseflipsideexception_str = """

__all__ = []

class ExceptionDomainMisuseException(Exception):
    pass
def _short_circuited_call_method(self,*args,**kwargs):
    raise ExceptionDomainMisuseException("It is illegal to instantiate an exception class marked as an ExceptionDomain.\\n"+
                                   "Exception domains are abstract base classes and may only be used for exception handling.")
def ExceptionDomain(cls):
    global __all__
    __all__.append(cls.__name__)
    cls.__init_short_circuited__ = True
    return cls

import textwrap
textwrapper = textwrap.TextWrapper()
textwrapper.width = 120
textwrapper.initial_indent = "|   "
class BaseFlipsideExceptionMeta(type):
    def __new__(mcs,name,bases,attrs):
        ret = super().__new__(mcs,name,bases,attrs)
        ret.__init_short_circuited__ = False
        if hasattr(bases[0],"__flipside_exception_bases__"):
            ret.__flipside_exception_bases__ = bases[0].__flipside_exception_bases__.copy()
        else:
            ret.__flipside_exception_bases__ = []
        if name != "BaseFlipsideException":
            ret.__flipside_exception_bases__.append(name.lstrip("_"))
        return ret
    # def __getattribute__(cls,tag):
    #     if tag.startswith("__"):
    #         return object.__getattribute__(cls,tag)
    #     return object.__getattribute__(cls,"__dict__")[tag]
class BaseFlipsideException(Exception,metaclass=BaseFlipsideExceptionMeta):
    def __init__(self,msg=None):
        if self.__init_short_circuited__:
            _short_circuited_call_method(self,msg)
        global textwrapper
        exception_hierarchy = ".".join(self.__flipside_exception_bases__)
        if msg is None:
            msg = "\\n\\n{}\\n{}".format("="*len(exception_hierarchy),exception_hierarchy)
        else:
            msg = "\\n\\n{}\\n| {}:\\n".format("="*(3+len(exception_hierarchy)),
                                             exception_hierarchy)+"\\n".join(textwrapper.wrap(msg))
        Exception.__init__(self,msg)

"""




exceptionclass_strings = []

tree_exception_names = set()

exception_domains = {}

domain_stack = []

def give_children(exc_tree):
    return list(filter(lambda tup: not tup[0].startswith("__") , exc_tree.__dict__.items()))

def add_static_analyzer_boilerplate_code(exc_tree,depth=0):
    global exceptionclass_strings

    child_exceptions = give_children(exc_tree)
    children_with_children = [name for name,child in child_exceptions if not len(give_children(child))]

    if depth == 0:
        exceptionclass_strings.append("    # references for static analyzers")


    if len(child_exceptions):
        if depth > 0:
            exceptionclass_strings.append("{}class {}(Exception):".format(" "*depth*4,exc_tree.__name__))
        exceptionclass_strings.append("{}__slots__ = {}".format(" "*(depth+1)*4,children_with_children))
        for child_excname,child_exc in child_exceptions:
            add_static_analyzer_boilerplate_code(child_exc,depth+1)
    else:
        pass
        # if depth > 0:
        #     exceptionclass_strings.append("{}{} = Exception".format(" "*depth*4,exc_tree.__name__))

def populate_filelines_from_exception_tree(exc_tree,basename="BaseFlipsideException"):
    global exceptionclass_strings,tree_exception_names,exception_domains,domain_stack
    exc_name = exc_tree.__name__
    if exc_name in tree_exception_names:
        raise Exception(f"ERROR: duplicate exceptions defined with name {exc_name}")
    tree_exception_names.add(exc_name)

    child_exceptions = give_children(exc_tree)
    is_exception_domain = hasattr(exc_tree,"__is_exception_domain__") and exc_tree.__is_exception_domain__

    if is_exception_domain:
        exceptionclass_strings.append("@ExceptionDomain")
        _exc_name = exc_name
    else:
        _exc_name = f"_{exc_name}"
    exc_str = f"class {_exc_name}({basename}):"
    if not is_exception_domain or not CATER_TO_STATIC_ANALYZERS:
        exceptionclass_strings.append(exc_str+" pass")
    else:
        exceptionclass_strings.append(exc_str)
        add_static_analyzer_boilerplate_code(exc_tree)
    if len(domain_stack):
        exceptionclass_strings.append(f"{domain_stack[-1]}.{exc_name} = {_exc_name}")

    if is_exception_domain:
        domain_stack.append(exc_name)
    elif len(child_exceptions):
        domain_stack.append(f"_{exc_name}")

    for child_exc_name,child_exc in child_exceptions:
        populate_filelines_from_exception_tree(child_exc,_exc_name)

    if is_exception_domain or len(child_exceptions):
        domain_stack.pop()

warning_triggered = False
def populate_filelines_from_other_exceptions(exc_container):
    global exceptionclass_strings,warning_triggered
    for attrname,attr in exc_container.__dict__.items():
        if attrname.startswith("__"):
            continue
        exc_name = attrname
        if exc_name in tree_exception_names:
            if not warning_triggered:
                print("WARNING: the following exceptions were doubly defined, ignoring non-tree definitions:")
                warning_triggered = True
            print(f"   {exc_name}")
            continue
        exceptionclass_strings.append("@ExceptionDomain")
        bases_str = ",".join(base.__name__ for base in attr.__bases__)
        exceptionclass_strings.append(f"class {exc_name}(BaseFlipsideException,{bases_str}): pass")

print()

populate_filelines_from_exception_tree(FlipsideExceptions)
exceptionclass_strings.extend(["","#######################",""])
populate_filelines_from_other_exceptions(OtherExceptions)

print()

exceptions = "\n".join(exceptionclass_strings)

disclaimer = """
# This file is automatically generated by _GenerateExceptionsFile.py. Do not edit it directly.
# Instead, register any new exceptions in _ExceptionTree.py.

"""

with open(exceptionsfile_filename,"w") as f:
    f.write(disclaimer)
    f.write(baseflipsideexception_str)
    f.write(exceptions)
    f.write("\n\n\n")

print(f"Successfully generated code for exception classes into Exceptions.py")




















