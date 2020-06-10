from Flipside.Interfaces.metainterfaces.DependencyManagement import *
import copy
from collections import defaultdict

class StateVariableOp(Op,globaltype=True):
    pass

class StateVariableMeta(LazyContainerMeta,globaltype=True):
    __opclass__ = StateVariableOp

class StateVariable(ProxyTypedLazyContainer, AcyclicDependencyTreeNode, globaltype=True):

    __transparently_dereference_for_user__ = True

    proxytype_attrname = "data"
    key = Parameter(typing=[str])
    data = Parameter()

    def new_value(self):
        return self.data

class StateVariableClosure(ManagedParameterClass,globaltype=True):
    statevariabledict = Parameter(typing=[Types.get_global_type("StateVariableDict")])
    original = Parameter(typing=[type(None),StateVariable])
    modified = Parameter(typing=[StateVariable])
    is_reassignment = InstanceVariable(False,typing=[bool])
    replication_cache = InstanceVariable({}, immutable=True)
    _replicate = InstanceVariable(validation_callback=lambda f: callable(f))

    def _populate_replication_cache(self,needle,haystack,cache):
        for depname,dep in haystack.dependencies.items():
            if isinstance(dep,StateVariableOp):
                cache[depname] = {}
                self._populate_replication_cache(needle,dep,cache[depname])
                if not cache[depname]:
                    del cache[depname]
            elif isinstance(dep,StateVariable):
                if dep.key == needle.key:
                    cache[depname] = True

    def _give_replicator(self):
        def _replicator(obj,cache):
            for depname,cacheval in cache.items():
                if cacheval is True:
                    setattr(obj,depname,self.modified)
                else:
                    _replicator(getattr(obj,depname),cacheval)

        def replicator():
            ret = copy.deepcopy(self.modified)
            _replicator(ret,self.replication_cache)
            return ret

        return replicator

    def replicate(self):
        newval = self._replicate()
        self.statevariabledict.d[newval.key].append(newval)
        return newval

    def backtrack(self):
        return self.statevariabledict.backtrack(self.key)

    def __mpc_init__(self):
        if self.original is None:
            self.is_reassignment = True
            self._replicate = lambda: self.modified
            return
        self._populate_replication_cache(self.original,self.modified,self.replication_cache)
        if not self.replication_cache:
            self.is_reassignment = True
            self._replicate = lambda: self.modified
            return
        self._replicate = self._give_replicator(self.replication_cache)


class StateVariablePromise(StateVariable):

    statevariabledict = Parameter(typing=[Types.get_global_type("StateVariableDict")])
    key = Parameter(typing=[str])
    data = InstanceVariable(typing=[Types.get_global_type("StateVariable")])

    def resolve(self):
        if self.statevariabledict.parent_region.staging_mode:
            return
        self.data = self.statevariabledict[self.key]




class StateVariableDict(ManagedParameterClass, globaltype=True):
    parent_region = Parameter(typing=[Types.get_global_type("Region")])
    d = InstanceVariable(defaultdict(list), immutable=True)

    def __getitem__(self, key):
        if self.parent_region.staging_mode:
            return StateVariablePromise(self,key)
        return self.d[key][-1]

    def __setitem__(self, key, value):

        sv = StateVariable(key,value)
        svc = StateVariableClosure(self, self[key] if key in self.d else None, sv)

        if self.parent_region.staging_mode:
            self.parent_region.parsingeventloop.register_statevariable_modification(svc)
            return

        self.d[key].append(sv)

    def backtrack(self,key):
        try:
            self.d[key] = self.d[key][:-1]
        except IndexError:
            raise BacktrackVariableHistoryDepletionException()