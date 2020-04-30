from Flipside.ParseManager import *
import copy

class AssignmentExpression(ManagedParameterClass,globaltype=True):
    parent_region = Parameter(typing=[Types.get_global_type("Region")])
    identifier = Parameter(typing=[str])
    newvalue = Parameter()

    def give_assignment_pair(self):
        if Types.instancecheck(self.newvalue,"Region"):
            self.parent_region


class ParsingEventLoop(ManagedParameterClass,globaltype=True):

    parent_region = Parameter(typing=[Types.get_global_type("Region")])

    rootparsescope = InstanceVariable(typing=[Types.get_global_type("ParseScope")], immutable=True)

    loopstack = InstanceVariable() # this will hold a stack of repeat elements

    def initialize(self,dataobj):
        self.rootparsescope = ParseScope(dataobj)
        self.rootparsescope.initialize()
        self.loopstack = []

    def parse(self):
        pass

    def register_assignment_expression(self,assignmentexpression):
        self.rootparsescope.register_assignment_expression(assignmentexpression)

    def register_statevariable_modification(self,statevariableclosure):
        self.rootparsescope.register_statevariable_modification(statevariableclosure)

    def register_loop_start(self,repeatobj):
        self.rootparsescope.add_new_scope(repeatobj)

    def register_loop_end(self):
        self.rootparsescope.scope_out()

    def handle_new_node(self,newnode):
        try:
            self.parsemanager.ingest_node(newnode)
        except BacktrackableParseFailureException:
            self.backtrack()

    # todo: this implementation doesn't currently support nested loops. (...or does it?)
    #       no, it does not. However, we can just require that all nested loops be encapsulated in separate Regions,
    #       and this way the inner loop's flipfunction can be re-run after a backtrack.
    def backtrack(self):
        fatal = None
        try:
            nonnegotiable_scopes = []
            scope = self.parsemanager.backtrack_one_zone()
            while not scope.negotiable:
                nonnegotiable_scopes.append(scope)
                scope = self.parsemanager.backtrack_one_zone()
        except BacktrackZoneDepletionException as e:
            raise FatalParseError("Failed to parse the provided data according to the provided Region definition.") from e
        if fatal is not None:
            raise fatal

        # at this point, all of the non-negotiable scopes (if any) and the most recent negotiable scope have been
        # removed. We can just discard the "bad" negotiable scope that was removed, which is referenced at this point
        # in the scope variable, because we have no more use for it and all of its nodes were removed from the tree.
        all_scopes_reparsed = False
        while not all_scopes_reparsed:
            try:
                for scope in nonnegotiable_scopes:
                    self.parsemanager.parse_from_used_zone(scope)
                all_scopes_reparsed = True
            except BacktrackableParseFailureException:
                self.backtrack()

    def handle_loop_start(self,repeatobj):
        self.parsemanager.declare_backtrack_point(repeatobj)
        self.loopstack.append(repeatobj)
        self.parent_region.staging_mode = True

    def handle_first_loop_iteration_end(self):
        pass

    def register_assignment_expression(self,identifier,newvalue):
        pass

    def handle_backtrackable_loop_iteration(self,repeatobj):
        self.parsemanager.declare_backtrack_point(repeatobj,negotiable=True)

    def handle_loop_end(self):
        finished_repeat_element = self.loopstack.pop()
        self.parsemanager.declare_backtrack_point()