from Flipside.Region import Region
from Flipside.Exceptions import CyclicalDependencyError
from Flipside.MagicMethods import LAZY_METHODS,CONSTRAINING_METHODS
from random import betavariate
import numpy as np

# This metaclass allows the DataClass class to provide base-case implementations
# for any unimplemented magic-method operations. Lazy operations will deepcopy the
# DataClass, in the following way:
#   A
#   |
#   |copy
#   |
#   A'  +  B
#     \  /
#      \/
#      |copy
#      |
#  (A' +  B)'  +  5
# This example traces the evaluation of the expression (A+B+5), where A and B are
# DataClass objects. We start off with the DataClass A, and the first operation
# that is applied to it is the lazy operation "__add__", with the operand B. The
# DataClassMeta.register_lazy_operation function first makes a linked-deepcopy of
# A (A'), such that the value of A' is linked to the value of A. However, the fact
# that it is a distinct DataClass instance means that A' can hold lazy operations
# without affecting the value of A. We now have a DataClass object that is derived
# from A, with the lazy operation ("__add__",B) registered in it. We now need to
# add 5 to this result, so that whole DataClass is linked-deepcopy'd in the same
# way to make (A' + B)', which can now have the lazy operation ("__add__",5)
# registered in it. As a result, a snippet of code like the following will work:
#    A = UInt(8,0,50)
#    B = A+5
#    C = A+8
#    assert(C-B == 3)
# This implementation is optimal because when we specify B = A+5 or C = A+8, we
# are defining the values of B and C relative to a symbolic region A, not just to
# a random-number generator.
class DataClassMeta(type):
    def __new__(mcs, name, bases, attrs):
        for attrname in LAZY_METHODS:
            attrs[attrname] = mcs.register_lazy_operation(attrname)
        for attrname in CONSTRAINING_METHODS:
            attrs[attrname] = mcs.register_constraining_operation(attrname)
        return type.__new__(mcs,name,bases,attrs)

    @classmethod
    def register_lazy_operation(mcs,funcname):
        def lazy_do(self,*args,**kwargs):
            # Remove this line and the deepcopy line in the for loop to make the DataClass
            # object modify itself when lazy operations are performed on it. Commenting out
            # these two lines will make the DataClass objects "disposable", not commenting
            # them out will make them act more like the base datatypes they represent.
            self = self.deepcopy() # manually doing it is faster than using copy.deepcopy()

            if self.solidified:
                # raise Exception("Cannot perform the lazy operation {} - this DataClass has already been solidified.".format(funcname))
                self._value = getattr(self.value, funcname)(*args, **kwargs)
                return self

            newargs = []
            for arg in args:
                # This is the other line (technically two lines) to be removed to make the
                # DataClass objects disposable.
                if isinstance(arg,DataClass):
                    arg = arg.deepcopy()
                if isinstance(arg,Region) or isinstance(arg,DataClass):
                    depname = "_{}".format(len(self.dependencies))
                    setattr(self,depname,arg)
                    self.dependencies.append(depname)
                    def give_getter(name):
                        return lambda self: getattr(self,name)
                    # By the time the arguments of the lazy operation are accessed,
                    # the self.{depname} value has been replaced by the concrete
                    # number represented by the Xref or DataClass assigned to it
                    # above. As a result, we need to send this anonymous property
                    # as one of the args, which represents the lazily-evaluated
                    # concrete value represented by the Xref or DataClass object
                    # held in the arg variable.
                    arg = property(fget=give_getter(depname))
                newargs.append(arg)
            # Xref is singleton, so this will not create a new object instance if
            # our node already has an Xref. Also, Xref is self-updating if our node
            # changes, so the operation will be immune to any changes in the specific
            # Region object with our name.
            self.ops.append((funcname,newargs,kwargs))
            return self
        return lazy_do

    @classmethod
    def register_constraining_operation(mcs,funcname):
        def do_now(self,*args,**kwargs):
            return getattr(self.value,funcname)(*args,**kwargs)
        return do_now

class DataClass:
    # Any parameters passed to DataClass's __new__ method will be applied as
    # lazy values, meaning that their value will not be queried until
    # absolutely necessary. For instance, if the kwargs passed to __new__ are
    # {"a":5,"b":UInt(8)}, then the implementer of the DataClass interface
    # can simply refer to "a" and "b" as self.a and self.b in their
    # implementations of validate() and new_value(), and use their results as
    # integers - there is no need to do messy "if isinstance(self.b,DataClass)"
    # type logic in validate() and new_value() because it is all done
    # automatically in the DataClass interface.
    def __new__(cls,**kwargs):
        if hasattr(cls,"parent_class"):
            cls = cls.parent_class

        # # To populate all explicitly defined attributes in our class and all
        # # of its parent classes, we reverse-walk its Method Resolution Order.
        # # This functions as a "do-not-override" list for the method passthrough
        # # below.
        # attrs = {}
        # for base in reversed(object.__getattribute__(cls,"__mro__")):
        #     if base == object:
        #         continue
        #     attrs = {**attrs,**object.__getattribute__(base,"__dict__")}
        # attrs = {**attrs,**cls.__dict__})

        name = cls.__name__+"_"
        bases = cls.__mro__
        attrs = dict(cls.__dict__)
        attrs["parent_class"] = cls
        attrs["lazy_kwargs"] = kwargs
        attrs["dependencies"] = []
        for key,value in kwargs.items():
            _key = "_"+key
            if isinstance(value,DataClass) or isinstance(value,Region):
                attrs[_key] = value
                attrs["dependencies"].append(_key)
            else:
                attrs[_key] = value
            def give_getter(k):
                return lambda self: self._getkwarg(k)
            def give_setter(k):
                return lambda self,newval: setattr(self,k,newval)
            attrs[key] = property(fget=give_getter(_key),fset=give_setter(_key))
        # for key,value in attrs.items():
        #     print("{}  :  {}".format(key,value))
        return object.__new__(DataClassMeta(name,bases,attrs))

    def __init__(self,**kwargs):
        # holds a lazily-computed concrete value
        self._value = None

        # set to True once a concrete value is assigned to self._value
        self.solidified = False

        # holds None if this is the first instance of this DataClass object. If
        # this instance is a deepcopy() of a DataClass object, this will point to
        # the original instance that was deepcopy'd to create this instance.
        self.original = None

        # set to True if it has started to solidify, but has not finished. This
        # allows the detection of cyclical dependency loops.
        self.being_solidified = False

        self.ops = []

        self.instance_kwargs = kwargs
        self.kwargs = {**self.lazy_kwargs, **kwargs}

        for key,value in kwargs.items():
            setattr(self,key,value)

    # The deepcopy implementation is discussed in the comments above the
    # DataClassMeta implementation.
    def deepcopy(self):
        ret = self.parent_class(**self.kwargs)
        ret._value = self._value
        ret.solidified = self.solidified
        ret.being_solidified = self.being_solidified
        ret.ops = [[e for e in tup] for tup in self.ops]
        ret.original = self
        return ret

    # This function retrieves the value represented by the instance attribute
    # specified in "kw". The usage of this is in using the arguments passed to
    # the class constructor. Let's say the argument "arg=UInt(8)" is passed to
    # DataClass.__new__. In this case, the instance variable "_arg" will hold
    # the UInt object (see DataClass.__new__), and the instance variable "arg"
    # will hold a data descriptor which will call _getkwarg to get the value
    # represented by "_arg". So, by evaluating the value represented by "_arg"
    # and returning that, we allow implementations of the DataClass interface
    # to write "self.arg" and get back an integer, rather than the DataClass
    # object.
    # As a result, the DataClass object transparently allows the implementer
    # to ignore whether the parameters passed to DataClass.__new__ are builtin
    # types, DataClass objects, or Region objects - calling self.arg will give
    # you the concrete value represented by that parameter.
    def _getkwarg(self,kw):
        ret = getattr(self,kw)
        if isinstance(ret,Region):
            ret = ret.value # Region.value returns a DataClass
        if isinstance(ret,DataClass):
            return ret.value
        return ret

    def _getvalue(self):
        if self.solidified:
            return self._value
        if self.being_solidified:
            raise CyclicalDependencyError(repr(self))
        self.being_solidified = True
        try:
            for depname in self.dependencies:
                dep = getattr(self, depname)
                if not dep.solidified:
                    if isinstance(dep, DataClass):
                        setattr(self, depname, dep.value)
                    else:  # must be a Region object here
                        if dep.is_leaf():
                            setattr(self, depname, dep.data.value)
                        else:
                            setattr(self, depname, dep.dataobj)
        except CyclicalDependencyError as e:
            raise CyclicalDependencyError(repr(self) + " -> " + str(e))
        if self.original is not None:
            self._value = self.original.value
        else:
            self.validate()
            self._value = self.new_value()
        self.solidified = True
        self.being_solidified = False
        for opname,args,kwargs in self.ops:
            args = [arg.__get__(self) if isinstance(arg,property) else arg for arg in args]
            self._value = getattr(self._value,opname)(*args,**kwargs)
        return self._value
    def _delvalue(self):
        del self._value
    value = property(fget=_getvalue,fdel=_delvalue)

    def __repr__(self):
        args = ",".join(["{}={}".format(key,value) for key,value in self.kwargs.items()])
        ret = "{}({})".format(self.__class__.__name__,args)
        if self._value != None:
            if hasattr(self._value,"__iter__"):
                if len(self._value) > 10:
                    ret += " [{}]".format(self._value[:8]+"...")
                else:
                    ret += " [{}]".format(self._value)
            else:
                ret += " [{}]".format(self._value)
        return ret

    def validate(self):
        raise NotImplementedError()

    def new_value(self):
        raise NotImplementedError()

class MAXVAL:
    pass

class _Int(DataClass):
    def __new__(cls, bitnum=None, lower=None, upper=None, strict=1.0, lean=0., extremophilia=1.):
        if bitnum == None:
            raise Exception("Can't have a symbolic integer with no bitnum.")
        # Any kwargs passed to DataClass.__new__ are saved as lazily evaluated class attributes
        return DataClass.__new__(cls, bitnum=bitnum, lower=lower, upper=upper)
    def __init__(self, bitnum=None, lower=None, upper=None, strict=1.0, lean=0., extremophilia=1.):
        # Any kwargs passed to DataClass.__init__ are saved as instance variables
        DataClass.__init__(self, strict=strict, lean=lean, extremophilia=extremophilia)

    def _beta_coefficients(self):
        a = b = 1. - np.arctan(self.extremophilia) / (np.pi / 2)
        if self.lean > 0:
            a += abs(self.lean)
        else:
            b += abs(self.lean)
        return (a, b)

    def _randint(self, lower, upper):
        return int(betavariate(*self._beta_coefficients()) * (upper - lower + 1)) + lower

    def _newinstance(self,bitnum=None,lower=None,upper=None):
        bitnum = self._bitnum if bitnum == None else bitnum
        lower = self._lower if lower == None else lower
        upper = self._upper if upper == None else upper
        ret = self.__class__(bitnum,lower=lower,upper=upper,strict=self.strict,lean=self.lean,extremophilia=self.extremophilia)
        ret.ops = [[e for e in op] for op in self.ops]
        return ret

    def __abs__(self):
        # If it's already been solidified, we can shortcut the generic bounds-modifying
        # logic below. If the operation was applied to the containing Region instance
        # instead of directly to the DataClass, i.e. self["ayy"] = abs(self["lmao"]),
        # then this path will be taken because the DataClass will be solidified before
        # the lazy operations are applied to its result.
        if self._value != None:
            # At this point, we can just use self._value, because we know that the abs()
            # operation has already been applied to the object (since apparently its
            # .value attribute has been queried, which will apply any
            return self._newinstance(self.bitnum,self._value,self._value)
        # At this point, we know that the DataClass has not been solidified yet, so
        # it has been modified through something like self["ayy"] = abs(SInt(8)). We
        # also need to retain the laziness, ensuring that the abs() operation does not
        # accidentally solidify this node or its dependencies, unless it has to.
        ret = self._newinstance()
        ret.ops.append(("__abs__",[],{}))
        return ret

# Usage:
#
# UInt(N) - random N-bit number
# UInt(N,V) - Specifically the number V represented in N bits
# UInt(N,V1,V2) - An N-bit number between V1 and V2
#
# Any value of V, V1, or V2 can also be MAXVAL, which will always take the value 2**N-1.
#
class UInt(_Int):
    def validate(self):
        assert self.bitnum > 0
        if self.lower is None: # First use case, random number in bit range
            self.lower = 0
            self.upper = 2 ** self.bitnum - 1
        else:
            if self.lower is MAXVAL:
                self.lower = 2 ** self.bitnum - 1
            if self.upper is None: # Second use case, specifically the value in self.lower
                self.upper = self.lower
            else: # Third use case, value between self.lower and self.upper
                if self.upper is MAXVAL:
                    self.upper = 2 ** self.bitnum - 1

        assert type(self.lower) == type(self.upper) == int
        assert self.lower <= self.upper
        assert self.lower >= 0
        assert 2 ** self.bitnum > self.upper

    def new_value(self):
        bitnum = self.bitnum
        lower = self.lower
        upper = self.upper
        strict = self.strict

        if strict == 1.0:
            return self._randint(lower,upper)
        percent_in_bounds = (upper-lower+1)/(2**bitnum)
        if percent_in_bounds == 1.0:
            return self._randint(lower,upper)

        # low = percent_in_bounds*(-strict) if strict < 0.0 else 0.0
        # high = percent_in_bounds+(1-percent_in_bounds)*strict if strict > 0.0 else 1.0
        # if np.random.uniform(low=low,high=high) <= percent_in_bounds:
        #     return self._randint(lower,upper)

        if np.random.uniform() >= (strict + 1) / 2:
            total_oob = lower + (2**bitnum-1-upper)
            percent_oob_below_bounds = lower/total_oob
            if np.random.uniform() < percent_oob_below_bounds:
                return self._randint(0,lower-1)
            return self._randint(upper+1,2**bitnum-1)
        return self._randint(lower,upper)

class String(DataClass):
    MLparamdict = {
        "strict" : (-1.0,1.0)
        # TODO: add parameter for encodings (see "codecs" library)
    }
    def __new__(self,s,strict=1.0,encoding='ascii'):
        return DataClass.__new__(self,s=s)
    def __init__(self,s,strict=1.0,encoding='ascii'):
        DataClass.__init__(self,strict=strict,encoding=encoding)

    def validate(self):
        assert type(self.s) in [str,bytearray,bytes]

    def new_value(self):
        if self.strict == 1.0:
            return bytes(self.s,self.encoding)
        s = bytearray(self.s,self.encoding)
        indices = np.arange(len(s))
        np.random.shuffle(indices)
        newvals = np.random.randint(0,256,int(len(s)*(-(self.strict-1))/2))
        for i in range(len(newvals)):
            s[indices[i]] = newvals[i]
        return bytes(s)

def Choose(*items,weights=None):
    if weights == None:
        element = items[np.random.randint(0,len(items))]
    else:
        assert len(weights) == len(items)
        dart = np.random.uniform(0.0,sum(weights))
        i = 0
        for w in weights:
            dart -= w
            if dart <= 0.0:
                break
            i += 1
        element = items[i]
    return element

