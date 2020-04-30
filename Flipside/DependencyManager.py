from Flipside.DataClass import *
from Flipside.Node import *
from Flipside.ManagedParameterClass import *

# This class assists with backtracking and identifying when dependencies are satisfied for parsing validation callbacks.
# Once a node fails validation because of an unresolved dependency, we don't want to blindly attempt validation on this
# node with every single parsed node in the future. Instead, we register each node and its dependencies in a central
# location, and for each parsed node, look up whether any nodes are ready for re-validation (ideally in O(1) time).
#
# Additionally, there is a second problem when parsing - some components of the DSL, such as specifying values at
# the end of a named scope i.e. self["/a/b:-1/c"], may have its reference invalidated if we backtrack. This is
# addressed by the fix_broken_dependencies function.
class DependencyManager(ManagedParameterClass):

    # This contains *broken dependencies*, not *unresolved dependencies*. A dependency is broken when a node is
    # removed, or when its value is changed.
    broken_dependencies = InstanceVariable(set(), immutable=True)

    def _give_IDC(self, nodeobj):
        trav = self.bidirectional_dependency_tree[nodeobj.lookup_identifier]
        if trav.data is None:
            IDC = InverseDependencyContainer()
            trav.data = IDC
            self.all_IDCs.add(IDC)
            # parent = trav.parent
            # while parent is not None:
            #     if parent.data is None:
            #         parent.data = InverseDependencyContainer()
            #     parent = parent.parent
        else:
            IDC = trav.data
        IDC.node = nodeobj
        return IDC

    def _remove_IDC(self, nodeobj):
        trav = self.bidirectional_dependency_tree[nodeobj.lookup_identifier]
        IDC = trav.data
        IDC.removed = True
        IDC.resolved = False
        trav.remove()
        self.all_IDCs.remove(IDC)
        return IDC

    def declare_new_node(self,nodeobj):
        nodeIDC = self._give_IDC(nodeobj)
        for dependencyTNW in self._recursive_enumerate_first_order_TNW_dependencies(nodeobj):
            # dependencyTNW is a ThrowawayNodeWrapper representing a Node object that this node
            # has a vertex directly pointing to.
            dependencyIDC = self._give_IDC(dependencyTNW.give_wrapped_node_object())

            nodeIDC.dependencies[dependencyIDC] = dependencyTNW
            dependencyIDC.inverse_dependencies[nodeIDC] = dependencyTNW

    def declare_removed_node(self,nodeobj):
        removednodeIDC = self._remove_IDC(nodeobj)
        self.broken_dependencies.add(removednodeIDC)

    def declare_node_resolved(self,nodeobj):
        nodeIDC = self._give_IDC(nodeobj)
        nodeIDC.resolved = True

    def fix_broken_dependencies(self):
        # For this algorithm, we need to iterate through the broken dependencies, and only resolve the dependencies
        # whose dependencies are not broken, and repeat this process until all dependencies are resolved.
        while len(self.broken_dependencies):
            remove = set()
            for IDC in self.broken_dependencies:
                # If any of this dependency's dependencies are also broken, continue. We want to resolve
                # dependencies that do not rely on any broken dependencies first.
                if len(self.broken_dependencies.intersection(set(IDC.dependencies.keys()))):
                    continue
                # If we are here, this IDC does not depend on any broken dependencies, and we can resolve its value.
                self._fix_broken_dependency(IDC)
                remove.add(IDC)
            if not len(remove):
                raise DependencyResolutionException()
            for r in remove:
                self.broken_dependencies.remove(r)

    def _fix_broken_dependency(self,IDC):
        # at this point, declare_removed_node has been called, therefore, the node contained by this IDC has been
        # removed from the Region's Traversable object.

        for dependerIDC,dependerTNW in IDC.inverse_dependencies.items():
            # First, update the references of the TNWs (vertices pointing to this dependency by other nodes) so that
            # they re-resolve which node they should be pointing to.
            dependerTNW.update_reference()
            # Then, fix the forward dependency of the upstream IDC to point to the different, updated, correct IDC
            # (dependerTNW is the same TNW object as dependerIDC.dependencies[IDC])
            assert dependerTNW is dependerIDC.dependencies[IDC]
            newIDC = self._give_IDC(dependerTNW.give_wrapped_node_object())
            del dependerIDC.dependencies[IDC]
            dependerIDC.dependencies[newIDC] = dependerTNW

        # finally, un-solidify all upstream dependencies
        for upstreamIDC,upstreamTNW in self._recursive_enumerate_upstream_dependencies_from_IDC(IDC).items():
            del upstreamTNW.value
            del upstreamIDC.node.value

    def _recursive_enumerate_upstream_dependencies_from_IDC(self,IDC):
        ret = {}
        for upstreamIDC,upstreamTNW in IDC.inverse_dependencies.items():
            ret[upstreamIDC] = upstreamTNW
            ret = {**ret,**self._recursive_enumerate_upstream_dependencies_from_IDC(upstreamIDC)}
        return ret


    def _recursive_enumerate_first_order_TNW_dependencies(self, lazyclassobj):
        ret = []
        if isinstance(lazyclassobj, ThrowawayNodeWrapper):
            ret.append(lazyclassobj)
            return ret
        for depname, dep in lazyclassobj.dependencies.items():
            ret.extend(self._recursive_enumerate_first_order_TNW_dependencies(dep))
        return ret















    #
    #
    # # Normally, the dependency tree is a directed acyclic graph. We want to maintain an inverse graph with the
    # # vertex directions reversed. This way, when a node's value changes, we can traverse the graph in reverse
    # # to determine which nodes have satisfied dependencies. Since the dependency tree is acyclic, this is also
    # # guaranteed to be acyclic.
    # bidirectional_dependency_tree = InstanceVariable(Traversable(), immutable=True)
    #
    # # This contains *broken dependencies*, not *unresolved dependencies*. A dependency is broken when a node is
    # # removed, or when its value is changed.
    # broken_dependencies = InstanceVariable(set(),immutable=True)
    #
    # # this contains an up-to-date set of all IDCs in the bidirectional_dependency_tree
    # all_IDCs = InstanceVariable(set(),immutable=True)
    #
    # def _give_IDC(self, nodeobj):
    #     trav = self.bidirectional_dependency_tree[nodeobj.lookup_identifier]
    #     if trav.data is None:
    #         IDC = InverseDependencyContainer()
    #         trav.data = IDC
    #         self.all_IDCs.add(IDC)
    #         # parent = trav.parent
    #         # while parent is not None:
    #         #     if parent.data is None:
    #         #         parent.data = InverseDependencyContainer()
    #         #     parent = parent.parent
    #     else:
    #         IDC = trav.data
    #     IDC.node = nodeobj
    #     return IDC
    #
    # def _remove_IDC(self, nodeobj):
    #     trav = self.bidirectional_dependency_tree[nodeobj.lookup_identifier]
    #     IDC = trav.data
    #     IDC.removed = True
    #     IDC.resolved = False
    #     trav.remove()
    #     self.all_IDCs.remove(IDC)
    #     return IDC
    #
    # def declare_new_node(self,nodeobj):
    #     nodeIDC = self._give_IDC(nodeobj)
    #     for dependencyTNW in self._recursive_enumerate_first_order_TNW_dependencies(nodeobj):
    #         # dependencyTNW is a ThrowawayNodeWrapper representing a Node object that this node
    #         # has a vertex directly pointing to.
    #         dependencyIDC = self._give_IDC(dependencyTNW.give_wrapped_node_object())
    #
    #         nodeIDC.dependencies[dependencyIDC] = dependencyTNW
    #         dependencyIDC.inverse_dependencies[nodeIDC] = dependencyTNW
    #
    # def declare_removed_node(self,nodeobj):
    #     removednodeIDC = self._remove_IDC(nodeobj)
    #     self.broken_dependencies.add(removednodeIDC)
    #
    # def declare_node_resolved(self,nodeobj):
    #     nodeIDC = self._give_IDC(nodeobj)
    #     nodeIDC.resolved = True
    #
    # def fix_broken_dependencies(self):
    #     # For this algorithm, we need to iterate through the broken dependencies, and only resolve the dependencies
    #     # whose dependencies are not broken, and repeat this process until all dependencies are resolved.
    #     while len(self.broken_dependencies):
    #         remove = set()
    #         for IDC in self.broken_dependencies:
    #             # If any of this dependency's dependencies are also broken, continue. We want to resolve
    #             # dependencies that do not rely on any broken dependencies first.
    #             if len(self.broken_dependencies.intersection(set(IDC.dependencies.keys()))):
    #                 continue
    #             # If we are here, this IDC does not depend on any broken dependencies, and we can resolve its value.
    #             self._fix_broken_dependency(IDC)
    #             remove.add(IDC)
    #         if not len(remove):
    #             raise DependencyResolutionException()
    #         for r in remove:
    #             self.broken_dependencies.remove(r)
    #
    # def _fix_broken_dependency(self,IDC):
    #     # at this point, declare_removed_node has been called, therefore, the node contained by this IDC has been
    #     # removed from the Region's Traversable object.
    #
    #     for dependerIDC,dependerTNW in IDC.inverse_dependencies.items():
    #         # First, update the references of the TNWs (vertices pointing to this dependency by other nodes) so that
    #         # they re-resolve which node they should be pointing to.
    #         dependerTNW.update_reference()
    #         # Then, fix the forward dependency of the upstream IDC to point to the different, updated, correct IDC
    #         # (dependerTNW is the same TNW object as dependerIDC.dependencies[IDC])
    #         assert dependerTNW is dependerIDC.dependencies[IDC]
    #         newIDC = self._give_IDC(dependerTNW.give_wrapped_node_object())
    #         del dependerIDC.dependencies[IDC]
    #         dependerIDC.dependencies[newIDC] = dependerTNW
    #
    #     # finally, un-solidify all upstream dependencies
    #     for upstreamIDC,upstreamTNW in self._recursive_enumerate_upstream_dependencies_from_IDC(IDC).items():
    #         del upstreamTNW.value
    #         del upstreamIDC.node.value
    #
    # def _recursive_enumerate_upstream_dependencies_from_IDC(self,IDC):
    #     ret = {}
    #     for upstreamIDC,upstreamTNW in IDC.inverse_dependencies.items():
    #         ret[upstreamIDC] = upstreamTNW
    #         ret = {**ret,**self._recursive_enumerate_upstream_dependencies_from_IDC(upstreamIDC)}
    #     return ret
    #
    #
    # def _recursive_enumerate_first_order_TNW_dependencies(self, lazyclassobj):
    #     ret = []
    #     if isinstance(lazyclassobj, ThrowawayNodeWrapper):
    #         ret.append(lazyclassobj)
    #         return ret
    #     for depname, dep in lazyclassobj.dependencies.items():
    #         ret.extend(self._recursive_enumerate_first_order_TNW_dependencies(dep))
    #     return ret







    #
    #
    #
    # # A) mapping node : set of all nodes it depends on
    # # B) mapping node : set of all unsolidified nodes it depends on
    # # C) mapping node : set of all nodes that depend on it
    # A = InstanceVariable({})
    # B = InstanceVariable({})
    # C = InstanceVariable({})
    #
    # # algo for adding the node N:
    # #   1. enumerate N's dependencies, register mapping in A
    # #   2. for dependency D in N's dependencies:
    # #        2.1. if D is unsolidified, register mapping in B
    # #        2.2. register inverse mapping D:N in C
    # def add_node(self,N):
    #     n_hnc = HashableNodeContainer(N)
    #     dependencies = {HashableNodeContainer(node) for node in self.recursive_enumerate_node_dependencies(N)}
    #     self.A[n_hnc] = dependencies
    #     for D in dependencies:
    #         d_hnc = HashableNodeContainer(D)
    #         if not D.node.solidified:
    #             if n_hnc not in self.B:
    #                 self.B[n_hnc] = set()
    #             self.B[n_hnc].add(d_hnc)
    #         if d_hnc not in self.C:
    #             self.C[d_hnc] = set()
    #         self.C[d_hnc].add(n_hnc)
    #
    # # algo for declaring a node N solidified:
    # #    1. declare list of resolved dependencies "ret"
    # #    2. for reverse dependency R in (look up N in C):
    # #         2.1. remove N from (look up R in B)
    # #         2.2. if (look up R in B) is empty:
    # #              2.2.1. add R to ret
    # #              2.2.2. extend ret with the result of (recurse using R as N)
    # #    3. return ret
    # def declare_node_solidified(self,N):
    #
    #
    # # algo for removing a node N:
    # #    1. remove N from A
    # #    2. declare list of broken dependencies "ret"
    # #    3. for each node M in (look up the backtracked node in C):
    # #         3.1. look up M in B, and:
    # #              3.1.1. if B[M] was empty, add M to ret
    # #              3.1.2. add N to the list
    # #         3.2. extend ret with the result of (recurse on 2. using M as N)
    # #    4. return ret
    # def remove_node(self,N):
    #     n_hnc = HashableNodeContainer(N)
    #     del self.A[n_hnc]
    #     return [hnc.node for hnc in self._backtrack_node_helper(n_hnc)]
    #
    # def _backtrack_node_helper(self,n_hnc):
    #     ret = []
    #     if n_hnc in self.C:
    #         for m_hnc in self.C[n_hnc]:
    #             if m_hnc in self.B:
    #                 self.B[m_hnc].add(n_hnc)
    #             self._backtrack_node_helper(m_hnc)













