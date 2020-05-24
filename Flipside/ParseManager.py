from Flipside.Node import *

# todo: replace this with built in python linked list implementation
class LinkedList(ManagedParameterClass):

    next = InstanceVariable(None, typing=[type(None), Types.get_global_type("ParseNode")])
    prev = InstanceVariable(None, typing=[type(None), Types.get_global_type("ParseNode")])

    # This linked list features O(1) tail tracking. Here is how it works:
    #    - for the head element, _head is None, and _tail points to the tail
    #    - for all other elements, _head points to the head, and _tail is None
    #    - each element obtains the tail in either 1 or 2 accesses by using the head as an authority on the current tail node
    # This comes at the cost that we cannot prepend without breaking this functionality. I wonder if there's a better implementation?
    # todo: There is a better implementation it turns out. We can use sentinel nodes at the head and tail.
    _head = InstanceVariable(None, typing=[type(None), Types.get_global_type("ParseNode")])
    _tail = InstanceVariable(None, typing=[type(None), Types.get_global_type("ParseNode")])

    @property
    def head(self):
        if self._head is None:
            return self
        return self._head

    @property
    def tail(self):
        if self._tail is None:
            if self._head is None:
                # case where nothing has been appended to this linked list
                return self
            # case where we are a nonhead node in the linked list
            return self._head._tail
        # case where we are the head node in the linked list
        return self._tail

    def is_empty(self):
        return self._tail is None and self._head is None

    def append(self,newparsenode):
        # update next and prev, integrating the new node into the linked list
        tailnode = self.tail
        tailnode.next = newparsenode
        newparsenode.prev = tailnode

        # update _head and _tail, allowing for O(1) tail lookups
        headnode = self.head
        newparsenode._head = headnode
        headnode._tail = newparsenode

    def extend(self,newparsenode):
        # update next and prev, integrating the new node into the linked list
        oldtailnode = self.tail
        oldtailnode.next = newparsenode
        newparsenode.prev = oldtailnode

        # update _head and _tail, allowing for O(1) tail lookups
        headnode = self.head
        tailnode = newparsenode.tail
        newparsenode._tail = None
        # todo: this makes extension O(N) in the size of the extendee, but retains the O(1) tail lookup time. Replace
        #       this with a recursive _head lookup in tail() such that extension is O(1), but tail lookup time becomes
        #       worst-case O(N/M) where M is the average size of the extensions. If you feel like it. Probably not a
        #       big deal honestly.
        for parsenode in newparsenode:
            parsenode._head = headnode
        headnode._tail = tailnode

    def _give_tip(self,next_or_prev):
        node = self
        nodeset = {id(self)}
        while True:
            newnode = self.next if next_or_prev=="next" else self.prev
            if newnode is None:
                return node
            newnodeid = id(newnode)
            if newnodeid in nodeset:
                raise CyclicalParsedNodeChainException()
            nodeset.add(newnodeid)
            node = newnode
    def head_iterative(self):
        return self._give_tip("prev")
    def tail_iterative(self):
        return self._give_tip("next")

    def __iter__(self):
        node = self
        while node is not None:
            yield node
            node = node.next

# This is a linked list of ParseNodes. A ParseNode is a node that is either consuming/parsing data starting from the
# contained bitindex, or is going to consume/parse data starting from the contained bitindex.
class ParseNode(LinkedList,globaltype=True):
    # The ParseZone object that this ParseNode is parsing from.
    parentparsescope = Parameter(typing=[Types.get_global_type("ParseZone")], immutable=True)

    # The bitindex of the parent Data element from which the parse was performed
    bitindex = Parameter(typing=[int], immutable=True)

    # The node to be parsed
    node = Parameter(typing=[Types.get_global_type("Node")], immutable=True)

    # Whether the node has been validated and consumed
    consumed = InstanceVariable(False, typing=[bool])
    validated = InstanceVariable(False, typing=[bool])

    # will contain the number of bits consumed by the node
    consumed_bits = InstanceVariable(typing=[int])
    # will contain the value of the node, for instance an int for a UInt object or a str for a String object.
    validated_value = InstanceVariable()

    def __mpc_init__(self):
        self.node.parsenode = self

    def consume(self):
        consumed_bits = self.node.match_consume(self.parentparsescope.data[self.bitindex:])
        if consumed_bits is None:
            raise IngestionFailedException(f"Failed to consume bits for the node {self.node}")
        self.consumed_bits = consumed_bits
        self.consumed = True
        return self.consumed_bits

    def validate(self):
        consumed_dataobj = self.parentparsescope.data[self.bitindex:self.bitindex+self.consumed_bits]
        validated_value = self.node.match_validate(consumed_dataobj)
        if validated_value is None:
            raise IngestionFailedException(f"{self.node} consumed the following bits: {consumed_dataobj}"+
                                           "but, these bits did not validate given the provided data definition.")
        self.validated_value = validated_value
        self.validated = True
        self.node.data.value = self.validated_value
        return self.validated_value

    def unconsume(self):
        del self.consumed_bits
        self.consumed = False

    def unvalidate(self):
        del self.validated_value
        self.validated = False
        del self.node.data.value

class Closure(ManagedParameterClass, globaltype=True):

    expressions = InstanceVariable([])

# Represents the zone between one backtrack point and another.
class ParseZone(ManagedParameterClass, globaltype=True):

    # contains the Data object to be parsed
    data = Parameter(typing=[Data], immutable=True)

    # contains the bitindex into .data that points to where this ParseZone started parsing
    bitindex = InstanceVariable(typing=[int])

    # Contain pointers to the head of a doubly-linked-list of ParsedNode objects.
    # Effectively the "tape" in which the parse record for this ParseZone is contained.
    parse_chain = InstanceVariable(None,typing=[type(None),ParseNode])

    # Describes whether this ParseZone could be skipped, that is, whether it's a zone that is required to be
    # parsed, or could be skipped depending on whether the parsing succeeds or not.
    negotiable = InstanceVariable(False,typing=[bool])

    needs_validation = InstanceVariable([])

    # Contains a Closure object, which contains the formula needed to parse from this ParseZone, and, eventually,
    # track/backtrack state variables.
    closure = InstanceVariable(typing=[Closure], immutable=True)

    def register_assignment_expression(self,identifier,newvalue):
        self.closure.register_assignment_expression(identifier,newvalue)

    @property
    def parse_chain_bitlength(self):
        return sum([parsenode.consumed_bits for parsenode in self.parse_chain])

    def validate_parse_chain(self):
        new_needs_validation = []
        for parsenode in self.needs_validation:
            try:
                parsenode.validate()
            except UnassignedValueException:
                new_needs_validation.append(parsenode)
            except IngestionFailedException as e:
                raise BacktrackableParseFailureException() from e
        self.needs_validation = new_needs_validation
        return len(new_needs_validation) == 0

    def ingest_single_node(self,nodeobj):
        if self.parse_chain is None:
            parsenode = ParseNode(self,self.bitindex,nodeobj)
            self.parse_chain = parsenode
        else:
            parsechaintail = self.parse_chain.tail
            bitindex = parsechaintail.bitindex + parsechaintail.consumed_bits
            parsenode = ParseNode(self,bitindex,nodeobj)
            self.parse_chain.append(parsenode)

        self.ingest_parsenode(parsenode)

    def ingest_parsenode(self,parsenode):
        # both .consume and .validate can raise an UnassignedValueException. This just means that
        # the routine relied on some data that has not been initialized yet, such as a forward reference. However,
        # this exception being raised in consume() is a much bigger problem than the exception being raised in
        # validate(), because if we don't know how many bits to consume, we can't proceed with the parsing. If
        # this exception is raised in consume(), then we need to fail this parsing scope and backtrack to the
        # previous backtrack point. If we encounter this exception in validate(), we simply need to remember to
        # come back to this node and try validating it later once we've consumed more data.
        try:
            parsenode.consume()
        except (UnassignedValueException,IngestionFailedException) as e:
            raise BacktrackableParseFailureException() from e

        try:
            parsenode.validate()
        except UnassignedValueException:
            self.needs_validation.append(parsenode)
        except IngestionFailedException as e:
            raise BacktrackableParseFailureException() from e

    def reingest_all(self):
        new_bitindex = self.bitindex
        for parsenode in self.parse_chain:
            parsenode.bitindex = new_bitindex
            self.ingest_parsenode(parsenode)
            new_bitindex += parsenode.consumed_bits

    def uningest_all(self, delete_from_tree=False):
        removed_nodes = []
        for parsenode in self.parse_chain:
            parsenode.unconsume()
            parsenode.unvalidate()
            if delete_from_tree:
                parsenode.node.parent_traversable.remove()
                removed_nodes.append(parsenode.node)
        for removed_node in removed_nodes:
            for dependerid,depender in removed_node.inverse_dependencies.items():
                assert isinstance(depender,ThrowawayNodeWrapper)
                del depender.value
                depender.update_reference()
                # todo: this needs to be rethought.



class ParseScope(ManagedParameterClass, globaltype=True):

    # contains the Data object to be parsed
    data = Parameter(typing=[Data], immutable=True)

    # Contains the _REPEAT element that this ParseScope is scoped to. If this is None, then this ParseScope is
    # the top parsing scope.
    repeat_element = Parameter(None, typing=[type(None), Types.get_global_type("_REPEAT")])

    # contains a stack of ParseZone and ParseScope objects
    stack = InstanceVariable([])

    # contains the bitindex into .data that points to where this ParseScope started parsing
    bitindex = InstanceVariable(0,typing=[int])

    def add_new_zone(self):
        newzone = ParseZone(self.data)
        newzone.bitindex = self.get_current_bitindex()
        self.stack.append(newzone)
        return newzone

    def add_new_scope(self,repeatobj):
        newscope = ParseScope(self.data,repeatobj)
        newscope.bitindex = self.get_current_bitindex()
        newscope.initialize()
        self.active = False
        self.stack.append(newscope)
        return newscope

    def scope_out(self):
        if self.active:
            self.active = False
            return True
        assert isinstance(self.stack[-1],ParseScope)
        if self.stack[-1].scope_out():
            self.active = True
        return False

    def get_current_bitindex(self):
        if not len(self.stack):
            return self.bitindex
        inmost_scope_or_zone = self.stack[-1]
        if isinstance(inmost_scope_or_zone,ParseZone):
            return inmost_scope_or_zone.bitindex + inmost_scope_or_zone.parse_chain_bitlength
        return inmost_scope_or_zone.get_current_bitindex()

    def _register_assignment_expression_in_this_scope(self,identifier,newvalue):
        if not len(self.stack):
            zone = self.add_new_zone()
            self.stack.append(zone)
        else:
            if isinstance(self.stack[-1], ParseScope):
                zone = self.add_new_zone()
                self.stack.append(zone)
            else:
                zone = self.stack[-1]
        zone.register_assignment_expression(identifier,newvalue)

    # contains whether or not this ParseScope is active, that is, whether assignment expressions should be registered
    # into ParseZone objects at the end of the contained stack. If this is True, then regardless of what is in the stack,
    # register_assignment_expression calls will add the expression to the closure in the ParseZone at the end of the
    # stack (creating a new ParseZone if necessary). If this is False, then it means that the assignment expression
    # is intended for a subscope, and so register_assignment_expression will recurse to the ParseScope at the end
    # of the stack. If the end of the stack contains a ParseZone instead, an exception is raised because it is ambiguous
    # where the new assignment expression should be registered.
    active = InstanceVariable(True,typing=[bool])

    def register_assignment_expression(self,identifier,newvalue):
        if self.active:
            self._register_assignment_expression_in_this_scope(identifier,newvalue)
        else:
            subscope = self.stack[-1]
            assert isinstance(subscope,ParseScope)
            subscope.register_assignment_expression(identifier, newvalue)

    def register_statevariable_modification(self,statevariableclosure):


















    def declare_backtrack_point(self, negotiable=False):
        zone = self.make_new_zone()
        zone.negotiable = negotiable
        self.backtrackablezonestack.append(zone)

    def backtrack_one_zone(self, remove_from_tree = False):
        try:
            removedzone = self.backtrackablezonestack.pop()
        except IndexError:
            raise BacktrackZoneDepletionException()

        removedzone.uningest_all(remove_from_tree)

        #removedzone.uningest_all(removedzone.negotiable)
        return removedzone

    def parse_from_used_zone(self, backtrackablezone):
        self.update_zone_bitindex(backtrackablezone)
        self.backtrackablezonestack.append(backtrackablezone)
        backtrackablezone.reingest_all()

    # this is an inefficient implementation just to hold me over until I do proper dependency management.
    def validate_all_unvalidated(self):
        for backtrackablezone in self.backtrackablezonestack:
            backtrackablezone.validate_parse_chain()

    def ingest_node(self,nodeobj):
        self.backtrackablezonestack[-1].ingest_single_node(nodeobj)
        try:
            self.validate_all_unvalidated()
        except BacktrackableParseFailureException as e:
            raise BacktrackableParseFailureException(f"This happened upon resolving the value of {nodeobj},\n"+
                f"which was the final unresolved dependency of the failing node.") from e
















