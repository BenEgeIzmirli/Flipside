
__all__ = [
    "magic_methods",
    "CONSTRAINING_METHODS",
    "LAZY_METHODS",
    "LAZY_METHOD_ORDER_OF_OPERATIONS",
    "LAZY_METHOD_SINGULAR_OPERATIONS",
    "generate_opstring",
    "IOPS_TO_OPS",
    "OPS_TO_IOPS",
    "OperationsNullDefinedObject"
]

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
    "__bool__" : True,              # if obj:
    "__bytes__" : False,
    "__call__" : None,
    "__ceil__" : False,
    "__class__" : None,
    "__classcell__" : None,
    "__closure__" : None,
    "__code__" : None,
    "__complex__" : False,
    "__contains__" : True,          # if obj in ... :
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
    "__eq__" : True,                # if obj == ... :
    "__exit__" : None,
    "__file__" : None,
    "__float__" : False,
    "__floor__" : False,
    "__floordiv__" : False,
    "__format__" : None,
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
    "__index__" : True,             # for i in range(obj):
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
    "__prepare__" : None,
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
    "__weakref__" : None,
    "__xor__" : False
}

CONSTRAINING_METHODS = [
    "__bool__",              # if obj:
    "__contains__",          # if obj in ... :
    # "__eq__",                # if obj == ... :
    # "__ge__",
    # "__gt__",
    "__index__",             # for i in range(obj):
    # "__le__",
    # "__lt__",
    # "__ne__"
]
LAZY_METHODS = [
    # Moving these over from CONSTRAINING_METHODS to support arguments to Conditional
    # objects, for instance If(self["a"]<3,UInt(8,1),UInt(8,2))
    "__eq__",
    "__ge__",
    "__gt__",
    "__le__",
    "__lt__",
    "__ne__",

    "__abs__",
    "__add__",
    "__and__",
    "__bytes__",
    "__ceil__",
    "__complex__",
    "__divmod__",
    "__float__",
    "__floor__",
    "__floordiv__",
    # "__iadd__",         # iops (ex. a += 1) not supported generically for LazyClass
    # "__iand__",
    # "__ifloordiv__",
    # "__ilshift__",
    # "__imatmul__",
    # "__imod__",
    # "__imul__",
    "__int__",
    "__invert__",
    # "__ior__",
    # "__ipow__",
    # "__irshift__",
    # "__isub__",
    # "__itruediv__",
    # "__ixor__",
    "__len__",
    "__lshift__",
    "__matmul__",
    "__mod__",
    "__mul__",
    "__neg__",
    "__or__",
    "__pos__",
    "__pow__",
    "__radd__",
    "__rand__",
    "__rdivmod__",
    "__rfloordiv__",
    "__rlshift__",
    "__rmatmul__",
    "__rmod__",
    "__rmul__",
    "__ror__",
    "__round__",
    "__rpow__",
    "__rrshift__",
    "__rshift__",
    "__rsub__",
    "__rtruediv__",
    "__rxor__",
    "__sub__",
    "__truediv__",
    "__xor__",
]

# https://docs.python.org/3/reference/expressions.html#operator-precedence
LAZY_METHOD_ORDER_OF_OPERATIONS = {
    "__add__" : {"precedence":10 , "string_representation":"{} + {}"},
    "__and__" : {"precedence":8 , "string_representation":"{} & {}"},
    "__divmod__" : {"precedence":11 , "string_representation":"divmod({},{})"},
    "__floordiv__" : {"precedence":11 , "string_representation":"{} // {}"},
    "__lshift__" : {"precedence":9 , "string_representation":"{} << {}"},
    "__matmul__" : {"precedence":11 , "string_representation":"{} * {}"},
    "__mod__" : {"precedence":11 , "string_representation":"{} % {}"},
    "__mul__" : {"precedence":11 , "string_representation":"{} * {}"},
    "__or__" : {"precedence":2 , "string_representation":"{} | {}"},
    "__pow__" : {"precedence":13 , "string_representation":"{} ** {}"},
    "__radd__" : {"precedence":10 , "string_representation":"{} + {}"},
    "__rand__" : {"precedence":8 , "string_representation":"{} & {}"},
    "__rdivmod__" : {"precedence":11 , "string_representation":"{} % {}"},
    "__rfloordiv__" : {"precedence":11 , "string_representation":"{} // {}"},
    "__rlshift__" : {"precedence":9 , "string_representation":"{} << {}"},
    "__rmatmul__" : {"precedence":11 , "string_representation":"{} * {}"},
    "__rmod__" : {"precedence":11 , "string_representation":"{} % {}"},
    "__rmul__" : {"precedence":11 , "string_representation":"{} * {}"},
    "__ror__" : {"precedence":2 , "string_representation":"{} | {}"},
    "__rpow__" : {"precedence":13 , "string_representation":"{} ** {}"},
    "__rrshift__" : {"precedence":9 , "string_representation":"{} >> {}"},
    "__rshift__" : {"precedence":9 , "string_representation":"{} >> {}"},
    "__rsub__" : {"precedence":10 , "string_representation":"{} - {}"},
    "__rtruediv__" : {"precedence":11 , "string_representation":"{} / {}"},
    "__rxor__" : {"precedence":7 , "string_representation":"{} ^ {}"},
    "__sub__" : {"precedence":10 , "string_representation":"{} - {}"},
    "__truediv__" : {"precedence":11 , "string_representation":"{} / {}"},
    "__xor__" : {"precedence":7 , "string_representation":"{} ^ {}"},
}

LAZY_METHOD_SINGULAR_OPERATIONS = {
    "__abs__" : "abs({})",
    "__bytes__" : "bytes({})",
    "__ceil__" : "ceil({})",
    "__complex__" : "complex({})",
    "__float__" : "float({})",
    "__floor__" : "floor({})",
    "__int__" : "int({})",
    "__invert__" : "~({})",
    "__len__" : "len({})",
    "__neg__" : "-({})",
    "__pos__" : "+({})",
    "__round__" : "round({})"
}

def generate_opstring(initial_opstring,op_list):
    r = initial_opstring
    previous_op_precedence = 20
    for (op, args, kwargs) in op_list:
        if op in LAZY_METHOD_SINGULAR_OPERATIONS:
            r = LAZY_METHOD_SINGULAR_OPERATIONS[op].format(r)
            previous_op_precedence = 20
        elif op in LAZY_METHOD_ORDER_OF_OPERATIONS:
            opdict = LAZY_METHOD_ORDER_OF_OPERATIONS[op]
            if opdict["precedence"] > previous_op_precedence:
                r = "({})".format(r)
            r = opdict["string_representation"].format(r, repr(args[0]))
            previous_op_precedence = opdict["precedence"]
    return r

IOPS_TO_OPS = {
    "__iadd__" : "__add__",
    "__isub__" : "__sub__",
    "__imul__" : "__mul__",
    "__imatmul__" : "__matmul__",
    "__itruediv__" : "__truediv__",
    "__ifloordiv__" : "__floordiv__",
    "__imod__" : "__mod__",
    "__ipow__" : "__pow__",
    "__ilshift__" : "__lshift__",
    "__irshift__" : "__rshift__",
    "__iand__" : "__and__",
    "__ixor__" : "__xor__",
    "__ior__" : "__or__"
}

OPS_TO_IOPS = {v:k for k,v in IOPS_TO_OPS.items()}


# This is a class that defines most magic methods to a null operation, just to keep the static analyzers of the world
# happy. Otherwise they show highlights everywhere we try to do operations between InstanceVariable objects.
class OperationsNullDefinedObject:
    __bool__ = __contains__ = __index__ = __ge__ = __gt__ = __le__ = __lt__ = __ne__ = __abs__ = \
    __add__ = __and__ = __bytes__ = __ceil__ = __complex__ = __divmod__ = __float__ = __floor__ = \
    __floordiv__ = __int__ = __invert__ = __len__ = __lshift__ = __matmul__ = __mod__ = __mul__ = \
    __neg__ = __or__ = __pos__ = __pow__ = __radd__ = __rand__ = __rdivmod__ = __rfloordiv__ = \
    __rlshift__ = __rmatmul__ = __rmod__ = __rmul__ = __ror__ = __round__ = __rpow__ = __rrshift__ = \
    __rshift__ = __rsub__ = __rtruediv__ = __rxor__ = __sub__ = __truediv__ = __xor__ = __setitem__ = \
    __getitem__ = __delitem__ = lambda *args, **kwargs: None




























