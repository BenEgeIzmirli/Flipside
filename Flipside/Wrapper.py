# This class abstracts the concept of wrapper functions ("decorators") to type
# objects ("wrapper classes"). However, the implementation was made more
# complicated by the fact that I wanted the wrapper to behave *identically* to
# the wrapped object - as described below, the process of making a wrapper that
# behaves correctly in the context of len(wrapped) or wrapped+5 etc is difficult.
#
# The most trivial way to make a wrapper class is to just store the child object
# in wrappercls.child or something, and have it referenced explicitly in usage.
# But I wanted to simplify that to just using a wrappercls instance directly, so
# I first tried overriding the __getattr__ function.
#
# It turns out, __getattr__ is only invoked if the standard attribute lookup
# failed, rather than on every attribute access. For a callback on every
# attribute access, I would need to use __getattribute__. However, it turned
# out that this was not sufficient either, because certain syntactic elements
# get translated directly into function callbacks without using __getattribute__.
# That is, overriding __getattribute__ WILL allow you to intercept obj.__len__
# calls, but WILL NOT allow you to intercept len(obj) calls. Take a look at the
# following example:
#
#     class test:
#         def __len__(self):
#             return 5
#         def otherlen(self):
#             return 7
#
#     class test1(test):
#         def __getattr__(self,name):
#             if name == "__len__":
#                 return self.otherlen
#             return super().__getattr__(name)
#     t = test1()
#     print(len(t),t.__len__()) # 5 5
#
#     class test2(test):
#         def __getattribute__(self,name):
#             if name == "__len__":
#                 return object.__getattribute__(self,"otherlen")
#             return object.__getattribute__(self,name)
#     t = test2()
#     print(len(t),t.__len__()) # 5 7
#
# Normally, attribute lookups proceed through the __getattribute__ function.
# However, for certain builtin functions like __add__ or __len__, the lookup
# is bypassed in order to prevent cyclical lookups (for instance, __getattribute__
# cannot look up its own function pointer using __getattribute__). This is
# described in more detail in the following documentation:
#   https://docs.python.org/3/reference/datamodel.html#special-method-lookup
# and is analyzed more closely in this blog post:
#   http://stupidpythonideas.blogspot.com/2015/12/how-lookup-works.html
#
# The only way to bypass this lookup is by explicitly defining class methods
# which will override the default references for these descriptors by requiring
# them to use __getattribute__ to resolve the appropriate function reference,
# as implemented below.

class WrapperMeta(type):
    def __new__(mcs, name, bases, attrs):
        mcs.wrapped_instances = {}

        return type.__new__(mcs, name, bases, attrs)

# This class constitutes a transparent wrapper class, allowing the definition
# of specific pre-access callback functions and hot-swapping of the contained
# object type. It allows hot-swapping of the wrapped object, between instances
# of the same type.
#
# one caveat is that this wrapper doesn't always play nice with immutable
# objects. for instance, it won't work very well if you subclass int, then do
# implicit lookups of its magic methods or static attributes.
class Wrapper(metaclass=WrapperMeta):
    def __new__(cls, childobj):
        ignorelist = ["__class__"]
        # This will only be true if __new__ is called through the return statement
        # at the end of this function.
        if hasattr(cls, "_wrapped_content"):
            return object.__new__(cls)

        # As we are making the Wrapper object singleton, we first check whether this
        # object exists already in the wrapped_classes synchronization dictionary in
        # the metaclass.
        key = id(childobj)
        d = type(cls).wrapped_instances
        if key in d:
            return d[key]

        # First, we need to make a wrapper that holds the value of the content
        # reference.
        name = cls.__name__ + "_{}".format(type(childobj).__name__)
        attrs = dict(object.__getattribute__(cls, "__dict__"))
        attrs["_wrapped_content"] = childobj
        wrappercls = type(name + "_wrapper", (cls,), attrs)
        #wrapper = wrappercls(None)
        wrapper = wrappercls(childobj)

        # At this point, we have a wrapper class for which __getattribute__
        # will perform a dynamic lookup in the child object's scope.

        # To populate all explicitly defined attributes in our class and all
        # of its parent classes, we reverse-walk its Method Resolution Order.
        # This functions as a "do-not-override" list for the method passthrough
        # below.
        attrs = {}
        for base in reversed(object.__getattribute__(wrappercls,"__mro__")):
            if base == object:
                continue
            attrs = {**attrs,**object.__getattribute__(base,"__dict__")}
        attrs["_wrapped_wrapper"] = wrapper
        if hasattr(childobj, "__dict__"):
            funcnames = childobj.__dict__.keys()
        else:
            pass
        funcnames = childobj.__dir__()
        for funcname in funcnames:
            if funcname in ignorelist:
                continue
            # the check below sucks, but I need to do it to filter out descriptor objects.
            childcls = childobj.__class__
            childclsfunc = None
            if hasattr(childobj.__class__,funcname):
                childclsfunc = getattr(childobj.__class__,funcname)
            if childclsfunc and isinstance(childclsfunc,property):
                # property_args = {}
                # if hasattr(childclsfunc,"__get__"):
                #     property_args["fget"] = childclsfunc.__get__
                # if hasattr(childclsfunc,"__set__"):
                #     property_args["fset"] = childclsfunc.__set__
                # if hasattr(childclsfunc,"__del__"):
                #     property_args["fdel"] = childclsfunc.__del__
                # attrs[funcname] = property(**property_args)
                attrs[funcname] = childclsfunc
                continue
            if callable(getattr(childobj, funcname)) and funcname not in attrs:
                attrs[funcname] = object.__getattribute__(wrapper, "__getattribute__")(funcname)
        newcls = type(name, (wrappercls,), attrs)

        __new__ = object.__getattribute__(newcls, "__new__")
        if hasattr(__new__,"__func__"):
            __new__ = __new__.__func__

        ret = __new__(newcls, None)

        return ret

    def __init__(self, childobj):
        try:
            object.__getattribute__(self, "__initialized__")
        except:
            type(self).wrapped_instances[id(self._wrapped_content)] = self
            object.__setattr__(self, "__initialized__", True)

    # This function is run immediately before any attribute of the wrapped content is
    # accessed. The wrapped object instance is passed to this function in the
    # wrapped_obj parameter.
    # If this function returns None, the wrapped object will remain unchanged. If it
    # returns anything else, the wrapped object will be replaced with the returned
    # value.
    def __pre__(self,wrapped_obj):
        return None

    # This function is run immediately after any attribute of the wrapped content is
    # accessed. The wrapped object instance is passed to this function in the
    # wrapped_obj parameter.
    # This is not yet implemented, because its implementation is more difficult than
    # __pre__ - if the wrapped content is a function, the callback will need to be
    # in the form of a wrapper around the returned function, etc.
    def __post__(self,wrapped_obj):
        raise NotImplementedError()

    def _get_wrapped_content(self):
        # execute the pre-callback
        pre = object.__getattribute__(self,"__pre__")(self._wrapped_content)

        # if the pre-callback returned a non-None value, replace the wrapped content
        # with the return value
        if pre != None:
            if type(pre) != type(self._wrapped_content):
                raise Exception("no hot-swapping between object types")
            self._wrapped_content = pre

        return self._wrapped_content

    wrapped_content = property(fget=_get_wrapped_content)

    def __getattribute__(self, name,callbacks=True):
        # if we are in the outermost wrapper, recurse to the inner wrapper
        try:
            wrapper = object.__getattribute__(self, "_wrapped_wrapper")
        except:
            wrapper = None
        if wrapper:
            if name == "_wrapped_wrapper":
                return wrapper
            return object.__getattribute__(wrapper, "__getattribute__")(name)
        # we're now guaranteed to be in the inner wrapper.

        # if the request is for either of these attribute names, then get the
        # attribute from the inner wrapper object
        if name in ["wrapped_content", "_wrapped_content"]:
            return object.__getattribute__(self, name)

        # finally, if no wrapper whitelisted attributes were hit, return the
        # attribute of the wrapped object
        if callbacks:
            content = object.__getattribute__(self, "wrapped_content")
        else:
            content = object.__getattribute__(self, "_wrapped_content")
        return object.__getattribute__(content, name)



