from Flipside.Traversable import Traversable, TraversableList
from Flipside.Data import Data
from Flipside.Exceptions import *
from Flipside.MagicMethods import *

# This metaclass allows the Region class to provide base-case implementations
# for any unimplemented magic-method operations. Lazy operations will not
# solidify the Region and its children/data, they will simply mark that the
# specified operation needs to be done before the node's value can be returned.
class RegionMeta(type):
    def __new__(mcs, name, bases, attrs):
        for attrname in LAZY_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.register_lazy_operation(attrname)
        for attrname in CONSTRAINING_METHODS:
            if attrname not in attrs:
                attrs[attrname] = mcs.register_constraining_operation(attrname)
        # if "flip" in attrs:
        #     attrs["flip"] = mcs.process_flipfunction(attrs["flip"])
        return type.__new__(mcs,name,bases,attrs)

    # @classmethod
    # def process_flipfunction(mcs, flipfunc):
    #     return flipfunc

    # wraps any lazy operations, as enumerated in Flipside.MagicMethods
    @classmethod
    def register_lazy_operation(mcs,funcname):
        # Lazy operations are marked in the self.lazy_ops instance variable.
        # At solidify-time, these operations are applied in the order that they
        # were specified.
        def lazy_do(self,*args,**kwargs):
            if self.solidified:
                # If the node has been solidified already, there is no point in
                # adding an operation to the "lazy_ops" queue, because it will not
                # be consumed - lazy operations are consumed at solidify-time.
                # Instead we apply the operation immediately and return the result.
                return mcs.register_constraining_operation(funcname)(self,*args,**kwargs)
                #raise Exception("Cannot perform the lazy operation {} on node {} - it has already been solidified.".format(funcname,self.full_name()))
            if not self.is_leaf():
                return mcs.register_constraining_operation(funcname)(self, *args, **kwargs)
                #raise Exception("Cannot perform the lazy operation {} on node {} - it is not a leaf node.".format(funcname,self.full_name()))
            # We add a lazy operation to the "temp_lazy_ops" queue. The temporary
            # queue will be transferred over to the "lazy_ops" variable in __setitem__.
            # Here is why this is necessary:
            #    self["a"] = self["b"] + 5
            # Here, self["b"] + 5 is evaluated, and ends up registering the following
            # into the "b" Region's temp_lazy_ops list:
            #    ("__add__",5)
            # We don't want this added to the "b" Region's lazy_ops list, because it's
            # not an operation that we want applied to the "b" Region! We instead want
            # it added to the "a" Region's lazy_ops list. So, in this line we append
            # lazy operations to the current Region's temp_lazy_ops list, and if the
            # Region is assigned into another node, at that point we carry over the
            # temp_lazy_ops to the recipient node's lazy_ops.
            self.temp_lazy_ops.append((funcname,args,kwargs))
            # todo: cast plain int or str arguments into DataClass objects, to provide visibility to the fuzzing harness.
            return self
        return lazy_do

    # wraps any constraining operations, as enumerated in Flipside.MagicMethods
    @classmethod
    def register_constraining_operation(mcs,funcname):
        # Constraining operations solidify the object (with the call to self.value)
        # and do the operation immediately on the value returned.
        def do_now(self,*args,**kwargs):
            if not self.is_leaf():
                return getattr(self.dataobj,funcname)(*args,**kwargs)
                #raise Exception("Unable to perform non-lazy operation {} on node {} - it is not a leaf node.".format(funcname,self.full_name()))
            return getattr(self.value,funcname)(*args,**kwargs)
        return do_now

# This class acts as a simple wrapper for a Region object. This is necessary
# when assigning a symbolic reference to another Region's value to a particular
# Region. For instance, in the following example:
#   self["a"] = UInt(8)
#   self["b"] = self["a"]
# The first line assigns the value UInt(8) (a DataClass instance) to the "a" node.
# The second line then tries to assign the value self["a"] (a Region instance) to
# the "b" node. BUT, the inner workings of the Traversable class mean that any
# Region object that is sent to Traversable.__setitem__ will be assigned as a child
# node. We don't want the self["a"] node to be a child node of self["b"]. As a
# result, we wrap the Region object in this Xref wrapper, which is not a subclass
# of Traversable, so that the Traversable.__setitem__ function will appropriately
# store this reference as data.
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

        self.do_not_flip = False
        self.do_not_jitflip = False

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

    # The dataobj descriptor solidifies the node and returns the Data object
    # that contains the bytes, as generated by the rest of the tree under this
    # node.
    def _getdataobj(self):
        if not self.solidified:
            self._jitflip()
            # Every node that is being solidified has its being_solidified flag
            # marked. If the recursion comes across a node that is being_solidified,
            # it indicates that the node was a dependency of itself, or that it
            # needs to be solidified in order to solidify itself.
            if self.being_solidified:
                raise CyclicalDependencyError(self.full_name())
            self.being_solidified = True
            self._dataobj = Data()
            # We use this raise_cyclical flag in order to prevent messy-looking
            # stack traces when a CyclicalDependencyError is detected.
            raise_cyclical = None
            raise_empty = None
            try:
                # if this is a leaf node, our Data object only contains the bytes
                # specified by the data held by this node. querying self.value
                # returns the DataClass object held by this node, if a DataClass
                # object is held by this node, or the DataClass object at the end
                # of an Xref chain of node references, as implemented in _getvalue.
                if self.is_leaf():
                    if self.phantom:
                        raise UnresolvedDependencyError("The value of the node at {} cannot be resolved - it was never assigned a value.".format(self.full_name()))
                    try:
                        self._dataobj.add(self.value)
                    except FailedNode:
                        raise
                    except Exception as e:
                        raise FailedNode(self.full_name()) from e
                else:
                    # If we are not in a leaf node, then add the data objects of each
                    # of the children in the order that they were specified in the
                    # structure definition.
                    for child in self.children(ordered=True):
                        try:
                            self._dataobj.add(child.dataobj)
                        except FailedNode:
                            raise
                        except Exception as e:
                            raise FailedNode(self.full_name()) from e
            except CyclicalDependencyError as e:
                raise_cyclical = str(e)
            except EmptyNodeError as e:
                if str(e):
                    raise_empty = str(e)
                else:
                    raise_empty = "Empty node {} was never assigned a value".format(self.full_name())
            if raise_cyclical:
                raise CyclicalDependencyError(self.full_name() + " -> " + raise_cyclical)
            if raise_empty:
                raise EmptyNodeError(raise_empty)
            self.solidified = True
            self.being_solidified = False
        return self._dataobj
    dataobj = property(fget=_getdataobj)

    # The .value property will apply all the lazy operations registered in the
    # Xref, then return the value of the resulting DataClass object. Querying
    # the .value property will solidify the DataClass contained in this leaf,
    # or the DataClass contained at the end of the Xref chain held by this leaf.
    def _getvalue(self):
        if self._value != None:
            return self._value
        if not self.is_leaf():
            raise Exception("A non-leaf node has no .value property.")
        # If we are holding an Xref chain, recurse into it to get the DataClass
        # object at the end of the chain, with all the lazy operations along the
        # way applied to it.
        self._value = self.data.region.value if isinstance(self.data,Xref) else self.data
        for (op,args,kwargs) in self.lazy_ops:
            # For each registered lazy operation, call the operation op (for
            # instance, "__add__") on the DataClass. This will return a
            # deepcopy()'d version of the DataClass. See the DataClass
            # documentation for a description of the implementation of
            # deepcopy for DataClass objects.
            self._value = getattr(self._value,op)(*args,**kwargs)
        return self._value
    value = property(fget=_getvalue)

    @staticmethod
    def _transfer_lazy_ops(from_region, to_region, extend=False):
        # Fake-deepcopy the temp_lazy_ops into the lazy_ops of the new node.
        new_ops = [(string,[e for e in tup],{k:v for k,v in dicty.items()}) for string,tup,dicty in from_region.temp_lazy_ops]
        if extend:
            to_region.lazy_ops.extend(new_ops)
        else:
            to_region.lazy_ops = new_ops
        # Finally, zero out the temp_lazy_ops because the operations have already
        # been consumed
        from_region.temp_lazy_ops = []

    def __setitem__(self, identifier, value):
        # This performs the Traversable.__setitem__ call, with an error check and
        # lazy operation transferring functionality.
        def traversable_setitem(identifier, value):
            # If an Xref is passed to traversable_setitem, we know that the setitem
            # call is happening through a line such as:
            #    self["a"] = self["b"] + 5
            # where (self["b"] + 5) evaluates to a Region object with ("__add__",5)
            # in self.temp_lazy_ops (see the RegionMeta.register_lazy_operation
            # comments). This Region object is turned into an Xref instance in
            # __setitem__, before it is passed to traversable_setitem. If transfer_ops
            # is True, then below we transfer the temp_lazy_ops operations to lazy_ops
            # for the asignee node, or self["a"] in this example.
            transfer_ops = False
            operating_on_self = False
            if isinstance(value,Xref) and isinstance(value.region, Region) and value.region.integrated():
                transfer_ops = True
                oldnode = Traversable.__getitem__(self,identifier)
                if oldnode.full_name() == value.region.full_name():
                    operating_on_self = True

            if not operating_on_self:
                # Traversable.__setitem__ returns the new node if a new node was created,
                # or the old node if the node was replaced. Either way, it returns what
                # Traversable.__getitem__ would have returned right before __setitem__
                # was called.
                # This block checks that we did not try to modify a node that has already
                # been solidified.
                try:
                    oldnode = Traversable.__setitem__(self, identifier, value)
                except IndexError as e:
                    raise FailedNode(self.full_name()) from e
                if oldnode.solidified:
                    #raise SolidificationError("Cannot modify the node at {} - it has already been solidified.".format(oldnode.full_name()))
                    node = oldnode
                    while node is not None:
                        node.solidified = False
                        node = node.parent


            # Here we transfer the operations from the RHS of the assignment expression
            # to the node at the LHS of the assignment expression.
            if transfer_ops:
                # This block of code is commented out because there is a more elegant
                # solution that requires one more __getitem__ call, done above in the
                # transfer_ops block of code. If that check is removed and this one is
                # uncommented, then the language's syntax is made slightly smaller. If
                # that one is kept and this one is commented, then the code is slightly
                # faster, at the expense of some extra constraints on the syntax.
                #
                # # First, we need to confirm that the node pointed to by the RHS of the
                # # expression (value.region) is not the same node as pointed to by the
                # # LHS of the expression (oldnode). This prevents expressions like the
                # # following:
                # #    self["a"] = self["a"] + 5
                # # The reason this is disallowed is because the assignment syntax is
                # # intended for situations where the RHS *symbolically represents* the
                # # LHS's value, and therefore the RHS will replace whatever is in the
                # # LHS. In the case above, the value of the LHS is replaced by an Xref
                # # pointing to itself, leading to infinite loops. For modifying existing
                # # nodes, one should instead use operations that modify the node in place,
                # # for instance __iadd__:
                # #    self["a"] += 5
                # if oldnode.full_name() == value.region.full_name():
                #     raise CyclicalDependencyError("The value of {0} cannot depend on the value of {0}.".format(oldnode.full_name()))

                # First, get the current node pointed to by the LHS of the assignment
                if operating_on_self:
                    newnode = oldnode
                else:
                    newnode = Traversable.__getitem__(self, identifier)
                self._transfer_lazy_ops(value.region,newnode,True)

            return oldnode

        # This is necessary in order to not break the functionality of the base Traversable class,
        # which does its magic entirely through __setitem__, which we are overriding. It turns out,
        # the Traversable class handles all input data types as just plain "data", unless the data
        # type passed to it in "value" is of type TraversableList. So, if we encounter that datatype,
        # we assume that the Traversable object is doing some internal operations, and we pass it
        # through to the base class.
        if isinstance(value,TraversableList):
            return Traversable.__setitem__(self,identifier,value)

        errmsg = "Right hand side of assignment expression must be either a DataClass instance, "
        errmsg += "a reference to another Region node (Region instance), or a Region class definition"

        # if value is a DataClass or Xref object instance, we're good to go
        # NOTE: we can't do isinstance(value,DataClass) because of the BULLSHIT import system
        # in Python - this results in a circular dependency error.
        if "DataClass" in [cls.__name__ for cls in type(value).__mro__]:#isinstance(value, DataClass):
            # This will store the DataClass object in the appropriate Region's .data attribute.
            node = traversable_setitem(identifier, value)

            # We just replaced the .data attribute of this node, so any previously computed
            # values need to be gotten rid of. Fixing the "solidified" attribute takes place in
            # traversable_setitem.
            node._value = node._dataobj = None
            return node

        # In this case, we are dealing with a Region node that has already been incorporated into the
        # tree earlier. Therefore, we are apparently attempting to link the value of this node to the
        # value of another node (plus some modifications held in temp_lazy_ops), so we will cast the
        # value to an Xref object and assign it into self.data using traversable_setitem. (Note that
        # if we attempted to call traversable_setitem with the value directly instead of casting it
        # to an Xref first, it would be incorporated as a child node, and that is not what we want.)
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

    def solidify(self):
        return self.dataobj

    def disable_flipfunction(self):
        self.do_not_flip = True
        for child in self.children(ordered=False):
            if child.__class__ == self.__class__:
                child.disable_flipfunction()

    # Child nodes are by default the same class as the parent. However, we don't want those
    # child nodes flipping, because their goal is just to store data, not to flip.
    def _flip(self):
        if self.do_not_flip:
            return
        if "flip" in self.__class__.__dict__:
            self.flip(*self.flip_args,**self.flip_kwargs)
        self.disable_flipfunction()

    # Child nodes are by default the same class as the parent. However, jitflipping them
    # is problematic, because we don't want every jitflip function to apply both to the
    # node itself and all of its children.
    def disable_jitflipfunction(self):
        self.do_not_jitflip = True
        for child in self.children(ordered=False):
            if child.__class__ == self.__class__:
                child.disable_jitflipfunction()

    def _jitflip(self):
        if self.do_not_jitflip:
            return
        if "jitflip" in self.__class__.__dict__:
            self.jitflip()
        self.disable_jitflipfunction()

    def __repr__(self):
        return generate_opstring(super().__repr__(),[*self.lazy_ops,*self.temp_lazy_ops])