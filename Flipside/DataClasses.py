from Flipside import Xref,Region,CyclicalDependencyError

class DataClass:
    def __init__(self,**kwargs):
        # holds a lazily-computed concrete value
        self._value = None

        # set to True once a concrete value is assigned to self._value
        self.solidified = False

        # set to True if it has started to solidify, but has not finished. This
        # allows the detection of cyclical dependency loops.
        self.being_solidified = False

        # holds a dict of objects that need to be solidified before this object
        # can be solidified
        self.dependencies = {}

        self.kwargs = kwargs

        for key,value in kwargs.items():
            if isinstance(value,DataClass) or isinstance(value,Xref):
                self.dependencies[key] = value
            elif isinstance(value,Region):
                # Cast the value to an Xref object. Casting it to an Xref allows it to be
                # resilient to the referenced node being reassigned to a different Region
                # instance later - because of the hotswappable construction of the Wrapper
                # class, and the implementation of the __pre__ method in Xref, if the Region
                # object in value expires (is no longer a part of the tree), the Xref
                # instance will automatically update itself to point to the replacement node.
                self.dependencies[key] = Xref(value)
            setattr(self,key,value)

    def _getvalue(self):
        if not self.solidified:
            if self.being_solidified:
                raise CyclicalDependencyError(repr(self))
            self.being_solidified = True
            try:
                for depname,dep in self.dependencies.items():
                    if not dep.solidified:
                        if isinstance(dep,DataClass):
                            setattr(self,depname,dep.value)
                        else: # must be an Xref object here
                            if dep.is_leaf():
                                setattr(self,depname,dep.data.value)
                            else:
                                setattr(self,depname,dep.dataobj)
            except CyclicalDependencyError as e:
                raise CyclicalDependencyError(repr(self)+" -> " + str(e))
            self._value = self.new_value()
            self.solidified = True
            self.being_solidified = False
        return self._value
    def _delvalue(self):
        del self._value
    value = property(fget=_getvalue,fdel=_delvalue)

    def __repr__(self):
        args = ",".join(["{}={}".format(key,value) for key,value in range(self.kwargs)])
        return "{}({})".format(self.__class__.__name__,args)

    def new_value(self):
        raise NotImplementedError()