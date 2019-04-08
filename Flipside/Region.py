from Flipside.Traversable import Traversable, TraversableList
from Flipside.Data import Data
from Flipside.Exceptions import *
from Flipside.MagicMethods import LAZY_METHODS,CONSTRAINING_METHODS

class RegionMeta(type):
    def __new__(mcs, name, bases, attrs):
        for attrname in LAZY_METHODS:
            attrs[attrname] = mcs.register_lazy_operation(attrname)
        for attrname in CONSTRAINING_METHODS:
            attrs[attrname] = mcs.register_constraining_operation(attrname)
        return type.__new__(mcs,name,bases,attrs)

    @classmethod
    def register_lazy_operation(mcs,funcname):
        def lazy_do(self,*args,**kwargs):
            if self.solidified:
                raise Exception("Cannot perform the lazy operation {} on node {} - it has already been solidified.".format(funcname,self.full_name()))
            if not self.is_leaf():
                raise Exception("Cannot perform the lazy operation {} on node {} - it is not a leaf node.".format(funcname,self.full_name()))
            # Xref is singleton, so this will not create a new object instance if
            # our node already has an Xref. Also, Xref is self-updating if our node
            # changes, so the operation will be immune to any changes in the specific
            # Region object with our name.
            self.temp_lazy_ops.append((funcname,args,kwargs))
            return self
        return lazy_do

    @classmethod
    def register_constraining_operation(mcs,funcname):
        def do_now(self,*args,**kwargs):
            if not self.is_leaf():
                raise Exception("Unable to perform non-lazy operation {} on node {} - it is not a leaf node.".format(funcname,self.full_name()))
            return getattr(self.value,funcname)(*args,**kwargs)
        return do_now

class Xref:
    def __init__(self,region):
        self.region = region

    def __repr__(self):
        return "Xref[{}]".format(self.region.__repr__())

class Region(Traversable,metaclass=RegionMeta):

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

        self.flipped = False

        # set to True if it has started to solidify, but has not finished. This
        # allows the detection of cyclical dependency loops.
        self.being_solidified = False

        # contains a list of the lazy operations that need to be applied to the
        # data contained in this node before it can be returned. Each operation
        # is entered as a tuple in the form (func,args,kwargs).
        self.lazy_ops = []
        self.temp_lazy_ops = []

        self.xref = None

        self._value = None

        Traversable.__init__(self,parent)

    # Defining attributes as descriptors allows us to give them lazily instantiated
    # values: https://docs.python.org/3/howto/descriptor.html
    # Each time the value of dataobj is queried, it will get new fuzz values from
    # each of the nodes in the tree. It WILL NOT, however, change the structure of
    # the tree, so any logical relationships between your regions are likely to be
    # broken.
    def _getdataobj(self):
        if not self.solidified:
            # if self.being_solidified:
            #     raise CyclicalDependencyError(self.full_name())
            self.being_solidified = True
            self._dataobj = Data()
            raise_cyclical = None
            try:
                if self.is_leaf():
                    if self.phantom:
                        raise UnresolvedDependencyError("The value of the node at {} cannot be resolved - it was never assigned a value.".format(self.full_name()))
                    if isinstance(self.value,Xref):
                        self._dataobj.add(self.value)#.region.dataobj)
                    else:
                        self._dataobj.add(self.value)
                else:
                    for child in self.children(ordered=True):
                        self._dataobj.add(child.dataobj)
            except CyclicalDependencyError as e:
                raise_cyclical = str(e)
            if raise_cyclical:
                raise CyclicalDependencyError(self.full_name() + " -> " + raise_cyclical)
            self.solidified = True
            self.being_solidified = False
        return self._dataobj
    dataobj = property(fget=_getdataobj)

    # The .value property will apply all the lazy operations registered in the
    # Xref, then return the value of the resulting DataClass object. Querying
    # the .value property will solidify the DataClass contained in this leaf.
    def _getvalue(self):
        if self._value != None:
            return self._value
        if not self.is_leaf():
            raise Exception("A non-leaf node has no .value property.")
        ret = self.data.region.value if isinstance(self.data,Xref) else self.data
        if len(self.lazy_ops):
            #ret.value # solidify the DataClass
            for (op,args,kwargs) in self.lazy_ops:
                ret = getattr(ret,op)(*args,**kwargs)
            self._value = ret
            #self.dataobj # solidify self
        return ret
    value = property(fget=_getvalue)

    def __setitem__(self, identifier, value):
        # This performs the Traversable.__setitem__ call, with an error check.
        def traversable_setitem(identifier, value):
            transfer_ops = False
            if isinstance(value,Xref) and isinstance(value.region, Region) and value.region.integrated():
                transfer_ops = True
            oldnode = Traversable.__setitem__(self, identifier, value)
            # Traversable.__setitem__ returns the new node if a new node was created,
            # or the old node if the node was replaced. Either way, it returns what
            # Traversable.__getitem__ would have returned right before __setitem__
            # was called.
            if oldnode.solidified:
                raise SolidificationError("Cannot modify the node at {} - it has already been solidified.".format(oldnode.full_name()))

            if transfer_ops:
                newnode = Traversable.__getitem__(self, identifier)
                newnode.lazy_ops = [(string,[e for e in tup],{k:v for k,v in dicty.items()}) for string,tup,dicty in value.region.temp_lazy_ops]
                value.region.temp_lazy_ops = []

            return oldnode

        if isinstance(value,TraversableList):
            return Traversable.__setitem__(self,identifier,value)

        errmsg = "Right hand side of assignment expression must be either a DataClass instance, "
        errmsg += "a reference to another Region node (Region instance), or a Region class definition"
        # if value is a DataClass or Xref object instance, we're good to go
        # NOTE: we can't do isinstance(value,DataClass) because of the BULLSHIT import system
        # in Python - this results in a circular dependency error.
        if "DataClass" in [cls.__name__ for cls in type(value).__bases__]:#isinstance(value, DataClass):
            # This will store the DataClass object in the appropriate Region's .data attribute.
            return traversable_setitem(identifier, value)
        if isinstance(value,Region) and value.integrated():
            return traversable_setitem(identifier, Xref(value))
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
                    # TODO: The casting-to-Xref was removed here. Look into impact and resolution.
                    # Cast the instance to an Xref and have it assigned to self.data. Casting it
                    # to an Xref allows it to be resilient to the referenced node being reassigned
                    # to a different Region instance later - because of the hotswappable construction
                    # of the Wrapper class, and the implementation of the __pre__ method in Xref,
                    # if the Region object in value expires (is no longer a part of the tree), the
                    # Xref instance will automatically update itself to point to the replacement node.
                    return traversable_setitem(identifier, value)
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
    # def __hash__(self):
    #     return hash(self.full_name())
    # def __eq__(self,other):
    #     return self.full_name() == other.full_name()

    def _flip(self):
        if "flip" not in self.__class__.__dict__:
            return
        self.flip(*self.flip_args,**self.flip_kwargs)