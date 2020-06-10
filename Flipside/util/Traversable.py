from collections import defaultdict
import Flipside.util.Exceptions as Exceptions
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
import Flipside.util.Types as Types

__all__ = [
    "Traversable"
]

# TODO: recode this class in Cython

class Token(ManagedParameterClass):

    tokenstr = Parameter(None,typing=[type(None),str])
    tag = InstanceVariable(typing=[type(None),str])
    index = InstanceVariable(typing=[type(None),int])

    def __mpc_init__(self):
        tokenstr = self.tokenstr

        # root node token
        if tokenstr == None:
            tag = None
            index = None

        # indeterminate indexing
        elif ":" in tokenstr:
            spl = tokenstr.split(":")

            # too many :'s in token
            if len(spl) > 2:
                raise Exceptions.Traversable.Token.ParsingException(f"Failed to parse token {tokenstr}")

            tag = spl[0]

            # nothing specified before :
            if not tag:
                raise Exceptions.Traversable.Token.ParsingException(f"Tag cannot be None in {tokenstr}")

            # If an indeterminate index is specified (the token ends with a colon), then index will be None.
            # This will mean that the Traversable node is appended to the end of the .order of the TraversableList.
            # Otherwise, index will be the integer casting of the string proceeding the colon.
            index = None if not spl[1] else int(spl[1])

        # determinate (distinctly specified) indexing, with index=0
        else:
            tag = tokenstr

            # by default, a tag with no colon evaluates to index=0
            index = 0

        self.tag = tag
        self.index = index

    def is_indeterminate(self):
        if not self.tag:
            return False # is root token
        return self.index == None

    def __repr__(self, suppress_errors=True):
        if self.tag: # nonroot node
            if self.index: # determinate, nonzero index
                return "{}:{}".format(self.tag,self.index)
            if self.index == None: # indeterminate index
                return "{}:".format(self.tag)
            return self.tag # determinate, zero index
        return "" # root node

    def __eq__(self,other):
        return self.index == other.index and self.tag == other.tag

class TraversableList(Types.FlipsideObject, defaultdict):

    def __init__(self,parent):
        def TraversableFactory():
            return parent.__class__(parent)
        defaultdict.__init__(self, TraversableFactory)

    def remove(self,index):
        # print("removing {}".format(index))
        if index not in self.keys():
            raise IndexError(str(index))
        # print({k:v for k,v in self.items()})
        del self[index]
        # print({k:v for k,v in self.items()})
        # if len(self):
        #     i = index
        #     m = max(self.keys())
        #     while i < m-1:
        #         self[i] = self[i+1]
        #         i += 1
        #     del self[i]

    def __getitem__(self, tag, create_indeterminates = True):
        if tag == None: # Indeterminate indexing, adding a sequential element
            if not create_indeterminates:
                raise Exceptions.Traversable.IndeterminateIndexException(
                    "Cannot implicitly create an indeterminately-indexed element in this context."
                )
            if len(self):
                tag = max(self.keys())+1
            else:
                tag = 0
        elif type(tag) != int:
            raise Exceptions.Traversable.IndeterminateIndexException(
                f"TraversableList indices must be integers, got {type(tag)}"
            )
        elif tag < 0:
            tag = list(sorted(self.keys()))[tag]
        return super().__getitem__(tag)

class Traversable(Types.FlipsideObject, defaultdict, globaltype=True):

    def __init__(self,parent=None,transparent_referencing=False):
        self.order = []
        self.parent = parent
        self.token = Token() if parent == None else None
        self.phantom = True
        self.expired = False
        self.data = None
        self.transparent_referencing = transparent_referencing

        def TraversableListFactory():
            return TraversableList(self)
        defaultdict.__init__(self, TraversableListFactory)

    def remove_child(self,child):
        if child.token not in self.order:
            raise Exceptions.Traversable.ChildNotFoundException(f"child {child.token} not found in this object.")
        self.order.remove(child.token)
        travlist = super(defaultdict,self).__getitem__(child.token.tag)
        travlist.remove(child.token.index)
        if not len(travlist):
            super(defaultdict,self).__delitem__(child.token.tag)
        child.parent = None
        return child

    def remove(self):
        if self.parent is None:
            raise Exceptions.Traversable.NodeRemovalException("Cannot remove the root node of the Traversable object.")
        return self.parent.remove_child(self)

    def replace(self,child,replacer):
        if not isinstance(replacer,Traversable):
            raise Exceptions.Traversable.NodeReplacementException(
                f"can only replace a Traversable node with a Traversable object, got {type(replacer).__name__}"
            )
        if not self.exists(repr(child.token)):
            raise Exceptions.Traversable.NodeReplacementException(
                f"node {self.full_name()} doesn't have a child {child.full_name()} to replace"
            )
        # unfinished...

    def root(self):
        ret = self
        while ret.parent is not None:
            ret = ret.parent
        return ret

    # checks if we are our parent's child.
    def integrated(self):
        # self.token is set to a non-empty value when the node is assigned a
        # place in the tree. So, checking that should be sufficient. Only the
        # root node is an integrated node but doesn't have a non-empty token.
        tokenstr = repr(self.token)
        if self.parent is None and not tokenstr:
            return False
        # if not self.parent:
        #     return False
        # if not self.parent[tokenstr] == self:
        #     return False
        return True

    def name(self):
        return repr(self.token)

    def full_name(self):
        if self.parent is None:
            return ""
        return self.parent.full_name() + "/" + self.name()

    def is_leaf(self):
        return len(self.keys()) == 0 and not self.phantom # self.data != None

    def exists(self,identifier):
        try:
            self.__getitem__(identifier,create_automatically=False)
        except Exceptions.Node.NodeNotFoundException:
            return False
        return True

    def __getitem__(self,
                    identifier,
                    # If this is True, then __getitem__ calls will automatically create an empty node and return
                    # that. Otherwise, it will raise a NodeNotFoundException.
                    create_automatically = True,
                    # If this is True, then accessing this object as in trav["a:"] will automatically create a new
                    # node and return that. This is only desired on the LHS of assignment expressions. Otherwise,
                    # will raise an IndeterminateIndexException.
                    create_indeterminates = False,
                    # If this is True, then negative indices (as in trav["a:-1"]) are disallowed and will raise a
                    # NegativeIndexException.
                    raise_on_negative_indices = False,
                    # If this is True, then absolute paths (such as trav["/a/b"]) are allowed. If it is False, then
                    # trying to access absolute paths will raise a DisallowedAbsoluteIndexingException.
                    allow_absolute_paths = True):
        if len(identifier) == 0:
            return self
        if identifier[0] == "/":
            if not allow_absolute_paths:
                raise Exceptions.Traversable.DisallowedAbsoluteIndexingException(
                    f"Because allow_absolute_paths evaluated to False, cannot perform absolute lookups with "
                    f"identifier {identifier}"
                )
            node = self.root()
        else:
            node = self
        sections = list(filter(None,identifier.split("/")))
        for i, tokenstr in enumerate(sections):
            if not tokenstr or tokenstr == ".":
                continue
            newtoken = Token(tokenstr)
            if tokenstr == "..":
                if node.parent is None:
                    ret = Exceptions.Traversable.NodeTraversalException(
                        f"Cannot traverse up from root node in identifier {identifier}"
                    )
                    ret.node = node
                    ret.newtoken = newtoken
                node = node.parent
                continue
            if node.data is not None:
                node.data = None
            if raise_on_negative_indices and newtoken.index < 0:
                ret = Exceptions.Node.NegativeIndexException("Negative indices disallowed when raise_on_negative_indices=True.")
                ret.node = node
                ret.newtoken = newtoken
                raise ret
            if newtoken.tag not in self.keys():
                if not create_automatically:
                    ret = Exceptions.Node.NodeNotFoundException("{}/{}".format(node.full_name(),repr(newtoken)))
                    ret.node = node
                    ret.newtoken = newtoken
                    ret.remaining_identifier = "/".join(sections[i:])
                    raise ret
            nodelist = super(defaultdict,node).__getitem__(newtoken.tag)
            indexerror = None
            try:
                if newtoken.index not in nodelist.keys():
                    if not create_automatically:
                        ret = Exceptions.Node.NodeNotFoundException("{}/{}".format(node.full_name(),repr(newtoken)))
                        ret.node = node
                        ret.newtoken = newtoken
                        ret.remaining_identifier = "/".join(sections[i:])
                        raise ret
                newnode = nodelist.__getitem__(newtoken.index,create_indeterminates)
            except IndexError:
                indexerror = "Failed to find or create Traversable node {}:{}".format(newtoken.tag,newtoken.index)
            if indexerror:
                raise IndexError(indexerror)
            if newnode.parent is None:
                newnode.parent = node
            node = newnode
            if not node.token:
                if newtoken.is_indeterminate():
                    newtoken.index = max(nodelist.keys())
                if newtoken.index < 0:
                    newtoken.index = list(sorted(nodelist.keys()))[newtoken.index]
                node.token = newtoken
        if self.transparent_referencing:
            return node.data
        else:
            return node

    # If a node was replaced, will return the old node, otherwise, will return
    # the newly created node. That is, it will return the value that __getitem__
    # would have returned before the __setitem__ operation was performed.
    def __setitem__(self, key, value):
        if isinstance(value,TraversableList):
            return super(defaultdict,self).__setitem__(key, value)
        temp_transparent_referencing = self.transparent_referencing
        self.transparent_referencing = False
        node = self.__getitem__(key,create_indeterminates=True)
        self.transparent_referencing = temp_transparent_referencing
        ret = node
        if node.parent is None:
            raise Exceptions.Traversable.RootNodeAssignmentException("No assignment allowed to the root node.")
        if isinstance(value,Traversable):
            token = node.token
            newnode = node.parent
            node.expired = True
            node = newnode
            nodelist = super(defaultdict,node).__getitem__(token.tag)
            nodelist[token.index] = value
            value.parent = node
            value.token = token
            node = value
        else:
            node.data = value
            node.phantom = False
        while node.parent is not None:
            if not node.phantom:
                node.parent.phantom = False
            if node.token not in node.parent.order:
                node.parent.order.append(node.token)
            node = node.parent
        return ret

    def __iter__(self):
        return self.children()

    def children(self,ordered=False):
        ret = []
        if ordered:
            for token in self.order:
                ret.append(super(defaultdict,self).__getitem__(token.tag)[token.index])
        else:
            for travlist in self.values():
                for trav in travlist.values():
                    ret.append(trav)
        return ret

    def traverse(self, ordered=False, include_body_nodes=False):
        ret = []
        #print("traverse called on {}".format(self.full_name()))
        if include_body_nodes:
            ret.append(self)
        for trav in self.children(ordered):
            if trav.is_leaf():
                ret.append(trav)
            else:
                # Phantom nodes are not considered leaf nodes, so we need to consider then
                # separately here.
                if ordered is False and trav.phantom:
                    ret.append(trav)
                else:
                    ret.extend(trav.traverse(ordered))
        return ret

    def __hash__(self):
        return hash(self.full_name())

    def __tracer_identifier__(self):
        return self.full_name()#+" "+str(id(self))

    def display(self, show_phantom=False, _prefix=""):
        ordered_children = self.children(True)
        if show_phantom:
            all_children = set(child for child in self.children(False))
            phantom_children = all_children - set(ordered_children)
        s = _prefix + repr(self) + "\n"
        for child in ordered_children:
            s += child.display(show_phantom = show_phantom, _prefix = _prefix + "| ")
        if show_phantom:
            for child in phantom_children:
                s += child.display(show_phantom = show_phantom, _prefix = _prefix + "| ")
        return s

    def __repr__(self):
        s = self.name()
        if not s:
            s = "root"
        if self.is_leaf():
            s += " {{{}}}".format(repr(self.data))
        if self.phantom:
            s += " (Phantom)"
        return s

