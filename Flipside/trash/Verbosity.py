import Flipside.Config as Config

# THE CLASSES IN THIS FILE ARE DEPRECATED.
# There was a much, much simpler implementation that I really should have seen before I wrote this...
# It is in Types.py, and involves simply defining verbosity in the class construction itself.

__all__ = [
    "Verbosity",
    "VerbosityType"
]

# This function is from Flipside.util.Types. We can't import that file because it imports us; but, please refer to
# that file for documentation and interesting comments on this function and why I ended up making it in the first place.
def ismetaclass(obj):
    return type in getattr(obj,"__mro__",())

class Verbosity:

    # If this is None, it means we just reflect the default verbosity specified in the Flipside Config.py file.
    custom_verbosity = None

    # This holds a cached result of evaluating the optimal verbosity from this object's custom verbosity and from the
    # inherited Verbosity objects. This cache is invalidated if either this Verbosity object's custom verbosity is
    # changed or if any of the inherited Verbosity objects have their verbosities changed.
    cached_verbosity = None

    # A list of the Verbosity objects that inherit from us.
    child_verbosities = []

    @classmethod
    def invalidate_caches_recursive(cls):
        cls.cached_verbosity = None
        for child_verbosity_object in cls.child_verbosities:
            child_verbosity_object.invalidate_caches()

    @classmethod
    def reset_verbosity_to_default(cls):
        cls.custom_verbosity = None
        cls.invalidate_caches_recursive()

    # This function evaluates the optimal verbosity for this object, based on the Verbosity objects it inherits from
    # and any verbosity declaration declared in the VerbosityInterface's class declaration.
    @classmethod
    def give_verbosity(cls):
        if cls.cached_verbosity is not None:
            return cls.cached_verbosity

        my_verbosity = cls.custom_verbosity

        # If the class I'm bound to has a custom verbosity (that is, it has a "verbosity = N" specified in its class
        # definition), then this explicit verbosity overrides all the inherited verbosities and we can just set that
        # as the cached value and return it.
        if my_verbosity is not None:
            cls.cached_verbosity = my_verbosity
            return my_verbosity

        # At this point, we know that both self.custom_verbosity and self.cached_verbosity are None. As a
        # result, we will have a default (automatically-configured, non-overridden) verbosity. We take the default
        # from Config.py as the baseline verbosity, and see if any inherited verbosities override it.
        my_verbosity = Config.ManagedParameterClass.DEFAULT_VERBOSITY
        all_inherited_verbosities = []

        for inherited_verbosity_class in cls.__bases__:
            if not issubclass(inherited_verbosity_class, Verbosity):
                continue
            all_inherited_verbosities.append(inherited_verbosity_class)

            inherited_verbosity = inherited_verbosity_class.give_verbosity()
            prefer_negative_verbosities = Config.ManagedParameterClass.PREFER_NEGATIVE_VERBOSITIES

            # If Config.py is configured to prefer negative verbosities over positive verbosities, negative verbosities
            # will have priority over whole number verbosities (0, 1, 2, ...). This allows optimization for production
            # builds because whole number verbosities are more inefficient to evaluate.

            # If we are configured to prefer negative verbosities over positive ones...
            if prefer_negative_verbosities:
                # And, if this inherited verbosity is negative...
                if inherited_verbosity < 0:
                    # And, if the value of the inherited verbosity is either a.(more negative than the current working
                    # value for this object's verbosity) or b.(negative as opposed to the current working value which
                    # is positive)...
                    if inherited_verbosity < my_verbosity:
                        # Use the inherited verbosity value for this object's verbosity.
                        my_verbosity = inherited_verbosity

                # And, if this inherited verbosity is nonnegative...
                else:
                    # And, if the current working value for this object's verbosity is negative...
                    if my_verbosity < 0:
                        # Since Config.py is set to prefer negative verbosities, we want to ignore this verbosity,
                        # because the current negative working value will take priority over any positive inherited
                        # verbosity.
                        continue
                    # And, if the current working value for this object's verbosity is nonnegative...
                    else:
                        # Prefer the larger of the two verbosities.
                        my_verbosity = max(my_verbosity, inherited_verbosity)

            # If we are configured to prefer positive verbosities over negative ones...
            else:
                # Then, we can simply use this inherited verbosity if and only if it is larger than the current working
                # value for this object's verbosity.
                my_verbosity = max(my_verbosity, inherited_verbosity)

        # Cache the evaluated verbosity value, to be invalidated if and when needed.
        cls.cached_verbosity = my_verbosity
        return my_verbosity

    # This function should be called if the "verbosity" class attribute is declared in the class definition of an
    # object that implements the VerbosityInterface.
    @classmethod
    def declare_class_definition_declared_custom_verbosity(cls, new_verbosity):
        cls.custom_verbosity = new_verbosity

        # If we have a uniquely declared custom verbosity (that is, declared directly in the class definition), then
        # it overrides all inherited verbosities, so we can just set our cache to contain that value.
        cls.cached_verbosity = new_verbosity

    @classmethod
    def declare_runtime_declared_custom_verbosity(cls, new_verbosity):
        cls.invalidate_caches_recursive()
        cls.custom_verbosity = new_verbosity
        cls.cached_verbosity = None

    def _get_verbosity(self):
        return self.give_verbosity()
    def _set_verbosity(self, newval):
        self.declare_runtime_declared_custom_verbosity(newval)
    def _del_verbosity(self):
        self.reset_verbosity_to_default()
    verbosity = property(_get_verbosity, _set_verbosity, _del_verbosity)


_global_default_verbosity_object = Verbosity()


class VerbosityType(type):

    _verbosity = _global_default_verbosity_object

    @classmethod
    def _handle_potential_explicit_class_verbosity_declaration(mcs, clsname, clsdict, new_verbosity_object):
        # If there was a verbosity explicitly specified in this class definition, then we want to declare that fact
        # to the new Verbosity object.
        if "verbosity" in clsdict:
            if clsname != "VerbosityObject":
                explicit_verbosity = clsdict["verbosity"]
                assert isinstance(explicit_verbosity, int)
                new_verbosity_object.declare_class_definition_declared_custom_verbosity(explicit_verbosity)
                del clsdict["verbosity"]

    @classmethod
    def _give_new_verbosity_object(mcs, clsname, clsbases, clsdict):

        inherited_verbosityinterface_bases = tuple(type(base._verbosity) for base in clsbases
                                                   if issubclass(type(base), VerbosityType))

        # If we have no Verbosity subclasses to inherit from, then just set the verbosity to the default Verbosity
        # object and return.
        if not inherited_verbosityinterface_bases:
            new_verbosity_object = _global_default_verbosity_object
        else:
            # Since we have bases that are derived from VerbosityType, we create a new subclass from those bases. The
            # Verbosity.give_verbosity function will look through these bases and evaluate the appropriate verbosity
            # for itself, caching the result as appropriate.
            new_verbosity_class = type(f"{clsname}_Verbosity", inherited_verbosityinterface_bases, {})
            new_verbosity_class.custom_verbosity = None
            new_verbosity_class.cached_verbosity = None
            new_verbosity_class.child_verbosities = []
            new_verbosity_object = new_verbosity_class()
            for inherited_base in inherited_verbosityinterface_bases:
                inherited_base.child_verbosities.append(new_verbosity_object)

        mcs._handle_potential_explicit_class_verbosity_declaration(clsname, clsdict, new_verbosity_object)

        return new_verbosity_object

    def __new__(mcs, name, bases, attrs, **kwargs):

        new_verbosity_object = mcs._give_new_verbosity_object(name, bases, attrs)
        attrs["_verbosity"] = new_verbosity_object

        # note: why TF does PyCharm highlight this? It thinks that type.__new__ needs to be called without mcs as the
        # first argument for some reason...
        return super().__new__(mcs, name, bases, attrs)


class VerbosityObject(metaclass=VerbosityType):

    def __init__(self, *args, **kwargs):
        self.instance_verbosity = None
    #
    # @classmethod
    # def _typeobj_get_verbosity(mcs):
    #     return mcs._verbosity.verbosity
    #
    # @classmethod
    # def _typeobj_set_verbosity(mcs, new_verbosity):
    #     mcs._verbosity.verbosity = new_verbosity
    #
    # @classmethod
    # def _typeobj_del_verbosity(mcs):
    #     del mcs._verbosity.verbosity

    def _instance_get_verbosity(self):
        if self.instance_verbosity is not None:
            return self.instance_verbosity
        return self.__class__._verbosity.verbosity

    def _instance_set_verbosity(self, new_verbosity):
        self.instance_verbosity = new_verbosity

    def _instance_del_verbosity(self):
        self.instance_verbosity = None

    verbosity = property(_instance_get_verbosity, _instance_set_verbosity, _instance_del_verbosity)

























