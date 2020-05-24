from Flipside.util.Types import *
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
import Flipside.util.Exceptions as Exceptions

__all__ = ["AcyclicDependencyTreeNode"]


class AcyclicDependencyTreeNode(ManagedParameterClass, globaltype=True):

    # the core dictionary that holds an up-to-date set of AcyclicDependencyTreeNode objects that need
    # to be solidified before this one can be solidified.
    #
    # key: name of the attribute containing the AcyclicDependencyTreeNode object
    # value: the AcyclicDependencyTreeNode object that this object depends on
    dependencies = InstanceVariable({}, immutable=True)

    # holds an up-to-date set of AcyclicDependencyTreeNode objects that require this one to be solidified
    # before they themselves can be solidified. We need to do this shitty pseudo-hashing implementation because
    # putting AcyclicDependencyTreeNode objects in a set would require implementing the __hash__ and the
    # __eq__/__cmp__ magic methods, and we can't implement __eq__/__cmp__ because that would break the
    # do_constraining_operation callbacks put in place by LazyContainer.
    #
    # key: id(value)
    # value: the AcyclicDependencyTreeNode object that depends on this object
    inverse_dependencies = InstanceVariable({}, immutable=True)

    def assert_acyclic(self, newdependency_id, first=True):
        if not first:
            if newdependency_id == id(self):
                raise Exceptions.Interfaces.DependencyManagement.CyclicalDependencyException(
                    "value of " + repr(self)
                )
        if not len(self.dependencies):
            return
        try:
            for dep in self.dependencies.values():
                dep.assert_acyclic(newdependency_id, False)
            return
        except Exceptions.Interfaces.DependencyManagement.CyclicalDependencyException as e:
            raise_cyclical = str(e)
        raise Exceptions.Interfaces.DependencyManagement.CyclicalDependencyException(
            "value of " + repr(self) + " -> " + raise_cyclical
        )

    @MPC_SetterCallback
    def maybe_register_dependency(self,attrname,tentative_value):
        # # Typically, referencing nodes in the tree will return a Node object,
        # # so something like UrlEncodedString(self["url"]) will work fine because
        # # self["url"] returns a Node. On the other hand, UrlEncodedString(MyUrl())
        # # (where MyUrl is a Region subclass defining some custom URL) will not
        # # work unless we explicitly wrap the Region object in a Bytes object.
        # # To this end, the Xref class allows cross-references between two Nodes.
        # #
        # # Region objects are passed to LazyWrapper instances by the framework,
        # # as part of internal stuff. On the other hand, it is expected that
        # # users should be able to pass Region objects to DataClass objects.
        # # As a result, we want to wrap all Region objects passed to DataClass
        # # objects with the Xref class.
        # #
        # # To avoid infinite recursion, we don't want to do this cast if
        # # we are in an Xref object.
        # if not Types.instancecheck(self, "Xref"):
        #     # Region objects will only be passed as an argument to a AcyclicDependencyTreeNode
        #     # instance if it is initialized anonymously in a DataClass, without being integrated
        #     # into the greater tree using __setitem__. Therefore, we use an Xref object, to integrate
        #     # the data from this separate tree into this tree.
        #     if Types.instancecheck(tentative_value, "Region"):
        #         xreftype = Types.get_global_type("Xref")
        #         if isinstance(xreftype,Types.TypePromise):
        #             raise Exception()
        #         tentative_value = xreftype(tentative_value)
        if isinstance(tentative_value, AcyclicDependencyTreeNode):
            if instancecheck(tentative_value,"StateVariablePromise"):
                tentative_value.resolve()
            dependency = tentative_value
            self.dependencies[attrname] = dependency
            self.assert_acyclic(id(self))
            dependency.inverse_dependencies[id(self)] = self
        else:
            if attrname in self.dependencies:
                old_dependency = self.dependencies[attrname]
                del self.dependencies[attrname]

                # This check covers the case where the same dependency is registered for two different attributes in
                # this object, and one of them is re-assigned to a non-AcyclicDependencyTreeNode object. In that
                # case, we still want the old dependency to have this object registered as an inverse dependency.
                if old_dependency not in self.dependencies.values():
                    del self.dependencies[attrname].inverse_dependencies[id(self)]
        return tentative_value

    @MPC_DellerCallback
    def maybe_deregister_dependency(self,attrname):
        if attrname in self.dependencies:
            del self.dependencies[attrname].inverse_dependencies[id(self)]
            del self.dependencies[attrname]

    def traverse(self):
        yield self
        for depobj in self.dependencies.values():
            yield from depobj.traverse()

    def replace_all(self, old, new):
        for depname,dep in self.dependencies.items():
            if dep is old:
                setattr(self, depname, new)
            else:
                dep.replace_all(old, new)



