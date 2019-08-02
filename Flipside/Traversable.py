from collections import defaultdict

class Token:
    def __init__(self,tokenstr=None):
        # root node token
        if tokenstr == None:
            tag = None
            index = None
        elif ":" in tokenstr:
            spl = tokenstr.split(":")
            if len(spl) > 2:
                raise Exception("Failed to parse token {}".format(tokenstr))

            tag = spl[0]
            if not tag:
                raise Exception("Tag cannot be None in {}".format(tokenstr))
            # If an indeterminate index is specified (the token ends
            # with a colon), then index will be None.
            index = None if not spl[1] else int(spl[1])
        else:
            tag = tokenstr
            # by default, a tag with no colon evaluates to index=0
            index = 0
        self.tag = tag
        self.index = index

    def deepcopy(self):
        return self.__class__(repr(self))

    def is_indeterminate(self):
        if not self.tag:
            return False # is root token
        return self.index == None

    def __repr__(self):
        if self.tag: # nonroot node
            if self.index: # determinate, nonzero index
                return "{}:{}".format(self.tag,self.index)
            if self.index == None: # indeterminate index
                return "{}:".format(self.tag)
            return self.tag # determinate, zero index
        return "" # root node

    def __eq__(self,other):
        return self.index == other.index and self.tag == other.tag

class TraversableList(defaultdict):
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

    def __getitem__(self, tag):
        if tag == None: # Indeterminate indexing, adding a sequential element
            if len(self):
                tag = max(self.keys())+1
            else:
                tag = 0
        elif type(tag) != int:
            raise Exception("TraversableList indices must be integers, got {}".format(type(tag)))
        elif tag < 0:
            tag = list(sorted(self.keys()))[tag]
        return super().__getitem__(tag)

class NodeNotFoundException(Exception):
    pass

class Traversable(defaultdict):
    def __init__(self,parent=None):
        self.order = []
        self.parent = parent
        self.token = Token() if parent == None else None
        self.phantom = True
        self.expired = False
        self.data = None

        def TraversableListFactory():
            return TraversableList(self)
        defaultdict.__init__(self, TraversableListFactory)

    def remove(self,child):
        if child.token not in self.order:
            raise Exception("child {} not found in this object.".format(child.token))
        self.order.remove(child.token)
        travlist = super(defaultdict,self).__getitem__(child.token.tag)
        travlist.remove(child.token.index)
        if not len(travlist):
            super(defaultdict,self).__delitem__(child.token.tag)
        child.parent = None
        return child

    def replace(self,child,replacer):
        if not isinstance(replacer,Traversable):
            raise Exception("can only replace a Traversable node with a Traversable object, got {}".format(type(replacer).__name__))
        if not self.exists(repr(child.token)):
            raise Exception("node {} doesn't have a child {} to replace".format(self.full_name(),child.full_name()))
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
        # heritage = [self]
        # while heritage[-1].parent:
        #     heritage.append(heritage[-1].parent)
        # return "/" + "/".join(node.name() for node in reversed(heritage))

    def is_leaf(self):
        return len(self.keys()) == 0 and not self.phantom # self.data != None

    def exists(self,identifier):
        try:
            self.__getitem__(identifier,False)
        except NodeNotFoundException:
            return False
        return True

    def __getitem__(self, identifier, create_automatically = True):
        if len(identifier) == 0:
            return self
        node = self.root() if identifier[0] == "/" else self
        sections = list(filter(None,identifier.split("/")))
        for i, tokenstr in enumerate(sections):
            if not tokenstr or tokenstr == ".":
                continue
            if tokenstr == "..":
                if node.parent is None:
                    raise Exception("Cannot traverse up from root node in identifier {}".format(identifier))
                node = node.parent
                continue
            if node.data is not None:
                node.data = None
                #raise Exception("Trying to define or access children of a leaf node: {}".format(identifier))
            newtoken = Token(tokenstr)
            if newtoken.tag not in self.keys():
                if not create_automatically:
                    raise NodeNotFoundException("{}/{}".format(node.full_name(),repr(newtoken)))
            nodelist = super(defaultdict,node).__getitem__(newtoken.tag)
            node_was_created = False
            indexerror = None
            try:
                if newtoken.index not in nodelist.keys():
                    if not create_automatically:
                        raise NodeNotFoundException("{}/{}".format(node.full_name(),repr(newtoken)))
                    else:
                        node_was_created = True
                newnode = nodelist[newtoken.index]
            except IndexError:
                indexerror = "Failed to find or create node {}:{}".format(newtoken.tag,newtoken.index)
            if indexerror:
                raise IndexError(indexerror)
            if newnode.parent is None:
                newnode.parent = node
            if node_was_created:
                pass
            node = newnode
            if not node.token:
                if newtoken.is_indeterminate():
                    newtoken.index = max(nodelist.keys())
                if newtoken.index < 0:
                    newtoken.index = list(sorted(nodelist.keys()))[newtoken.index]
                node.token = newtoken
        return node

    # If a node was replaced, will return the old node, otherwise, will return
    # the newly created node. That is, it will return the value that __getitem__
    # would have returned before the __setitem__ operation was performed.
    def __setitem__(self, key, value):
        if isinstance(value,TraversableList):
            return super(defaultdict,self).__setitem__(key, value)
        node = self[key]
        ret = node
        if node.parent is None:
            raise Exception("No assignment allowed to the root node.")
        if isinstance(value,Traversable):
            token = node.token
            newnode = node.parent
            node.expired = True
            node = newnode
            # if node.parent is None:
            #     raise Exception("No assignment allowed to the root node. (key={})".format(key))
            # if token.tag in self.keys():
            #     nodelist = super(defaultdict,node).__getitem__(token.tag)
            #     del nodelist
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

