from Flipside.util.Types import *
from Flipside.util.MagicMethods import OperationsNullDefinedObject
import Flipside.util.Exceptions as Exceptions
import Flipside.Config as Config
import builtins
from collections import MutableSequence, MutableSet, MutableMapping, OrderedDict, defaultdict, ChainMap, namedtuple
import types
import re
import copy

__all__ = [
    "InstanceVariable",
    "ListInstanceVariable",
    "DictInstanceVariable",
    "CachedProperty",
    "Parameter",
    "ListParameter",
    "DictParameter",
    "ConfigParameter",
    "StrictnessConfigParameter",
    "MangleControllerConfigParameter",

    "MPC_AdapterTo",
    "MPC_AdapterFrom",

    "MPC_GetterCallback",
    "MPC_SetterCallback",
    "MPC_DellerCallback",

    "MPC_NonInheriting_GetterCallback",
    "MPC_NonInheriting_SetterCallback",
    "MPC_NonInheriting_DellerCallback",

    "MPC_MandatoryInheritance_GetterCallback",
    "MPC_MandatoryInheritance_SetterCallback",
    "MPC_MandatoryInheritance_DellerCallback",

    "ManagedParameterClass"
]

# Hello, and welcome to the ManagedParameterClass source code! This file has a somewhat intimidating number of lines,
# but a substantial number of them are comment lines, which I hope eases some of your worries... which I assume you
# have, if you've found yourself reading through this file. If you're just here because you're curious, WORD.
#
# Let me help your foray into the mangled mess of my mind with a little overview:
#    - All of the heavy lifting in MPC is done using metaclasses. Google has a lot of informative material on Python
#        metaclasses; I would advise that you feel very comfortable with the concept of Python metaclasses before
#        you explore the rest of this file. I personally spent a LOT of time in Jupyter Notebook and the PyCharm
#        Python Console, exploring the details of how Python handles various obscure edge cases of class construction.
#    - The core concept of MPC is that MPC hooks all accesses of class variables that are defined as VariableAttribute
#        objects (for instance, InstanceVariable or Parameter objects). All VariableAttribute objects are enumerated
#        in a Varspec object, which is an OrderedDict subclass with some additional functionality. Each
#        VariableAttribute object has an optional "typing" and "not_typing" parameter, which is contained in a
#        TypingDatabase object, which contains various sets of TypingAssertion objects.
#    - MPCMeta also handles all functions decorated with the "MPC_" prefix (at least, those defined within this file).
#        These fall into the the following categories:
#           - Adapters: The MPC_AdapterTo and MPC_AdapterFrom decorators declare functions that convert the class
#                in which they're defined to other MPC class types. For instance, a String MPC class might have an
#                MPC_AdapterTo implementation of a function that allows it to be converted to a Bytes MPC class, or
#                a Bytes MPC class might have an MPC_AdapterFrom implementation of a function that allows String
#                objects to be converted to Bytes objects.
#           - Callbacks: The power of MPC really comes into play if the implementer utilizes the callback functions.
#                Normally, any callbacks (which are defined by specifying the MPC_[*]Callback decorator (where [*]
#                is Getter, Setter, or Deller)) are inherited - those callbacks not only apply to every variable
#                access (for accesses of the specified type, get/set/del) for every variable, but they will apply for
#                every variable access (of the specified type) for every variable defined in every subclass. However,
#                there are three special cases:
#                    - If "inherit_callbacks=False" is specified as a non-True value to the class definition (as in
#                         "class Test(ManagedParameterClass, inherit_callbacks=False):"), then most callbacks are not
#                         inherited. However...
#                    - The MPC_NonInheriting_[*]Callback decorators are never inherited regardless of whether or not
#                         "inherit_callbacks" is set to a non-True value.
#                    - The MPC_MandatoryInheritance_[*]Callback decorators are always inherited, regardless of whether
#                         "inherit_callbacks" is set to a non-True value.
#    - Basically, if you have no idea what you're getting into here (which I can definitely empathize with), just start
#        with the __new__ function in ManagedParameterClassMeta and work outwards from there. And email me if you have
#        any trouble or confusion! benegeizmirli at the gmail domain


# todo: add type assertions for functions, both input parameters and return values

# todo: add a flag to optionally optimize with functools? look into the documentation of that...

# todo: add class-based indexing of error messages, e.g. myMPC_instance.MPCParentClass.parent_func("whatever") instead
#       of myMPC_instance.parent_func("whatever")


# ManagedParameterClass objects use this custom _None object to represent the lack of a value in managed instance
# variables, because the instance variables must be able to contain actual None objects without ambiguity.
class _NoneType(FlipsideType, globaltype=True):
    def __repr__(self):
        return "_None"
class _None(FlipsideObject, metaclass=_NoneType, globaltype=True):
    def __repr__(self):
        return "_None"

# These are some things that are defined globally to optimize the _initfunc.
BUILTINS_DIR = set(dir(builtins))

MUTABLE_BUILTINS = set()
for typname in BUILTINS_DIR:
    typ = getattr(builtins, typname)
    if isinstance(typ, type):
        if issubclass(typ, (MutableSequence, MutableSet, MutableMapping)):
            MUTABLE_BUILTINS.add(typ)


# This class holds a mapping of managed instance variable objects, with the attribute name as the key, and the
# InstanceVariable object as the value.
class Varspec(OrderedDict):

    @property
    def args(self):
        ret = OrderedDict()
        for argname, param in self.items():
            if not param.is_kwarg:
                ret[argname] = param
        return ret

    @property
    def kwargs(self):
        ret = OrderedDict()
        for argname, param in self.items():
            if param.is_kwarg:
                ret[argname] = param
        return ret

    def add_variable(self, name, paramobj, allow_overrides=True):
        # If the managed instance variable we are trying to add is already in this varspec, we have some special
        # cases to consider.
        if name in self:
            # If the existing InstanceVariable object is marked as static...
            if self[name].static:
                # And if this InstanceVariable is not the same object reference as the existing InstanceVariable object...
                if self[name] is not paramobj:
                    raise Exceptions.ManagedParameterClass.InstanceVariable.StaticVariableOverrideException(
                        f"The variable {name} cannot be overridden because it is static."
                    )
                # Otherwise, we don't need to do anything, because multiple inheritance is allowed to inherit multiple
                # copies of the same InstanceVariable object - for instance, if a variable is defined in class A,
                # and that class is subclassed by class B(A) and class C(A), the user should be able to define a new
                # class that inherits from both e.g. class D(B,C).
                return
            if not allow_overrides:
                # if the existing paramobj and the new paramobj were both defined in the same class,
                # this is not an override, but just a re-inheritance of the same original InstanceVariable.
                if self[name].defined_in_class is not paramobj.defined_in_class:
                    raise Exceptions.ManagedParameterClass.InstanceVariable.IllegalOverrideException(
                        f"The variable {name} cannot be overridden in this context."
                    )
        self[name] = paramobj

    def __setitem__(self, attribute_name, paramobj):
        assert isinstance(paramobj, InstanceVariable)

        # Inform the InstanceVariable object of its attribute name in its containing class.
        paramobj.attribute_name = attribute_name

        super().__setitem__(attribute_name, paramobj)

    def __deepcopy__(self, memodict):
        return Varspec({k:v for k,v in self.items()})

class TypingAssertion(FlipsideObject):
    # def __init__(self, typ, is_inverse_assertion):
    def __init__(self, typ):
        self._typ = None
        self.typ = typ
        super().__init__()

    def _get_typ(self):
        ret_typ = self._typ
        if ret_typ is None:
            return None
        if isinstance(ret_typ, TypePromise):
            ret_typ = ret_typ.resolve()
            if isinstance(ret_typ, TypePromise):
                return None
            self._typ = ret_typ
        if not isinstance(ret_typ, type):
            raise Exceptions.ManagedParameterClass.InstanceVariable.InvalidTypingSpecification(
                f"{ret_typ} is an invalid typing constraint - typing constraints passed to InstanceVariable objects " +
                f"through the \"typing\" or \"not_typing\" parameters must be type objects or TypePromise objects " +
                f"as given by Flipside.util.Types.get_global_type()."
            )
        return ret_typ
    def _set_typ(self, new_typ):
        self._typ = new_typ
    def _del_typ(self):
        self._typ = None
    typ = property(_get_typ, _set_typ, _del_typ)

    def __hash__(self):
        typ = self._typ
        if isinstance(typ, TypePromise):
            return hash(typ.typename)
        return id(typ)

    def __eq__(self, other):
        typ = self._typ
        othertyp = other._typ
        if isinstance(typ, TypePromise):
            return isinstance(othertyp, TypePromise) and typ.typename == othertyp.typename
        return typ is othertyp


class TypingDatabase(FlipsideObject):
    __slots__ = [
        "is_inverse_assertion",
        "typing_assertions",
        "unresolved_typing_assertions",
        "resolved_typing_set"
    ]
    def __init__(self, raw_typespec, is_inverse_assertion):
        self.is_inverse_assertion = is_inverse_assertion
        self.consume_typespec(raw_typespec)
        super().__init__()

    def consume_typespec(self, raw_typespec):
        if raw_typespec is None:
            self.typing_assertions = frozenset()
            self.unresolved_typing_assertions = set()
            self.resolved_typing_set = set()
            return

        if isinstance(raw_typespec, tuple):
            raw_typespec = list(raw_typespec)
        elif not isinstance(raw_typespec, list):
            raw_typespec = [raw_typespec]

        typing_assertions = frozenset(TypingAssertion(typ) for typ in raw_typespec)
        unresolved_typing_assertions = set()
        resolved_typing_set = set()

        for ta in typing_assertions:
            typing = ta.typ
            if typing is None:
                unresolved_typing_assertions.add(ta)
            else:
                resolved_typing_set.add(typing)

        self.typing_assertions = typing_assertions
        self.unresolved_typing_assertions = unresolved_typing_assertions
        self.resolved_typing_set = resolved_typing_set

    @staticmethod
    def _mpc_instancecheck(obj, typetuple):
        if hasattr(obj, "__mpc_isinstance__"):
            return obj.__mpc_isinstance__(typetuple)
        return isinstance(obj, typetuple)

    def typecheck(self, obj):
        _mpc_instancecheck = self._mpc_instancecheck

        resolved_typing_set = self.resolved_typing_set
        unresolved_typing_assertions = self.unresolved_typing_assertions

    #     if hasattr(obj, "__mpc_isinstance__"):
    #         if obj.__mpc_isinstance__(typ):
    #             return True

        # Cover the most common case first thing, for efficiency
        if len(resolved_typing_set):
            if _mpc_instancecheck(obj, tuple(resolved_typing_set)):
                # If we're a direct typing assertion, then passing this instance check is a good thing, so we return
                # True. If we're an inverse typing assertion, passing this instance check means we fail the typecheck.
                return not self.is_inverse_assertion
        elif not len(unresolved_typing_assertions):
            # We have neither resolved nor unresolved typing assertions - the user has placed no constraints on the
            # typing of this InstanceVariable. Succeed by default.
            return True

        # If we haven't found a typing match in any of the already-resolved typings, then try to find a match in
        # the yet-unresolved typings, moving them over to the resolved_typing_set if they resolve successfully.
        newly_resolved_typings = set()
        for ta in unresolved_typing_assertions.copy():
            ta_typ = ta.typ
            # If the TypingAssertion failed to resolve its type and so still contains a TypePromise, then since we
            # know that the target of the TypePromise must be a globaltype (since TypePromise objects are only
            # returned by Types.get_global_type), there is no way that obj can be an instance of the target of this
            # TypePromise. So, we can just continue trying to resolve the rest of the unresolved_typing_assertions.
            if ta_typ is None:
                continue
            # Naturally, the set operations below modify the set() instances bound to this TypingDatabase.
            unresolved_typing_assertions.remove(ta)
            resolved_typing_set.add(ta_typ)
            newly_resolved_typings.add(ta_typ)

        # Check if the provided object is an instance of any of the newly resolved types.
        if len(newly_resolved_typings) and _mpc_instancecheck(obj, tuple(newly_resolved_typings)):
            # If we're a direct typing assertion, then passing this instance check is a good thing, so we return
            # True. If we're an inverse typing assertion, passing this instance check means we fail the typecheck.
            return not self.is_inverse_assertion

        # Finally, since none of the provided typings have matched, we want to return False if we are a direct
        # typing assertion (the provided object does not match the typing schema), and True if we are an inverse
        # typing assertion (the provided object is not one of the not_types specified in the typing schema).
        return self.is_inverse_assertion

    def __contains__(self, typ):
        return typ in self.resolved_typing_set

    def __repr__(self):
        typenames = ", ".join([repr(typ) if isinstance(typ, TypePromise) else typ.typ.__name__
                               for typ in self.typing_assertions])
        return f"{'Not' if self.is_inverse_assertion else ''}Typing[{typenames}]"


# This is a list subclass that will not recurse copy.deepcopy calls to its contained elements. That is, it returns
# a shallow copy of its contents when a copy.deepcopy call is called on it. This is needed so we don't unnecessarily
# duplicate certain functions contained in InstanceVariable objects.
class NonDeepcopyingList(list):
    def __deepcopy__(self, memodict):
        return NonDeepcopyingList([e for e in self])

# todo: refactor "if not hasattr(...):" type snippets to utilize the third argument of getattr()!

# todo: implement MPCList and MPCDict classes that hook modification functions so they go through validation

# class MPCList(list):
#     def __init__(self, containing_variableattribute, verbosity):
#         self.cva = containing_variableattribute
#         self.verbosity = verbosity
#         super().__init__()
#
#     def append(self, newval):
#         self.cva.validate([newval], self.verbosity)
#         super().append(newval)
#
#     def extend(self, newval):
#         self.cva.validate(newval, self.verbosity)
#         super().extend(newval)
#
#     def insert(self, index, newval):
#         self.cva.validate([newval], self.verbosity)
#         super().insert(index, newval)
#
#     def __setitem__(self, key, newval):
#         self.cva.validate([newval], self.verbosity)
#         super().__setitem__(key, newval)
#
#
# class MPCDict(dict):
#     def __init__(self, containing_variableattribute, verbosity):
#         self.cva = containing_variableattribute
#         self.verbosity = verbosity
#         super().__init__()
#
#     def __setitem__(self, key, newval):
#         self.cva.validate([newval], self.verbosity)
#         super().__setitem__(key, newval)


class VariableAttribute(OperationsNullDefinedObject, FlipsideObject, globaltype=True):

    # If this is None, then the contained data (as checked by the typing and validation_callback arguments etc) is
    # just validated directly - that is, the variable is considered to contain a single element. If data_container
    # is specified as list, then it is expected that the contained data is a list object, and typing/validation_callback
    # will check each element of the contained list instead of just the raw datatype. If data_container is specified
    # as dict, then it will behave similarly, except that it will expect typing to be an iterable containing a number
    # of length-2 tuples - each of these tuples represents the typing for a key-value pair of the dict, and each
    # element in the tuple must be either a discrete type (such as str or int), or a tuple of accepted discrete types.
    # For instance, typing=[(str,int)] , typing=[(str,(str,int))] , typing=[((str,int),(str,int))] , and
    # typing=[(str,int),(int,str)] will all be ok. [NOTE: the list and dict data_container types are currently
    # unimplemented...[
    data_container = None

    _accepted_kwargs = {
        "immutable" : False,
        "static" : False,
        "print_accesses" : False,
        "cached_verbosity" : None,
        "resolved" : False
    }
    __slots__ = [
        "default",
        "typing",
        "not_typing",
        "validation_callback",
        "callbacks",
        "_promises_resolved",
        "__mpc_block_print_access_recursion__",
        "defined_in_class"
    ] + list(_accepted_kwargs.keys())

    def __init__(self,
                 default=_None,
                 typing=None,
                 not_typing=None,
                 validation_callback=None,
                 **kwargs):

        FlipsideObject.__init__(self)

        if self.data_container not in [None, list, dict]:
            raise Exceptions.ManagedParameterClass.InstanceVariable.InvalidDataContainerSpecification(
                f"The specified data container type {self.data_container} is invalid. InstanceVariable subclasses " +
                f"must specify the data_container class attribute as one of [None, list, dict]."
            )

        if self.data_container is None:
            self.typing = TypingDatabase(typing, is_inverse_assertion=False)
            self.not_typing = TypingDatabase(not_typing, is_inverse_assertion=True)
        else:
            # todo: In the future, this framework should support specifying list- or dict-typed VariableAttribute objects
            #       that typecheck with insight into the structure of the contained list or dict object.
            raise NotImplementedError()

        self.validation_callback = validation_callback

        self.callbacks = {
            "getter" : NonDeepcopyingList(),
            "setter" : NonDeepcopyingList(),
            "deller" : NonDeepcopyingList()
        }
        self._defined_in_class = None
        self.attribute_name = None

        # This is necessary because without this, if the __repr__ function of an MPC relies on the value of a managed
        # attribute that is of the object's own type, we enter an infinite recursive loop when printing our __repr__.
        self.__mpc_block_print_access_recursion__ = False

        consumed = set()
        for kwargname, kwargval in kwargs.items():
            if kwargname not in self._accepted_kwargs:
                raise Exceptions.ManagedParameterClass.InstanceVariable.UnrecognizedArgumentException(
                    f"Unrecognized parameter {kwargname} provided to {self.__class__.__name__}. "+
                    f"Accepted parameters are: {list(self._accepted_kwargs.keys())}"
                )
            setattr(self, kwargname, kwargval)
            consumed.add(kwargname)
        for kwargname, kwargdefaultval in self._accepted_kwargs.items():
            if kwargname in consumed:
                continue
            setattr(self, kwargname, kwargdefaultval)

        self.validate(default)
        self.default = self.convert_if_necessary(default)
        self.defined_in_class = None

    # def _convert_raw_typing_to_dict_typing_structure(self, typing, is_inverse_assertion):
    #     err = Exceptions.ManagedParameterClass.InstanceVariable.InvalidTypingSpecification(
    #         f"In dict-based InstanceVariable objects, the typing and not_typing specifications must be " +
    #         f"of the form Iterable[Iterable[(type or Iterable[type, ...]),(type or Iterable[type, ...])], ...]. " +
    #         f"Each inner Iterable (e.g. a list or a tuple) must have length 2, and represents the typing " +
    #         f"specifications applied to the key and to the value, respectively, given an item assignment operation " +
    #         f"performed on the dict-based InstanceVariable."
    #     )
    #     dict_typing = []
    #     if typing is not None:
    #         if not hasattr(typing, "__iter__"):
    #             raise err
    #         for kv_typing_iterable in typing:
    #             if not hasattr(kv_typing_iterable, "__iter__"):
    #                 raise err
    #
    #     self.typing = tuple(dict_typing)

    def convert_if_necessary(self, newval, verbosity=Config.DEFAULT_VERBOSITY):
        # if newval is not _None:
        #     if self.data_container is list and isinstance(newval, list):
        #         mpclist = MPCList(self, verbosity=verbosity)
        #         mpclist.extend(newval)
        #         newval = mpclist
            # elif self.data_container is dict:
            #     assert isinstance(newval, dict)
            #     mpcdict = MPCDict(self, verbosity=verbosity)
            #     for k,v in newval.items():
            #         mpcdict[k] = v
            #     newval = mpcdict
        return newval

    def has_default_value(self):
        return self.default is not _None

    def _raise_typecheck_error(self, obj, verbosity, fatal=False):
        verbosity = 999
        if verbosity < 0:
            raise Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure.TypingConflictException()

        if verbosity > 0:
            typenames_str = repr(self.typing)
            typenames_str = "" if typenames_str == "Typing()" else typenames_str
            nottypenames_str = repr(self.not_typing)
            nottypenames_str = "" if nottypenames_str == "NotTyping()" else nottypenames_str

            typingstr = ",".join(list(filter(None,[typenames_str,nottypenames_str])))

            typepromise_str = ""
            if verbosity > 1:
                has_typepromises = "TypePromise" in typenames_str+nottypenames_str
                if has_typepromises:
                    typepromise_str = "Some of the types in the typing schema were TypePromises which were " + \
                                      "unable to be resolved at the time of this exception. If you are " + \
                                      "certain that the failing object is one of these types, please ensure " + \
                                      "that the classes referenced by the relevant TypePromise objects were " + \
                                      "registered as global types by passing the globaltype=True keyword " + \
                                      "argument to their class constructors."

            defined_in_class_str = ""
            if verbosity > 1:
                if self.defined_in_class is not None:
                    defined_in_class_str = f"This parameter was defined in the class " + \
                                           f"{self.defined_in_class.__name__}."

            verbose_errstr = f"{typingstr}. {defined_in_class_str} {typepromise_str}"
        else:
            verbose_errstr = f". Please increase the verbosity for more details."

        if self.attribute_name is not None:
            prologue = f"The value provided for the \"{self.attribute_name}\" parameter"
        else:
            prologue = f"The value"

        if fatal:
            exc = Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure.InitializationTypingConflictException
        else:
            exc = Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure.TypingConflictException

        raise exc(
            f"{prologue} had type {obj.__class__.__name__}, which conflicts with the variable's typing schema" +
            f"{verbose_errstr}"
        )

    def validate(self, obj, verbosity=Config.DEFAULT_VERBOSITY):
        # If the new value of the object is _None, we don't need to validate it.
        if obj is _None:
            return True

        if self.typing or self.not_typing:
            if not self.typecheck(obj, verbosity):
                self._raise_typecheck_error(obj, verbosity)
        if self.validation_callback:
            if hasattr(self.validation_callback, "__self__"): # if it has this, it is a bound method.
                validation_result = self.validation_callback(self, obj)
            else:
                validation_result = self.validation_callback(obj)
            if not validation_result:
                raise Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure(
                    f"The value {obj} failed the provided validation callback procedure." if self.verbosity >= 0 else ""
                )

        return True

    # def _try_resolve_promises(self, typing_obj):
    #     promises_resolved = True
    #
    #     if self.data_container is dict:
    #         for i in range(len(typing_obj)):
    #             keyvalue_typing_pair = typing_obj[i]
    #             # Iterate through the key typing and the value typing
    #             for j in range(len(keyvalue_typing_pair)):
    #                 key_or_value_typing = keyvalue_typing_pair[j]
    #                 if type(key_or_value_typing) in [list, tuple]:
    #                     for k in range(len(key_or_value_typing)):
    #                         single_type = key_or_value_typing[k]
    #                         if isinstance(single_type, TypePromise):
    #                             key_or_value_typing[k] = single_type.resolve()
    #                         if isinstance(key_or_value_typing[k], TypePromise):
    #                             promises_resolved = False
    #                 else:
    #                     if isinstance(key_or_value_typing, TypePromise):
    #                         keyvalue_typing_pair[j] = key_or_value_typing.resolve()
    #                     if isinstance(keyvalue_typing_pair[j], TypePromise):
    #                         promises_resolved = False
    #     else:
    #         for i in range(len(typing_obj)):
    #             single_type = typing_obj[i]
    #             if isinstance(single_type, TypePromise):
    #                 typing_obj[i] = single_type.resolve()
    #             if isinstance(typing_obj[i], TypePromise):
    #                 promises_resolved = False
    #
    #     return promises_resolved

    # def _obj_isinstance_of_type(self, obj, typ):
    #     if isinstance(typ, TypePromise):
    #         # pass the type check if the type is not yet resolved
    #         return None
    #     if hasattr(obj, "__mpc_isinstance__"):
    #         if obj.__mpc_isinstance__(typ):
    #             return True
    #     else:
    #         if isinstance(obj, typ):
    #             return True
    #     return False

    # def _check_obj_against_typing(self, obj, typing, this_is_a_not_typing_check, verbosity):
    #     if self.data_container in [None, list]:
    #         if self.data_container is list and not isinstance(obj, list):
    #             self._raise_typecheck_error(obj, verbosity)
    #         obj = [obj] if self.data_container is None and not isinstance(obj,list) else obj
    #         for o in obj:
    #             for typ in typing:
    #                 obj_isinstance_of_typ = self._obj_isinstance_of_type(o, typ)
    #                 # if _obj_isinstance_of_type returned None, that means that typ is an unresolved TypePromise object.
    #                 if obj_isinstance_of_typ is None:
    #                     # If this is a not-typing check, then we give the end user the benefit of the doubt, and just
    #                     # continue to check whether any of the further not-typing specifications will invalidate this
    #                     # object's typecheck.
    #                     if this_is_a_not_typing_check:
    #                         continue
    #                     # If this is a regular typing check, then we again give the end user the benefit of the doubt -
    #                     # if there is an unresolved TypePromise in the typing specification, then even if none of the
    #                     # other specified typings match the provided object, since the object could potentially be of
    #                     # the type referenced by the TypePromise, we return True by default.
    #                     else:
    #                         return True
    #                 # If the object was an instance of typ, then if we are doing a not-typing check, we want to return
    #                 # False; otherwise, we want to return True.
    #                 if obj_isinstance_of_typ:
    #                     if this_is_a_not_typing_check:
    #                         self._raise_typecheck_error(obj, verbosity)
    #                     else:
    #                         return True
    #                     # return False if this_is_a_not_typing_check else True
    #     elif self.data_container is dict:
    #         if not isinstance(obj, dict):
    #             self._raise_typecheck_error(obj, verbosity)
    #         for k,v in obj.items():
    #             for ktyping, vtyping in typing:
    #                 if type(ktyping) not in [list, tuple]:
    #                     ktyping = [ktyping]
    #                 for typ in ktyping:
    #                     obj_isinstance_of_typ = self._obj_isinstance_of_type(k, typ)
    #                     # if _obj_isinstance_of_type returned None, that means that typ is an unresolved TypePromise object.
    #                     if obj_isinstance_of_typ is None:
    #                         # If this is a not-typing check, then we give the end user the benefit of the doubt, and just
    #                         # continue to check whether any of the further not-typing specifications will invalidate this
    #                         # object's typecheck.
    #                         if this_is_a_not_typing_check:
    #                             continue
    #                         # If this is a regular typing check, then we again give the end user the benefit of the doubt -
    #                         # if there is an unresolved TypePromise in the typing specification, then even if none of the
    #                         # other specified typings match the provided object, since the object could potentially be of
    #                         # the type referenced by the TypePromise, we return True by default.
    #                         else:
    #                             return True
    #                     # If the object was an instance of typ, then if we are doing a not-typing check, we want to return
    #                     # False; otherwise, we want to return True.
    #                     if obj_isinstance_of_typ:
    #                         if this_is_a_not_typing_check:
    #                             self._raise_typecheck_error(obj, verbosity)
    #                         else:
    #                             return True
    #                         # return False if this_is_a_not_typing_check else True
    #                 if type(vtyping) not in [list, tuple]:
    #                     vtyping = [vtyping]
    #                 for typ in vtyping:
    #                     obj_isinstance_of_typ = self._obj_isinstance_of_type(v, typ)
    #                     # if _obj_isinstance_of_type returned None, that means that typ is an unresolved TypePromise object.
    #                     if obj_isinstance_of_typ is None:
    #                         # If this is a not-typing check, then we give the end user the benefit of the doubt, and just
    #                         # continue to check whether any of the further not-typing specifications will invalidate this
    #                         # object's typecheck.
    #                         if this_is_a_not_typing_check:
    #                             continue
    #                         # If this is a regular typing check, then we again give the end user the benefit of the doubt -
    #                         # if there is an unresolved TypePromise in the typing specification, then even if none of the
    #                         # other specified typings match the provided object, since the object could potentially be of
    #                         # the type referenced by the TypePromise, we return True by default.
    #                         else:
    #                             return True
    #                     # If the object was an instance of typ, then if we are doing a not-typing check, we want to return
    #                     # False; otherwise, we want to return True.
    #                     if obj_isinstance_of_typ:
    #                         if this_is_a_not_typing_check:
    #                             self._raise_typecheck_error(obj, verbosity)
    #                         else:
    #                             return True
    #                         # return False if this_is_a_not_typing_check else True
    #
    #     # If this is a not-typing check, then if none of the not-typings matched the provided object's type, then
    #     # we want to return True by default. If this is a typing check, then if none of the typings matched the
    #     # provided object's type, then we want to return False by default.
    #     if not this_is_a_not_typing_check:
    #         self._raise_typecheck_error(obj, verbosity)
    #     else:
    #         return True
    #     # return this_is_a_not_typing_check


    # # todo: look into replacing this with the typing library for efficiency
    # def typecheck(self, obj, verbosity=Config.DEFAULT_VERBOSITY):
    #     # User has given no constraints on the typing of this object
    #     if not self.typing and not self.not_typing:
    #         return True
    #
    #     # Resolve type promises, e.g. typing=Types.get_global_type("MyWhateverType")
    #     if not self._promises_resolved:
    #         self._promises_resolved = self._try_resolve_promises(self.typing) and self._try_resolve_promises(self.not_typing)
    #
    #     ret = self._check_obj_against_typing(obj, self.typing, False, verbosity=verbosity)
    #
    #     ret = ret and self._check_obj_against_typing(obj, self.not_typing, True, verbosity=verbosity)
    #
    #     return ret


    def typecheck(self, obj, verbosity=Config.DEFAULT_VERBOSITY):
        typing_obj = self.typing
        not_typing_obj = self.not_typing

        typing_check = True
        not_typing_check = True
        if not typing_obj:
            pass
        else:
            typing_check = True if typing_obj is None else typing_obj.typecheck(obj)
            if verbosity >= 2:
                print(f"typing check for {obj} evaluated to {typing_check}. I am {self} and typing was {typing_obj}")
        if not typing_obj:
            pass
        else:
            not_typing_check = True if not_typing_obj is None else not_typing_obj.typecheck(obj)
            if verbosity >= 2:
                print(f"not_typing check for {obj} evaluated to {not_typing_check}. I am {self} and not_typing was {not_typing_obj}")
        return typing_check and not_typing_check

    # this function is just defined to fix those damn static analysis highlights. It's removed right below, for
    # optimization purposes.
    def __getattribute__(self, key):
        return object.__getattribute__(self, key)


del VariableAttribute.__getattribute__


# todo: get this class working!
class PrivateClassVariable(VariableAttribute, globaltype=True):
    pass


# These cannot be passed to a ManagedParameterClass object through the constructor, they are simply
# managed instance variables that will be enumerated in the varspec (and so can be lazy), but not in
# the argspec (and so won't be accepted as arguments to the class constructor).
# todo: implement private attribute
# todo: a fun challenge would be to implement a protected attribute. Maybe using something like a CSRF token?
class InstanceVariable(VariableAttribute, globaltype=True):
    pass


class ListInstanceVariable(InstanceVariable, globaltype=True):
    data_container = list


class DictInstanceVariable(InstanceVariable, globaltype=True):
    data_container = dict


class CachedProperty(InstanceVariable, globaltype=True):
    __slots__ = ["getter", *InstanceVariable.__slots__]
    def __init__(self,
                 getter=None,
                 setter=None,
                 deller=None,
                 default=_None,
                 typing=None,
                 validation_callback=None,
                 **kwargs):
        super().__init__(default, typing, validation_callback, **kwargs)
        self.getter = getter
        self.setter = setter
        self.deller = deller


# These can be passed to a ManagedParameterClass object through the constructor.
class Parameter(InstanceVariable, globaltype=True):
    __slots__ = ["is_kwarg", *InstanceVariable.__slots__]
    def __init__(self,
                 default=_None,
                 typing=None,
                 not_typing=None,
                 validation_callback=None,
                 **kwargs):
        super().__init__(default=default, typing=typing, not_typing=not_typing,
                         validation_callback=validation_callback, **kwargs)
        self.is_kwarg = self.has_default_value()


class ListParameter(Parameter, globaltype=True):
    data_container = list


class DictParameter(Parameter, globaltype=True):
    data_container = dict


class ConfigParameter(Parameter, globaltype=True):
    # we require a default value for all ConfigParameters, so that every DataClass
    # object works out-of-the-box by just specifying the desired value, and also
    # so that all ConfigParameters are kwargs instead of regular args.
    def __init__(self, default, typing=None, not_typing=None, validation_callback=None, **kwargs):
        self.is_kwarg = True
        super().__init__(default=default, typing=typing, not_typing=not_typing,
                         validation_callback=validation_callback, **kwargs)


class StrictnessConfigParameter(ConfigParameter, globaltype=True):
    def __init__(self, default=1.0, **kwargs):
        validation_callback = lambda strictness: -1.0 <= strictness and strictness <= 1.0
        super().__init__(default, typing=[int, float], validation_callback=validation_callback, **kwargs)


class MangleControllerConfigParameter(ConfigParameter, globaltype=True):
    def __init__(self, default, **kwargs):
        # all keys must be strings or None, and all values must be either integers or floats.
        validation_callback=lambda d: all(type(k) in (str, type(None)) and type(v) in (int, float) for k, v in d.items())
        super().__init__(default, typing=[dict], validation_callback=validation_callback, **kwargs)

class Adapter(FlipsideObject):
    def __init__(self, to_or_from, targetclass, adapterfunc):
        self.to_or_from = to_or_from
        self.adapterfunc = adapterfunc
        if isinstance(targetclass, type):
            self._targetclass = targetclass
            self.register_inverse_adapter_binding(targetclass)
            self.targetclassname = targetclass.__name__
        elif isinstance(targetclass, str):
            self._targetclass = get_global_type(targetclass)
            if isinstance(self._targetclass, TypePromise):
                register_type_definition_callback(self._targetclass, self.register_inverse_adapter_binding)
            else:
                self.register_inverse_adapter_binding(self._targetclass)
            self.targetclassname = targetclass
        else:
            raise Exceptions.ManagedParameterClass.Adapters.InvalidAdapterDecoratorTargetSpecificationException(
                f"The argument passed to the MPC_Adapter{to_or_from} decorator must be either the class definition " +
                "of the adapter target, or the string-name of the adapter target (this second case is only allowed " +
                "if the adapter target class was specified with the globaltype=True keyword argument to the class " +
                "constructor)."
            )
        self.adapterfunc_owning_class = None

    def register_inverse_adapter_binding(self, adapter_targetcls):
        adapter_targetcls.inverse_adapter_bindings[self.to_or_from].append(self)

    @property
    def targetclass(self):
        if isinstance(self._targetclass, type):
            return self._targetclass
        if isinstance(self._targetclass, TypePromise):
            self._targetclass = self._targetclass.resolve()
        if isinstance(self._targetclass, TypePromise):
            return None
        return self._targetclass


MPC_decorator_defaults = {
    "__mpc_callback__" : False,
    "__mpc_callback_name__" : None,

    "__mpc_adapter__" : False,
    "__mpc_adapter_name__" : None,

    "__mpc_inheritable__" : False,
    "__mpc_mandatory_inheritance__" : False
}

def MPC_NoArgs_SpecialFunctionDecorator(func, set_attrs=None):
    # First, ensure that we weren't called with unexpected arguments.
    if not callable(func):
        raise Exceptions.ManagedParameterClass.InvalidDecoratorUseException("This decorator takes no arguments.")

    # Then, if special arguments were specified, then override the default attribute values with the new values.
    func_attrs = MPC_decorator_defaults if set_attrs is None else {**MPC_decorator_defaults, **set_attrs}

    # Set all the MPC attributes on the function object, and return it.
    for attrname, attrvalue in func_attrs.items():
        setattr(func, attrname, attrvalue)
    return func

# # This has no use now, but may be useful in the future.
# def MPC_WithArgs_SpecialFunctionDecorator(func, set_attrs=None):
#     # First, ensure that we weren't called with unexpected arguments.
#     if not callable(func):
#         raise Exceptions.ManagedParameterClass.InvalidDecoratorUseException("This decorator takes no arguments.")
#
#     # Then, if special arguments were specified, then override the default attribute values with the new values.
#     func_attrs = MPC_decorator_defaults if set_attrs is None else {**MPC_decorator_defaults, **set_attrs}
#
#     def func_giver(func):
#         # Set all the MPC attributes on the function object, and return it.
#         for attrname, attrvalue in func_attrs.items():
#             setattr(func, attrname, attrvalue)
#         return func
#     return func_giver


def MPC_CallbackBase(func, callback_name, is_inheritable, is_mandatory):
    overridden_attrs = {
        "__mpc_callback__" : True,
        "__mpc_callback_name__" : callback_name,
        "__mpc_inheritable__" : is_inheritable,
        "__mpc_mandatory_inheritance__" : is_mandatory
    }
    return MPC_NoArgs_SpecialFunctionDecorator(func, overridden_attrs)

def MPC_GetterCallback(func): return MPC_CallbackBase(func, "getter", True, False)
def MPC_SetterCallback(func): return MPC_CallbackBase(func, "setter", True, False)
def MPC_DellerCallback(func): return MPC_CallbackBase(func, "deller", True, False)

def MPC_NonInheriting_GetterCallback(func): return MPC_CallbackBase(func, "getter", False, False)
def MPC_NonInheriting_SetterCallback(func): return MPC_CallbackBase(func, "setter", False, False)
def MPC_NonInheriting_DellerCallback(func): return MPC_CallbackBase(func, "deller", False, False)

def MPC_MandatoryInheritance_GetterCallback(func): return MPC_CallbackBase(func, "getter", True, True)
def MPC_MandatoryInheritance_SetterCallback(func): return MPC_CallbackBase(func, "setter", True, True)
def MPC_MandatoryInheritance_DellerCallback(func): return MPC_CallbackBase(func, "deller", True, True)


def MPC_AdapterTo(adapter_target_name_or_classdef):
    def func_giver(func):
        func.__mpc_adapter__ = True
        func.__mpc_adapter_target__ = Adapter("To", adapter_target_name_or_classdef, func)
        return func
    return func_giver

def MPC_AdapterFrom(adapter_target_name_or_classdef):
    def func_giver(func):
        func.__mpc_adapter__ = True
        func.__mpc_adapter_target__ = Adapter("From", adapter_target_name_or_classdef, func)
        return func
    return func_giver


# Returns whether or not the provided object is a ManagedParameterClass object or class definition.
def is_mpc(obj):
    return hasattr(obj, "__mpc__")

class ManagedParameterClassMeta(FlipsideType):

    def __prepare__(name, bases, **kwargs):
        chainmap = ChainMap()
        for base in bases:
            if hasattr(base, "__mpc_chainmap__"):
                chainmap.maps.extend(base.__mpc_chainmap__.maps)
            else:
                chainmap.maps.append(base.__dict__)
        ret = {}
        ret["__mpc_chainmap__"] = chainmap.new_child(ret)
        return ret

    # Enumerate all ManagedParameterClass bases, ordered in the order that they would be discovered by a breadth-
    # first search. Among other things, this is used to determine the calling order for parent classes' __mpc_init__
    # functions.
    @classmethod
    def _breadth_first_enumerate_mpc_bases(mcs, bases):
        ret = []
        baseq = list(bases)
        while len(baseq):
            base = baseq[0]
            baseq = baseq[1:]
            if not is_mpc(base):
                continue
            ret.append(base)
            baseq.extend(list(base.__bases__))
        return ret

    @classmethod
    def resolve_inheritances(mcs, name, bases, attrs, **kwargs):
        original_attrnames = [attrname for attrname in attrs.keys()]

        # First, resolve all inherited callbacks.

        attrs["inherited_callbacks"] = {"getter":[], "setter":[], "deller":[]}
        if "inherit_callbacks" in kwargs and not kwargs["inherit_callbacks"]:
            attrs["inherit_callbacks"] = False
        else:
            attrs["inherit_callbacks"] = True
        for base in bases:
            if is_mpc(base):
                for typ in ["getter", "setter", "deller"]:
                    potentially_inherited_callbacks = [callback for callback in base.mpc_callbacks[typ]
                                                       if callback[1].__mpc_inheritable__]

                    # If we have chosen to not inherit callbacks...
                    if not attrs["inherit_callbacks"]:
                        # Then only take the callbacks that have mandatory inheritance.
                        inherited_callbacks = [callback for callback in potentially_inherited_callbacks
                                               if callback[1].__mpc_mandatory_inheritance__]
                    # If we have chosen to inherit callbacks...
                    else:
                        # Then take all inheritable callbacks.
                        inherited_callbacks = potentially_inherited_callbacks
                    attrs["inherited_callbacks"][typ] = [*attrs["inherited_callbacks"][typ], *inherited_callbacks]

        attrs["mpc_callbacks"] = attrs["inherited_callbacks"].copy()
        for typ in ["getter", "setter", "deller"]:
            attrs["mpc_callbacks"][typ] = attrs["mpc_callbacks"][typ].copy()


        # Then, resolve all inherited adapters.

        attrs["inverse_adapter_bindings"] = {"To":[] , "From":[]}
        attrs["inherited_to_adapters"] = {}
        attrs["inherited_from_adapters"] = {}
        if "inherit_adapters" in kwargs and not kwargs["inherit_adapters"]:
            attrs["inherit_adapters"] = False
        else:
            attrs["inherit_adapters"] = True
            for base in bases:
                if hasattr(base, "mpc_to_adapters"):
                    attrs["inherited_to_adapters"] = {**attrs["inherited_to_adapters"], **base.mpc_to_adapters}
                if hasattr(base, "mpc_from_adapters"):
                    attrs["inherited_from_adapters"] = {**attrs["inherited_from_adapters"], **base.mpc_from_adapters}
        attrs["mpc_to_adapters"] = attrs["inherited_to_adapters"].copy()
        attrs["mpc_from_adapters"] = attrs["inherited_from_adapters"].copy()

        # In this case, the user has instructed this class definition to not inherit any of the
        # base classes' argspec parameters. This means that we do not want to inherit any Parameter
        # objects (except for ConfigParameters), but we want to keep inheriting all other InstanceVariable
        # objects.
        if "inherit_parameters" in kwargs and not kwargs["inherit_parameters"]:
            # First, we initialize the argspec and varspec to get rid of all Parameter inheritances.
            # ConfigParameter and InstanceVariable objects, as well as PrivateClassVariable objects,
            # still get inherited.
            attrs["argspec"] = Varspec()
            attrs["varspec"] = Varspec()
            for base in bases:
                if hasattr(base, "__mpc__"):
                    # We want all InstanceVariable objects that are not Parameters. However, we want to
                    # continue inheriting ConfigParameter and PrivateClassVariable objects.
                    for name, varobj in copy.deepcopy(base.varspec).items():
                        # PrivateClassVariable objects are never inherited, because by definition, they are private
                        # so their subclasses cannot use them.
                        if isinstance(varobj, PrivateClassVariable):
                            continue

                        # Parameter objects are not inherited, as the user specified inherit_parameters=False.
                        if isinstance(varobj, Parameter):
                            # However, ConfigParameter objects are still inherited, because the subclass is still an
                            # instance of the current class, and the same configuration options should apply.
                            if isinstance(varobj, ConfigParameter):
                                attrs["argspec"].add_variable(name, varobj, allow_overrides=False)
                            else:
                                continue

                        attrs["varspec"].add_variable(name, varobj, allow_overrides=False)

            do_redefine = "parameters"

        # In this case, we inherit none of the InstanceVariable objects from the parent classes.
        elif "inherit_variables" in kwargs and not kwargs["inherit_variables"]:
            attrs["argspec"] = Varspec()
            attrs["varspec"] = Varspec()
            do_redefine = "variables"

        # Otherwise, we inherit all InstanceVariable objects defined in the base classes.
        else:
            do_redefine = None

            attrs["argspec"] = Varspec()
            attrs["varspec"] = Varspec()
            for base in bases:
                if hasattr(base, "__mpc__"):
                    for varname, var in copy.deepcopy(base.varspec).items():
                        if isinstance(var, PrivateClassVariable):
                            do_redefine = "privateclassvariables"
                            continue
                        if isinstance(var, Parameter):
                            attrs["argspec"].add_variable(varname, var, allow_overrides=False)
                        attrs["varspec"].add_variable(varname, var, allow_overrides=False)


        # At this point, all relevant base class InstanceVariable definitions should be consumed
        # into the argspec and varspec keys of attrs. However, what happens to the attributes that
        # were not inherited?
        #
        # Since non-inherited InstanceVariables do not have a definition specific to this class
        # definition, and since __getattribute__ performs an attribute name lookup on the base
        # classes if it can't find the attribute locally, this means that, if one of the bases
        # has a argument "var" in its varspec, it will have a property object bound to the "var"
        # attribute name in the parent class definition, which will be returned by __getattribute__.
        # This is bad because the give_[getter/setter/deller] functions depend on both a) "var"
        # in the varspec and b) the _var attribute existing in the current class instance!
        #
        # As far as I can see, there are three potential solutions to this problem:
        #    1. We could define our own "var" attribute in this class definition, so that
        #          __getattribute__ returns that instead of doing a base lookup. The "var"
        #          attribute here would be a variable that holds some value, for instance
        #          some exception instance like UninitializedVariable() or something.
        #    2. We could define our own "var" property in this class definition, so that
        #          __getattribute__ returns that instead of doing a base lookup. The "var"
        #          attribute here would be a property object that trivially proxies the
        #          "_var" attribute.
        #    3. We could override __getattr__ or __getattribute__ to not search the bases
        #          when looking for those uninherited attributes.
        #
        # Solution 1 is the easiest, but will be messy to the end user in terms of the errors
        # they receive being obscure. Solution 2 is a bit harder to implement, but will be
        # fairly straightforward for the user since a missing attribute access will still
        # raise an AttributeError. Solution 3 is ideal, but it may negatively affect
        # performance, and it is the most difficult one to implement. Here I choose to go
        # with solution 2, since it seems to be a good compromise between good design and
        # ease of implementation.
        if do_redefine:
            # First, we enumerate the variables that need to be redefined in this class definition:
            redefine = defaultdict(list)

            # If we're just trying to redefine all PrivateClassVariable objects, then simply enumerate
            # all PrivateClassVariable objects into the redefine mapping.
            if do_redefine == "privateclassvariables":
                for base in bases:
                    if hasattr(base, "__mpc__"):
                        for varname, var in base.varspec.items():
                            if isinstance(var, PrivateClassVariable):
                                redefine[varname].append(var)

            # Otherwise, if we're trying to redefine all InstanceVariable objects or all Parameter objects,
            # enumerate all potentially relevant objects into the redefine mapping, then delete the ones that
            # are still present, since they must be worth keeping.
            else:
                redefine_varspec_name = "varspec" if do_redefine == "variables" else "argspec"
                for base in bases:
                    if hasattr(base, "__mpc__"):
                        for varname, var in getattr(base,redefine_varspec_name).items():
                            redefine[varname].append(var)
                for varname, var in attrs[redefine_varspec_name].items():
                    del redefine[varname]

            # Next, we check if any of the non-inherited variables were static. If they were, then it
            # is disallowed to prevent them from being inherited.
            for varname, varlist in redefine.items():
                for var in varlist:
                    if var.static:
                        raise Exceptions.ManagedParameterClass.InstanceVariable.StaticVariableOverrideException(
                            f"Class {name} disallowed the inheriting of the attribute {varname}. This was illegal "+
                            f"because the attribute was declared to be static by the parent class {var.defined_in_class}."
                        )

            # Finally, we define a trivial property object for each non-inherited attribute and bind it to
            # the property name.
            for propname in redefine:
                def raiser(self, *args):
                    raise AttributeError(f"attribute '{propname}' was not inherited from this class' bases")
                prop = property(raiser, raiser, raiser)
                attrs[propname] = attrs[f"_{propname}"] = prop

        # now that all inheritances are properly merged into the current object, we can check if any of the
        # new attributes defined in this class definition conflict with any static InstanceVariables defined
        # in the parent classes.
        for varname, paramobj in attrs["varspec"].items():
            if paramobj.static:
                if varname in original_attrnames:
                    raise Exceptions.ManagedParameterClass.InstanceVariable.StaticVariableOverrideException(
                        f"The variable {varname}, inherited from {paramobj.defined_in_class}, cannot be overridden " +
                        f"in the class {name} because it was declared as static."
                    )

        return attrs

    @staticmethod
    def _initfunc(self, *args, **kwargs):

        for initfunc in self.__mpc_non_mpc_initfuncs__:
            initfunc(self, *args, **kwargs)

        if len(args)+len(kwargs) > len(self.argspec):
            if len(self.argspec):
                valid_arguments_str = f"valid arguments are {list(self.argspec.keys())}."
            else:
                valid_arguments_str = "the class does not take any arguments."

            raise Exceptions.ManagedParameterClass.InitArgumentHandlingException(
                f"Too many arguments passed to class {self.__class__.__name__} - {valid_arguments_str}"
                if self.verbosity >= 0 else ""
            )

        for varname, var in self.varspec.items():

            # we need to manually assign the default values so that they
            # can be accessed before their value is explicitly assigned.
            if var.has_default_value():
                # If we just set attrs["_"+varname] = var.default, this will work for immutable types, but not
                # for mutable types. Declaring an InstanceVariable in the class definition of a ManagedParameterClass
                # object purports to replace the following pattern:
                #    class test:
                #        def __init__(self):
                #            self.a = {}
                # with the following:
                #    class test(ManagedParameterClass):
                #        a = InstanceVariable({})
                # however, the second example above actually emulates the behavior of the following:
                #    class test:
                #        def __init__(self, a={}):
                #            self.a = a
                # This is different from the intended outcome for a very subtle reason - the mutable default parameter
                # passed to __init__ is assigned to self.a in both this class and any subclasses. Take the following
                # example code:
                #    class test2(test): pass
                #    t = test()
                #    t2 = test2()
                #    t.a["foo"] = "bar"
                # At this point, if test was defined as the first class definition above, then t2.a would still be an
                # empty dictionary. But, if test was defined as the third class definition above, then t2.a would now
                # be {"foo":"bar"}. This is because the reference does not change - the default value is mutable and
                # both t.a and t2.a point to the same dict object.
                #
                # I assume that the user basically never wants to pass the mutable object by reference as in the third
                # class definition above, and instead that they clearly meant something more like the first class
                # definition above. So, I deepcopy the default argument value if it is mutable.
                default = var.default
                default_type = default.__class__
                default_typename = default_type.__name__
                default_type_is_builtin_type = default_typename in BUILTINS_DIR and default_type is getattr(builtins, default_typename)

                if default_type_is_builtin_type:
                    is_mutable = default_type in MUTABLE_BUILTINS
                else: # we're dealing with a user-defined type
                    is_mutable = True

                if is_mutable:
                    # if we're dealing with a builtin type, we can just pass the original object to the type's
                    # constructor for a quick duplication (e.g. list, dict, bytes, etc)
                    if default_type_is_builtin_type:
                        new_value = default_type(default)
                    # otherwise, we need to bring out the big guns.
                    else:
                        new_value = copy.deepcopy(default)
                else:
                    new_value = default # immutable objects will not change so we can do this just fine

                setattr(self,"_"+varname,new_value)
            else:
                setattr(self,"_"+varname,_None)

        # These are for the __repr__ function to output more meaningful strings.
        self.mpc_display_args = []
        self.mpc_display_kwargs = OrderedDict()

        handled = {argname:False for argname in self.argspec}
        for i, argname in enumerate(self.argspec):
            if i<len(args):
                setattr(self, argname, args[i])
                self.mpc_display_args.append(args[i])
                handled[argname] = True
            else:
                break
        for argname, argvalue in kwargs.items():
            if handled[argname]:
                raise Exceptions.ManagedParameterClass.InitArgumentHandlingException(
                    f"Multiple values defined for argument {argname}"
                )
            setattr(self, argname, argvalue)
            self.mpc_display_kwargs[argname] = argvalue
            handled[argname] = True

        for argname, param in self.argspec.items():
            if not handled[argname]:
                if param.is_kwarg:
                    setattr(self, argname, param.default)
                else:
                    raise Exceptions.ManagedParameterClass.InitArgumentHandlingException(
                        f"Argument {argname} does not have a default value, and was not assigned a value."
                    )

        if hasattr(self, "__mpc_init__"):
            self.__mpc_init__()
            for base in self.__mpc_bases__:
                if hasattr(base, "__mpc_init__"):
                    if base.__mpc_init__ is not self.__mpc_init__:
                        base.__mpc_init__(self)


    def __new__(mcs, name, bases, attrs, **kwargs):

        # First, we ensure that the implementer did not accidentally implement an __init__ function instead of placing
        # their post-instantiation code in the __mpc_init__ function as required by MPC. We exclude
        # _ManagedParameterClass from this constraint because we put the useless __init__ function in there to satisfy
        # static analyzers.
        if "__init__" in attrs and name != "_ManagedParameterClass":
            if "__mpc_python_init_ok__" not in attrs or not attrs["__mpc_python_init_ok__"]:
                raise Exceptions.ManagedParameterClass.InitDisallowedInMPCImplementationsException(
                    "__init__ cannot be used in MPC implementations! Instead, declare the instance variables in the " +
                    "class definition and implement __mpc_init__(self). If you are *absolutely sure* you want to use " +
                    "an __init__ function, for instance if you are doing multiple-inheritance with an object that " +
                    "needs the presence of an __init__ function to work properly, then specify the " +
                    "\"__mpc_python_init_ok__ = True\" flag in the class definition. And please remember to call " +
                    "super().__init__(*args, **kwargs) at the beginning, if you want 1) the default values to be " +
                    "applied to your InstanceVariable objects, 2) your calling-arguments to be saved for " +
                    "pretty-printing of the class instance, and 3) the __mpc_init__ function and the __mpc_init__ " +
                    "functions of all parent classes to be called."
                )
        else:
            for base in bases:
                if getattr(base, "__mpc_python_init_ok__", False):
                    break
            else:
                attrs["__init__"] = mcs._initfunc

        # For all callable attributes of this class, mark the class name that they were defined in
        for attr in filter(lambda attr: isinstance(attr, types.FunctionType), attrs.values()):
            attr.__mpc_defined_in_class_name__ = name

        # If this MPC is inheriting from a non-MPC object, then we want to honor any __init__ functions defined in
        # those bases.
        attrs["__mpc_non_mpc_initfuncs__"] = []
        # First, add all non-MPC initfuncs that might have been defined in the parent MPCs or their parent classes.
        for base in bases:
            if hasattr(base, "__mpc__"):
                attrs["__mpc_non_mpc_initfuncs__"].extend(base.__mpc_non_mpc_initfuncs__)
            # If we're inheriting from a non-MPC class, add that to the list of non-MPC __init__ functions we need
            # to call.
            else:
                # If it's just a default __init__ function, then ignore it.
                if not (base.__init__ is object.__init__):
                    attrs["__mpc_non_mpc_initfuncs__"].append(base.__init__)

        if Config.ManagedParameterClass.NEUTER_PRIVATE_VARIABLE_FUNCTIONALITY:
            # cull the appended classname prefixes from any "private" attributes (i.e., attributes starting with two
            # underscores, and not ending with two underscores). We don't want that in our framework.
            modify = {}
            cull_prefix = f"_{name}"
            for attrname, attr in attrs.items():
                if attrname.startswith(cull_prefix):
                    modify[attrname] = attrname[len(cull_prefix):]
            for oldattrname, newattrname in modify.items():
                attrs[newattrname] = attrs[oldattrname]
                del attrs[oldattrname]

        if not len(bases):
            bases = (object, )

        # The __mpc_bases__ attribute contains a breadth-first enumeration of all ManagedParameterClass bases of this
        # object. It is primarily used to enumerate the __mpc_meta_new_callback__'s below. We put the mpc_bases in an
        # OrderedDict because Python lacks a built-in OrderedSet class :(
        mpc_bases = OrderedDict()
        attrs["__mpc_bases__"] = mpc_bases
        for base in mcs._breadth_first_enumerate_mpc_bases(bases):
            mpc_bases[base] = True

        # Resolve any inherited callbacks, instance variables, etc.
        mcs.resolve_inheritances(name, bases, attrs, **kwargs)

        # The _do___new___stuff function returns a list of instance variables defined in this class definition,
        # because after we create the actual class definition object, each of these instance variable objects
        # will need to know the class definition object in which they were defined. This is done towards the end
        # of this __new__ function.
        variableattributes_defined_in_this_class_definition = mcs._do___new___stuff(attrs)

        # The __mpc_meta_new_callback__ static method, if defined in the class definition, is called here. This allows
        # MPC implementations to control their own class' construction, without having to deal with subclassing the
        # ManagedParameterClassMeta metaclass.
        if "__mpc_meta_new_callback__" in attrs:
            # Instead of calling the method directly, we call the function contained in its __func__ attribute, because
            # we want the caller to be able to define the class without adding a @staticmethod decorator before it.
            attrs["__mpc_meta_new_callback__"].__func__(mcs, name, bases, attrs, **kwargs)
        for base in attrs["__mpc_bases__"].keys():
            # by using __dict__ instead of __dir__, we only get the functions that are specified
            # in this specific class definition, instead of those that may be inherited from base
            # classes.
            if "__mpc_meta_new_callback__" in base.__dict__:
                base.__mpc_meta_new_callback__(mcs, name, bases, attrs, **kwargs)

        # this does two things: firstly it significantly speeds up the MPC objects' attribute accesses, including
        # the implicit accesses performed by the property access hooks. Secondly, it blocks the user from using any
        # instance variables not specified through the MPC VariableAttribute interface, forcing implementations to
        # only use managed attributes, improving readability and more thoroughly enforcing the management contract.
        # With this defined, the only way for an MPC subclass to interact with instance variables is through
        # declaring them as VariableAttributes!
        if Config.ManagedParameterClass.ENABLE_SLOTS_OPTIMIZATION:
            attrs["__mpc_non_mpc_slots__"] = []
            for base in bases:
                if hasattr(base, "__mpc_non_mpc_slots__"):
                    attrs["__mpc_non_mpc_slots__"].extend(base.__mpc_non_mpc_slots__)

            # We only need these two variables in the __slots__ - the rest of them are either defined earlier in
            # __new__ and so are class variables as far as the Python class constructor is concerned. These two need
            # to be placed in __slots__ because they are populated upon instantiation of the class object.
            __slots__ = set(["mpc_display_args", "mpc_display_kwargs"]+attrs["__mpc_non_mpc_slots__"])

        ret = super().__new__(mcs, name, bases, attrs, **kwargs)

        if "__mpc_print_accesses__" in attrs:
            if type(ret.__mpc_print_accesses__) not in [list,tuple]:
                ret.__mpc_print_accesses__ = [ret.__mpc_print_accesses__]
            for access_print_attrname in ret.__mpc_print_accesses__:
                if not isinstance(access_print_attrname, str):
                    raise Exceptions.ManagedParameterClass.PrintAccessesAttributeNameException(
                        "The attribute names defined in __mpc_print_accesses__ must be strings, found " +
                        f"{type(access_print_attrname)} instead."
                    )
                ret.varspec[access_print_attrname].print_accesses = True

        for adaptername, adapter in list(attrs["mpc_to_adapters"].items())+list(attrs["mpc_from_adapters"].items()):
            if adapter.adapterfunc_owning_class is None:
                adapter.adapterfunc_owning_class = ret

        for typ in ["getter", "setter", "deller"]:
            for i in range(len(attrs["mpc_callbacks"][typ])):
                cls, func = attrs["mpc_callbacks"][typ][i]
                if cls is None:
                    attrs["mpc_callbacks"][typ][i] = (ret, func)

        for variableattribute in variableattributes_defined_in_this_class_definition:
            variableattribute.defined_in_class = ret
        return ret

    @classmethod
    def _do___new___stuff(mcs, attrs):

        variableattributes_defined_in_this_class_definition = mcs.consume_parameters(attrs)

        varspec = attrs["varspec"]

        for varname, var in varspec.items():
            if isinstance(var, get_global_type("CachedProperty")):
                attrs[varname] = property(
                    mcs.give_cached_getter(varname, var.getter, attrs),
                    mcs.give_cached_setter(varname, var.setter, attrs),
                    mcs.give_cached_deller(varname, var.deller, attrs)
                )
            else:
                attrs[varname] = property(
                    mcs.give_getter(varname, attrs),
                    mcs.give_setter(varname, attrs),
                    mcs.give_deller(varname, attrs)
                )
        return variableattributes_defined_in_this_class_definition

    @classmethod
    def consume_parameters(mcs, attrs):
        variableattributes_defined_in_this_class_definition = []

        argspec = attrs["argspec"]
        varspec = attrs["varspec"]

        remove = []
        for attrname, attr in attrs.items():
            if callable(attr) and hasattr(attr, "__mpc_callback__") and attr.__mpc_callback__:
                typ = attr.__mpc_callback_name__
                # This None will be replaced with the instantiated class definition
                attrs["mpc_callbacks"][typ].insert(0, (None, attr))

        for attrname, attr in attrs.items():
            if callable(attr):
                if hasattr(attr, "__mpc_adapter__") and attr.__mpc_adapter__:
                    adapter = getattr(attr, "__mpc_adapter_target__")
                    adapterdict = attrs["mpc_to_adapters"] if adapter.to_or_from == "To" else attrs["mpc_from_adapters"]
                    adapterdict[adapter.targetclassname] = adapter

            if not isinstance(attr, InstanceVariable):
                if attrname in argspec:
                    del argspec[attrname]
                if attrname in varspec:
                    del varspec[attrname]
                continue

            # At this point, because of resolve_inheritances, attrs["mpc_callbacks"] contains a dict with all of the
            # getter, setter, and deller callbacks currently valid for this class definition. We want them all to
            # apply to this InstanceVariable object.
            for typ in ["getter", "setter", "deller"]:
                attr.callbacks[typ].extend(attrs["mpc_callbacks"][typ])
            variableattributes_defined_in_this_class_definition.append(attr)
            varspec[attrname] = attr
            if isinstance(attr, Parameter):
                argspec[attrname] = attr
            else:
                if attrname in argspec:
                    del argspec[attrname]
            remove.append(attrname)
        for r in remove:
            del attrs[r]

        # Reorganize the argspec so that the ConfigParameter objects are all at the end
        reorder = [
            attrname for attrname, paramobj in argspec.items()
            if isinstance(paramobj, ConfigParameter)
        ]
        for attrname in reorder:
            argspec.move_to_end(attrname)
        return variableattributes_defined_in_this_class_definition

    @staticmethod
    def validate(operation_name, self, paramobj, attrname, ret, changes):
        if not len(changes):
            finalvalue = ret
        else:
            _, finalvalue = changes[-1]
        try:
            paramobj.validate(finalvalue, self.verbosity)
        except Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure as e:
            errmsg = f"Variable {attrname} failed its validation in the {operation_name}."
            if finalvalue is not ret:
                def add_object_to_errstr(obj, clsname="original"):
                    global errmsg
                    try:
                        errmsg += f"\n   {clsname} : {obj}"
                    except:
                        errmsg += f"\n   {clsname} : {type(obj)}"
                        errmsg += " [error calling __repr__ on the object, so only its type is displayed]"
                errmsg += f"\nIts value was modified, in order, by the following callbacks:"
                add_object_to_errstr(ret)
                newret = ret
                for cls, newvalue in changes.items():
                    if newvalue is not newret:
                        add_object_to_errstr(newvalue, cls.__name__)
                    newret = newvalue
            raise type(e)(errmsg) from e

    # We need to define this because the target of a setvalue operation can be anything, including None or
    # the custom _None we use everywhere else
    class _print_access_Nonetype:
        pass
    @staticmethod
    def print_access(self, action_name, attrname, setvalue=_print_access_Nonetype):
        # We need to disable the variable's print_accesses while printing it, to avoid infinite recursion
        # if the variable's __repr__ relies on the value of the variable
        self.varspec[attrname].__mpc_block_print_access_recursion__ = True

        if setvalue is ManagedParameterClass._print_access_Nonetype:
            setvalue_str = ""
        else:
            setvalue_str = f" = {repr(setvalue)}"

        mro_index = -1
        original_reprfunc = self.__repr__
        self_reprfunc = original_reprfunc
        if self.verbosity > 0:
            selfrepr = None # This is greyed out in my IDE even though it's used in the print statement below?
            errstr = ""
            while True:
                try:
                    selfrepr = self_reprfunc()
                    break
                except Exceptions.ManagedParameterClass.InstanceVariable.UnassignedValueException:
                    mro_index += 1
                    new_repr_base = self.__class__.__mro__[mro_index]
                    if new_repr_base is object:
                        raise # If we can't even do object.__repr__ of this instance, there's something very wrong.
                    self_reprfunc = super(new_repr_base,self).__repr__
                    if self.verbosity > 1:
                        errstr = f" [Error in {original_reprfunc.__func__.__qualname__}, " + \
                                 f"falling back to {self_reprfunc.__func__.__qualname__}]"
            selfstr = f"( self: {selfrepr}{errstr} )"
        else:
            selfstr = ""

        printstr = f"{action_name} self.{attrname}{setvalue_str}   {selfstr}"
        print(printstr)

        self.varspec[attrname].__mpc_block_print_access_recursion__ = False

    @classmethod
    def do_preliminary_stuff(mcs, self, action_name, attrname, varobj, setvalue=_print_access_Nonetype):
        if (varobj.print_accesses or self.verbosity > 0) and not varobj.__mpc_block_print_access_recursion__:
            mcs.print_access(self, action_name, attrname, setvalue)
        if setvalue is not ManagedParameterClass._print_access_Nonetype:
            return varobj.convert_if_necessary(setvalue, self.verbosity)

    @classmethod
    def give_getter(mcs, attrname, attrs):
        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        callbacks = paramobj.callbacks["getter"]

        def getter(self):
            mcs.do_preliminary_stuff(self, "get", attrname, paramobj)
            ret = getattr(self, _attrname)
            if ret is _None:
                err = Exceptions.ManagedParameterClass.InstanceVariable.UnassignedValueException(
                    f"The managed attribute \"{attrname}\" has no default value, "+
                    "so its value cannot be accessed before it is assigned a value."
                )
                err.attrname = attrname
                raise err
            newret = ret
            changes = []
            for cls, callback in callbacks:
                newret = callback(self, attrname, newret)
                changes.append((cls, newret))

            # todo: look into potentially removing this for performance gains, lean on validation done in setter instead
            mcs.validate("getter", self, paramobj, attrname, ret, changes)
            return newret
        return getter

    @classmethod
    def give_setter(mcs, attrname, attrs):
        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        callbacks = paramobj.callbacks["setter"]

        def setter(self, newval):
            newval = mcs.do_preliminary_stuff(self, "set", attrname, paramobj, newval)
            if self.varspec[attrname].immutable and not getattr(self, _attrname) is _None:
                raise Exceptions.ManagedParameterClass.InstanceVariable.ImmutableVariableModificationException(
                    f"Cannot reassign the value of the immutable variable {attrname}"
                )

            newnewval = newval
            changes = []
            for cls, callback in callbacks:
                newnewval = callback(self, attrname, newnewval)
                changes.append((cls, newnewval))

            mcs.validate("setter", self, paramobj, attrname, newval, changes)
            setattr(self, _attrname, newnewval)

        return setter

    @classmethod
    def give_deller(mcs, attrname, attrs):
        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        callbacks = paramobj.callbacks["deller"]

        def deller(self):
            mcs.do_preliminary_stuff(self, "del", attrname, paramobj)
            if self.varspec[attrname].immutable and not getattr(self, _attrname) is _None:
                raise Exceptions.ManagedParameterClass.InstanceVariable.ImmutableVariableModificationException(
                    f"Cannot delete the value of the immutable variable {attrname}"
                )
            for cls, callback in callbacks:
                callback(self, attrname)

            setattr(self, _attrname, _None)

        return deller

    @classmethod
    def give_cached_getter(mcs, attrname, getterfunc, attrs):
        if getterfunc is None:
            return mcs.give_getter(attrname,attrs)

        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        mcs_getterfunc = mcs.give_getter(attrname, attrs)
        mcs_setterfunc = mcs.give_setter(attrname, attrs)

        def getter(self):
            mcs.do_preliminary_stuff(self, "get CachedProperty", attrname, paramobj)
            ret = getattr(self, _attrname)
            if ret is _None:
                if self.varspec[attrname].print_accesses or self.verbosity > 1:
                    print(f"running getter function for cached parameter {attrname}...")
                try:
                    if hasattr(getterfunc, "__self__"): # If it has this, it is a bound method.
                        ret = getterfunc()
                    else:
                        ret = getterfunc(self)
                except Exception as e:
                    raise Exceptions.ManagedParameterClass.InstanceVariable.UnassignedValueException(
                        f"Failed to generate a new value for the CachedProperty {attrname}"
                    ) from e
                mcs_setterfunc(self, ret)
            return mcs_getterfunc(self)
        return getter

    @classmethod
    def give_cached_setter(mcs, attrname, setterfunc, attrs):
        if setterfunc is None:
            return mcs.give_setter(attrname, attrs)

        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        mcs_setterfunc = mcs.give_setter(attrname, attrs)

        def setter(self,newval):
            mcs.do_preliminary_stuff(self, "set CachedProperty", attrname, paramobj, newval)
            if hasattr(setterfunc, "__self__"): # If it has this, it is a bound method.
                newval = setterfunc(newval)
            else:
                newval = setterfunc(self, newval)
            return mcs_setterfunc(self, newval)
        return setter


    @classmethod
    def give_cached_deller(mcs, attrname, dellerfunc, attrs):
        if dellerfunc is None:
            return mcs.give_deller(attrname, attrs)

        _attrname = "_{}".format(attrname)
        paramobj = attrs["varspec"][attrname]
        mcs_dellerfunc = mcs.give_deller(attrname, attrs)

        def deller(self):
            mcs.do_preliminary_stuff(self, "del CachedProperty", attrname, paramobj)
            if hasattr(dellerfunc, "__self__"): # If it has this, it is a bound method.
                dellerfunc()
            else:
                dellerfunc(self)
            return mcs_dellerfunc(self)
        return deller


_private_attribute_pattern = re.compile(r"^_[^_].*(__.+_?)$")


class _ManagedParameterClass(FlipsideObject, metaclass=ManagedParameterClassMeta):
    __mpc__ = True

    synchronize_child_verbosities = Config.ManagedParameterClass.DEFAULT_SYNCHRONIZE_CHILD_VERBOSITIES

    # todo: finish this so that adapters can figure out an adaption route that will let them hop multiple adapters,
    #       e.g. if A has an adapter to cast to B, and C has an adapter to cast from B, one should be able to cast A to C
    # def _breadth_first_adapter_tree_search(self,
    #                                        instance,
    #                                        cls,
    #                                        search_from_instance_towards_class=True):
    #     already_searched = set()
    #
    #     ret = []
    #     if search_from_instance_towards_class:
    #         # can I cast directly to cls
    #         # is cls in the set of adapters that can cast directly from me
    #         # add all those to the queue and repeat
    #         pass

    # @staticmethod
    # def __mpc_meta_new_callback__(mcs, name, bases, attrs, **kwargs):
    #     VerbosityInterface._verbosity_mpc_meta_callback(name, bases, attrs)

    def cast_to(self, otherclass, *args, **kwargs):
        classname = otherclass.__name__
        try:
            adapter = self.mpc_to_adapters[classname]
        except KeyError:
            raise Exceptions.ManagedParameterClass.Adapters.MissingAdapterException(
                f"Could not find any adapter or combination of adapters to cast {self.__class__.__qualname__} to " +
                f"{classname}." if self.verbosity >= 0 else ""
            )
        ret = adapter.adapterfunc(self, *args, **kwargs)
        if type(ret) != otherclass:
            raise Exceptions.ManagedParameterClass.Adapters.InvalidAdapterReturnValueException(
                f"The adapter {adapter.adapterfunc.__qualname__} was expected to return an instance of type " +
                f"{classname}, but instead returned an instance of type {ret.__class__.__qualname__}."
                if self.verbosity >= 0 else ""
            )
        return ret

    @classmethod
    def cast_from(cls, otherinstance, *args, **kwargs):
        classname = otherinstance.__class__.__name__
        try:
            adapter = cls.mpc_from_adapters[classname]
        except KeyError:
            raise Exceptions.ManagedParameterClass.Adapters.MissingAdapterException(
                f"Could not find any adapter or combination of adapters to cast to {cls.__qualname__} from {classname}."
            )
        ret = adapter.adapterfunc(otherinstance, *args, **kwargs)
        if type(ret) != cls:
            raise Exceptions.ManagedParameterClass.Adapters.InvalidAdapterReturnValueException(
                f"The adapter {adapter.adapterfunc.__qualname__} was expected to return an instance of type {cls}, " +
                f"but instead returned an instance of type {ret.__class__.__qualname__}."
            )
        return ret

    def attribute_resolved(self, variablename):
        return getattr(self, f"_{variablename}") is not _None

    def __repr__(self, suppress_errors=True):
        args = self.mpc_display_args
        kwargs = self.mpc_display_kwargs
        argstrs = []
        for i in range(len(args)):
            try:
                valuestr = f"{args[i]}"
            except Exception as e:
                if suppress_errors:
                    valuestr = f"[Error displaying value of {list(self.argspec.keys())[i]}]"
                else:
                    raise
            argstrs.append(valuestr)
        kwargstrs = []
        for i in range(len(kwargs)):
            key,value = kwargs[list(kwargs.keys())[i]]
            try:
                valuestr = f"{key}={value}"
            except Exception as e:
                if suppress_errors:
                    valuestr = f"[Error displaying value of {key}]"
                else:
                    raise
            kwargstrs.append(valuestr)
        argstring = ", ".join(argstrs)
        kwargstring = ", ".join(kwargstrs)
        ret = "{}({})".format(self.__class__.__name__.rstrip("_"),
                              ", ".join(list(filter(None, [argstring, kwargstring]))))
        return ret

    # This is an overridden __getattribute__ that removes Python's default private variable functionality, where
    # __myvar is only accessible as __myvar by functions in that same class definition since it is saved as
    # __[class name]_myvar in the object's __dict__. This slows the class down substantially, so I'm removing it
    # for now - see right below this class definition where this function is deleted from the class definition.
    # However, I'm keeping it in the body of this class definition because the static analysis gods get very upset
    # if I do not. This functionality can be re-enabled by modifying the NEUTER_PRIVATE_VARIABLE_FUNCTIONALITY
    # setting in Config.py.
    def __getattribute__(self, key):
        global _private_attribute_pattern

        # We neuter Python's "private attribute" functionality, because it is unintuitive and unwanted
        # in this context. See also the __new__ method of the metaclass.
        match = _private_attribute_pattern.match(key)
        if match:
            key = match.groups()[0]

        return object.__getattribute__(self, key)

    # this function is just defined to fix those damn static analysis highlights.
    def __init__(self, *args, **kwargs):
        pass

if Config.ManagedParameterClass.NEUTER_PRIVATE_VARIABLE_FUNCTIONALITY:
    # This is an optimization, since overriding __getattribute__ incurs a lot of overhead.
    del _ManagedParameterClass.__getattribute__


# todo: this will provide a setter/deller callback that synchronizes the verbosities of any VerbosityInterface
#       instances assigned to InstanceVariable attribute values.
class VerbosityInterface(_ManagedParameterClass):
    synchronize_child_verbosities = True #InstanceVariable(False, typing=bool)

    # This contains a mapping of objects that are imposing a overridden verbosity value on this VerbosityInterface
    # object. Mapping has key=[id of verbosity-imposer] and value=[imposed verbosity].
    owner_imposed_verbosities = InstanceVariable({}, static=True)

    @MPC_MandatoryInheritance_SetterCallback
    def maybe_synchronize_child_verbosity_on_set(self, attrname, tentative_value):
        if self.synchronize_child_verbosities and isinstance(tentative_value, VerbosityInterface):
            tentative_value.owner_imposed_verbosities[id(self)] = self.verbosity
            tentative_value.verbosity = max(tentative_value.owner_imposed_verbosities.values())
        return tentative_value

    @MPC_MandatoryInheritance_DellerCallback
    def maybe_synchronize_child_verbosity_on_del(self, attrname):
        current_value = getattr(self, f"_{attrname}")
        if self.synchronize_child_verbosities and isinstance(current_value, VerbosityInterface):
            del current_value.owner_imposed_verbosities[id(self)]
            if len(current_value.owner_imposed_verbosities):
                current_value.verbosity = max(current_value.owner_imposed_verbosities.values())
            else:
                # This will delete the instance verbosity attribute, forcing the object to fall back to the class-
                # defined verbosity attribute. The assert statement just ensures that we're right about that assumption.
                assert "verbosity" in current_value.__dict__
                del current_value.verbosity


class ManagedParameterClass(VerbosityInterface, globaltype=True):
    pass



















