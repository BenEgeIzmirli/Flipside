from Flipside.util.Types import FlipsideObject
import Flipside.Config as Config

__all__ = [
    "VerbosityInterface"
]

class Verbosity(FlipsideObject, globaltype=True):

    __slots__ = ["child_verbosities"]

    # If this is None, it means we just reflect the default verbosity specified in the Flipside Config.py file.
    custom_verbosity = None

    # This holds a cached result of evaluating the optimal verbosity from this object's custom verbosity and from the
    # inherited Verbosity objects. This cache is invalidated if either this Verbosity object's custom verbosity is
    # changed or if any of the inherited Verbosity objects have their verbosities changed.
    cached_verbosity = None

    def __init__(self):
        # A list of the Verbosity objects that inherit from us.
        self.child_verbosities = []

    def invalidate_caches_recursive(self):
        self.cached_verbosity = None
        for child_verbosity_object in self.child_verbosities:
            child_verbosity_object.invalidate_caches()

    def give_verbosity(self):
        if self.cached_verbosity is not None:
            return self.cached_verbosity

        my_verbosity = self.custom_verbosity

        # If the class I'm bound to has a custom verbosity (that is, it has a "verbosity = N" specified in its class
        # definition), then this explicit verbosity overrides all the inherited verbosities and we can just set that
        # as the cached value and return it.
        if my_verbosity is not None:
            self.cached_verbosity = my_verbosity
            return my_verbosity

        # At this point, we know that both self.custom_verbosity and self.cached_verbosity are None. As a
        # result, we will have a default (automatically-configured, non-overridden) verbosity. We take the default
        # from Config.py as the baseline verbosity, and see if any inherited verbosities override it.
        my_verbosity = Config.ManagedParameterClass.DEFAULT_VERBOSITY
        all_inherited_verbosities = []

        for inherited_verbosity_object in self.__class__.__bases__:
            if not isinstance(inherited_verbosity_object, VerbosityInterface):
                continue
            all_inherited_verbosities.append(inherited_verbosity_object)

            inherited_verbosity = inherited_verbosity_object.give_verbosity()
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
        self.cached_verbosity = my_verbosity
        return my_verbosity

    def declare_class_definition_declared_custom_verbosity(self, new_verbosity):
        self.custom_verbosity = new_verbosity

        # If we have a uniquely declared custom verbosity (that is, declared directly in the class definition), then
        # it overrides all inherited verbosities, so we can just set our cache to contain that value.
        self.cached_verbosity = new_verbosity


_global_default_verbosity_object = Verbosity()

class VerbosityInterface(FlipsideObject, globaltype=True):
    _verbosity = None

    @staticmethod
    def _give_new_verbosity_object(clsname, clsbases, clsdict):

        inherited_verbosityinterface_bases = tuple(type(base._verbosity) for base in clsbases
                                                   if issubclass(base, VerbosityInterface))

        # If we have no bases that are of type VerbosityInterface (probably because we are the ManagedParameterClass
        # class definition right below us), then just set the verbosity to the defaults and return.
        if not inherited_verbosityinterface_bases:
            new_verbosity_object = Verbosity()
        else:
            # Since we have bases that are of type VerbosityInterface, we create a new subclass from those bases. The
            # Verbosity.give_verbosity function will look through these bases and evaluate the appropriate verbosity
            # for itself.
            new_verbosity_class = type(f"{clsname}_Verbosity", inherited_verbosityinterface_bases, {})
            new_verbosity_object = new_verbosity_class()

        # If there was a verbosity explicitly specified in this class definition, then we want to declare that fact
        # to the new Verbosity object.
        if "verbosity" in clsdict:
            # Ignore the verbosity attribute if we are constructing the VerbosityInterface object, because in that
            # case we are defining the .verbosity property in the first place.
            if clsname != "VerbosityInterface":
                explicit_verbosity = clsdict["verbosity"]
                assert isinstance(explicit_verbosity, int)
                new_verbosity_object.custom_verbosity = explicit_verbosity

        return new_verbosity_object

    @staticmethod
    def __mpc_meta_callback__(mcs, name, bases, attrs, **kwargs):

        _give_new_verbosity_object = None
        if "_give_new_verbosity_object" in attrs:
            _give_new_verbosity_object = attrs["_give_new_verbosity_object"]
        else:
            for base in bases:
                if hasattr("_give_new_verbosity_object", base):
                    _give_new_verbosity_object = base._give_new_verbosity_object
                    break

        new_verbosity_object = _give_new_verbosity_object(name, bases, attrs)
        attrs["_verbosity"] = new_verbosity_object

        # if the user manually defined "verbosity" in this class definition, we want to remove it so that it does not
        # override the .verbosity attribute defined below. However, don't remove it if this class' name is
        # VerbosityInterface, because in that case it is the property object defined below.
        if "verbosity" in attrs:
            if name != "VerbosityInterface":
                del attrs["verbosity"]

        for varobj in attrs["varspec"].values():
            varobj.declare_verbosity_object(new_verbosity_object)


    def _get_verbosity(self):
        return self._verbosity.give_verbosity()
    def _set_verbosity(self, new_verbosity):
        self._verbosity.custom_verbosity = new_verbosity
        self._verbosity.invalidate_caches_recursive()
    def _del_verbosity(self):
        self._verbosity.custom_verbosity = None
        self._verbosity.invalidate_caches_recursive()
    verbosity = property(_get_verbosity, _set_verbosity, _del_verbosity)





























