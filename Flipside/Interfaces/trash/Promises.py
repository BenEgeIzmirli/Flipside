from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *

__all__ = ["Promise","PromiseConsumer"]


class Promise(ManagedParameterClass, globaltype=True):
    ready_to_resolve = InstanceVariable(False,typing=[bool])
    resolved_value = InstanceVariable()
    def resolve(self):
        raise NotImplementedError()
    def is_resolved(self):
        raise NotImplementedError()

class PromiseConsumer(ManagedParameterClass,globaltype=True):

    # holds a mapping of the attribute name containing the promise to the PromiseInterface object
    promises = InstanceVariable({}, immutable=True)

    # if this is True, then every time an implementer attempts to access the value of a promise-containing
    # attribute, this class will attempt to resolve the promise before returning it.
    try_resolve_on_get = InstanceVariable(True,typing=[bool])

    # if this is True, then every time an implementer attempts to set the value of a managed attribute to
    # a PromiseInterface object, this class will attempt to resolve the promise.
    try_resolve_on_set = InstanceVariable(True,typing=[bool])

    @property
    def all_promises_resolved(self):
        return all(promise.is_resolved() for promise in self.promises.values())

    def try_resolve_single_promise(self,attrname,promise):
        if not promise.is_resolved():
            if not promise.ready_to_resolve:
                raise PromiseResolutionException(f"The promise {attrname} ({promise}) was not ready to be resolved")
            promise.resolved_value = promise.try_resolve()

    def try_resolve_promises(self):
        for attrname,promise in self.promises.items():
            self.try_resolve_single_promise(attrname,promise)

    def getter_callback(self,attrname,tentative_value):
        if attrname in self.promises:
            promise = self.promises[attrname]
            assert promise is tentative_value # not sure how this should interact with other getter callbacks
            if self.try_resolve_on_get:
                self.try_resolve_single_promise(attrname,promise)
                return promise.resolved_value
            return promise
        return tentative_value

    def setter_callback(self,attrname,tentative_value):
        if isinstance(tentative_value,Promise):
            self.promises[attrname] = tentative_value
            if self.try_resolve_on_set:
                self.try_resolve_single_promise(tentative_value)
        else:
            if attrname in self.promises:
                del self.promises[attrname]
        return tentative_value

    def deller_callback(self,attrname):
        if attrname in self.promises:
            del self.promises[attrname]