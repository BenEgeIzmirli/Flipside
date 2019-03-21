
# All magic methods that exist in Python, compiled from:
# https://docs.python.org/3/reference/datamodel.html#special-method-names
#
# The values corresponding to each method name can be one of the following:
#   - True: this method is constraining
#   - False: this method is non-constraining and can be evaluated lazily
#   - None: this method should not be wrapped
#
# A "constraining" method is defined as a method which, if called, will
# evaluate the lazily evaluated value before proceeding. This is meant to
# reflect the subset of magic methods which, when called, the framework
# assumes that the value of the object is about to affect the control flow
# of the tree generation, and so will evaluate a concrete value for the
# node and then proceed accordingly. See the following example, where r1
# and r2 are taken to be instances of Region objects:
#
# r2 = r1 + 1   # not constraining, can be evaluated lazily
#
# if r1:        # constraining, because the value of r1.__bool__() is used
#     blah()    # to affect the control flow
#
# As seen in the above example, __bool__ is a constraining operation, so
# if it is ever called, the object it is bound to will be solidified.
#
# This may not be perfect, but it will allow substantial syntactic
# flexibility in the framework.
#
# If the method is marked as a non-constraining operation below, any
# overridden version of this method is required to return an object of
# type Region. It can then be used lazily.
magic_methods = {
    "__abs__" : False,
    "__add__" : False,
    "__aenter__" : None,
    "__aexit__" : None,
    "__aiter__" : None,
    "__and__" : False,
    "__anext__" : None,
    "__annotations__" : None,
    "__await__" : None,
    "__bases__" : None,
    "__bool__" : True,              # if region:
    "__bytes__" : False,
    "__call__" : None,
    "__ceil__" : False,
    "__class__" : None,
    "__classcell__" : None,
    "__closure__" : None,
    "__code__" : None,
    "__complex__" : False,
    "__contains__" : True,          # if region in ... :
    "__defaults__" : None,
    "__del__" : None,
    "__delattr__" : None,
    "__delete__" : None,
    "__delitem__" : None,
    "__dict__" : None,
    "__dir__" : None,
    "__divmod__" : False,
    "__doc__" : None,
    "__enter__" : None,
    "__eq__" : True,                # if region == ... :
    "__exit__" : None,
    "__file__" : None,
    "__float__" : False,
    "__floor__" : False,
    "__floordiv__" : False,
    "__format__" : False,
    "__func__" : None,
    "__ge__" : True,
    "__get__" : None,
    "__getattr__" : None,
    "__getattribute__" : None,
    "__getitem__" : None,
    "__globals__" : None,
    "__gt__" : True,
    "__hash__" : None,
    "__iadd__" : False,
    "__iand__" : False,
    "__ifloordiv__" : False,
    "__ilshift__" : False,
    "__imatmul__" : False,
    "__imod__" : False,
    "__import__" : None,
    "__imul__" : False,
    "__index__" : True,             # for i in range(region):
    "__init__" : None,
    "__instancecheck__" : None,
    "__int__" : False,
    "__invert__" : False,
    "__ior__" : False,
    "__ipow__" : False,
    "__irshift__" : False,
    "__isub__" : False,
    "__iter__" : None,              # TODO: implement iterating over regions
    "__itruediv__" : False,
    "__ixor__" : False,
    "__kwdefaults__" : None,
    "__le__" : True,
    "__len__" : False,
    "__lshift__" : False,
    "__lt__" : True,
    "__matmul__" : False,
    "__missing__" : None,
    "__mod__" : False,
    "__module__" : None,
    "__mro__" : None,
    "__mul__" : False,
    "__name__" : None,
    "__ne__" : True,
    "__neg__" : False,
    "__new__" : None,
    "__next__" : None,
    "__or__" : False,
    "__pos__" : False,
    "__pow__" : False,
    "__prepare__" : None,           # TODO: look into the __prepare__ magic method
    "__qualname__" : None,
    "__radd__" : False,
    "__rand__" : False,
    "__rdivmod__" : False,
    "__repr__" : None,
    "__reversed__" : None,
    "__rfloordiv__" : False,
    "__rlshift__" : False,
    "__rmatmul__" : False,
    "__rmod__" : False,
    "__rmul__" : False,
    "__ror__" : False,
    "__round__" : False,
    "__rpow__" : False,
    "__rrshift__" : False,
    "__rshift__" : False,
    "__rsub__" : False,
    "__rtruediv__" : False,
    "__rxor__" : False,
    "__self__" : None,
    "__set__" : None,
    "__setattr__" : None,
    "__setitem__" : None,
    "__slots__" : None,
    "__str__" : None,
    "__sub__" : False,
    "__subclasscheck__" : None,
    "__truediv__" : False,
    "__trunc__" : False,
    "__weakref__" : None,
    "__xor__" : False
}

constraining_methods = list(filter(lambda tup:tup[1] , magic_methods.items()))
nonconstraining_methods = list(filter(lambda tup:tup[1]==False , magic_methods.items()))



