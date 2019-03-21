from Flipside import Wrapper,Traversable,DataClass,Data
from Flipside.Exceptions import *

class Xref(Wrapper):
    def __pre__(self,wrapped_obj):
        if wrapped_obj.expired:
            return wrapped_obj[wrapped_obj.full_name()]

class Region(Traversable):

    def __init__(self,*args,parent=None,**kwargs):
        self.flip_args = args
        self.flip_kwargs = kwargs

        # holds a Data object that contains the ordered bits specified by this
        # Region's DataClass, if this is a leaf node, or its child nodes, as
        # specified by its flipfunction. Lazily evaluated using a data descriptor,
        # access through Region.dataobj.
        self._dataobj = None

        # set to True once a concrete value has been assigned to this node
        self.solidified = False

        # set to True if it has started to solidify, but has not finished. This
        # allows the detection of cyclical dependency loops.
        self.being_solidified = False

        Traversable.__init__(self,parent)

    # Defining attributes as descriptors allows us to give them lazily instantiated
    # values: https://docs.python.org/3/howto/descriptor.html
    # Each time the value of dataobj is queried, it will get new fuzz values from
    # each of the nodes in the tree. It WILL NOT, however, change the structure of
    # the tree, so any logical relationships between your regions are likely to be
    # broken.
    def _getdataobj(self):
        if not self.solidified:
            if self.being_solidified:
                raise CyclicalDependencyError(repr(self))
            self.being_solidified = True
            self._dataobj = Data()
            try:
                if self.is_leaf():
                    if self.phantom:
                        raise UnresolvedDependencyError("The value of the node at {} cannot be resolved - it was never assigned a value.")
                    if isinstance(self.data,Xref):
                        self._dataobj.add(self.data.dataobj)
                    else:
                        self._dataobj.add(self.data)
                else:
                    for child in self.children(ordered=True):
                        self._dataobj.add(child.dataobj)
            except CyclicalDependencyError as e:
                raise CyclicalDependencyError(repr(self) + " -> " + str(e))
            self.solidified = True
            self.being_solidified = False
        return self._dataobj
    def _deldataobj(self):
        del self._dataobj
    dataobj = property(fget=_getdataobj,fdel=_deldataobj)

    def _getvalue(self):


    def __setitem__(self, identifier, value):
        # This performs the Traversable.__setitem__ call, with an error check.
        def traversable_setitem(identifier, value):
            oldnode = Traversable.__setitem__(self, identifier, value)
            # Traversable.__setitem__ returns the new node if a new node was created,
            # or the old node if the node was replaced. Either way, it returns what
            # Traversable.__getitem__ would have returned right before __setitem__
            # was called.
            if oldnode.solidified:
                raise SolidificationError("Cannot modify the node at {} - it has already been solidified.".format(oldnode.full_name()))

            return oldnode

        errmsg = "Right hand side of assignment expression must be either a DataClass instance, "
        errmsg += "a reference to another Region node (Region instance), or a Region class definition"
        # if value is a DataClass or Xref object instance, we're good to go
        if isinstance(value, DataClass):
            # This will store the DataClass object in the appropriate Region's .data attribute.
            return traversable_setitem(identifier, value)
        # otherwise, we need to check that we're dealing with a Region instance or class definition.

        # first, check if value contains an object instance instead of a class definition
        if not issubclass(type(value), type):
            # if it does, check that value is an instance of a Region object. If it is, there are
            # two scenarios we could be in: either 1) the object is a reference to an already-
            # integrated node in the tree, in which case we have to cast it to an Xref and store
            # it in self.data, or 2) the object is a freshly-instantiated Region object, so the
            # user instantiated it "accidentally" or in order to pass arguments to its flipfunction,
            # in which case we have to integrate it into the tree as a node. The distinction between
            # the two cases is given by the Traversable.integrated() function.
            if isinstance(value,Region):
                if value.integrated():
                    # Cast the instance to an Xref and have it assigned to self.data. Casting it
                    # to an Xref allows it to be resilient to the referenced node being reassigned
                    # to a different Region instance later - because of the hotswappable construction
                    # of the Wrapper class, and the implementation of the __pre__ method in Xref,
                    # if the Region object in value expires (is no longer a part of the tree), the
                    # Xref instance will automatically update itself to point to the replacement node.
                    return traversable_setitem(identifier, Xref(value))
                # the else clause is omitted because if value is an already-instantiated Region
                # object, it must have been instantiated in the flipfunction using the
                # node = SubRegion(*flip_args, **flip_kwargs) syntax, in which case we want to
                # incorporate it into the tree below.
            else:
                # We can't handle non-DataClass, non-Region instance objects.
                raise Exception(errmsg + " (got instance of type {})".format(value.__class__.__name__))
        else:
            # otherwise, confirm that value contains a Region class or subclass definition in particular
            if not issubclass(value, Region):
                raise Exception(errmsg + " (got class {})".format(value.__name__))

            # if value is a Region class or subclass definition, we will instantiate
            # it before passing it to Traversable's __setitem__. This is because
            # if Traversable.__setitem__ receives a Traversable instance as the right-
            # hand side of an assignment expression, it will replace the specified
            # node with the received Traversable instance. We need this because
            # we need Region subclasses to keep their class variables and stuff
            # when they are assigned as nodes in the tree.
            value = value()

        # At this point, value is guaranteed to be an unintegrated Region object. Either it was
        # instantiated in the flipfunction using the node = SubRegion(*flip_args,**flip_kwargs)
        # syntax, in which case it would be unintegrated because it hasn't been through __setitem__
        # yet, or it was specified in the flipfunction using the node = SubRegion syntax, in which
        # case it was instantiated above using no flip arguments (value=value()).

        # Integrate the Region instance into the tree. After this line value.parent points to a
        # node in the tree, and value is referenced as a child of value.parent.
        ret = traversable_setitem(identifier,value)

        # The values in the Region's flipfunction can now be interpreted properly in
        # the context of the tree.
        value._flip()

        return ret

    # Defining __eq__ and __hash__ allows the Region object to properly be singleton when
    # wrapped in the Wrapper (or Xref) classes.
    def __hash__(self):
        return hash(self.full_name())
    def __eq__(self,other):
        return self.full_name() == other.full_name()

    def _flip(self):
        if "flip" not in self.__dict__:
            return
        self.flip(*self.flip_args,**self.flip_kwargs)