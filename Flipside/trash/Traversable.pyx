from collections import defaultdict
from libc.stdint cimport uint8_t,int8_t,uint32_t,int32_t,uint64_t,int64_t
from libc.std

cdef class Token:
    uint8_t* tag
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

class TraversableList(defaultdict,metaclass=Tracer):
    def __init__(self,parent):
        def TraversableFactory():
            return Traversable(parent)
        defaultdict.__init__(self, TraversableFactory)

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


class Traversable(defaultdict,metaclass=Tracer):
    def __init__(self,parent=None):
        self.order = []
        self.parent = parent
        self.token = Token() if parent == None else None
        self.phantom = True
        self.data = None

        def TraversableListFactory():
            return TraversableList(self)
        defaultdict.__init__(self, TraversableListFactory)

    def root(self):
        ret = self
        while ret.parent:
            ret = ret.parent
        return ret

    @tracer_ignore
    def name(self):
        return repr(self.token)

    @tracer_ignore
    def full_name(self):
        if not self.parent:
            return ""
        return self.parent.full_name() + "/" + self.name()
        # heritage = [self]
        # while heritage[-1].parent:
        #     heritage.append(heritage[-1].parent)
        # return "/" + "/".join(node.name() for node in reversed(heritage))

    def is_leaf(self):
        return self.data != None

    def __getitem__(self, identifier):
        node = self.root() if identifier[0] == "/" else self
        for tokenstr in identifier.split("/"):
            if not tokenstr or tokenstr == ".":
                continue
            if tokenstr == "..":
                if not node.parent:
                    raise Exception("Cannot traverse up from root node in identifier {}".format(identifier))
                node = node.parent
                continue
            if node.data:
                raise Exception("Trying to define children of a leaf node: {}".format(identifier))
            newtoken = Token(tokenstr)
            nodelist = super(self.__class__,node).__getitem__(newtoken.tag)
            node = nodelist[newtoken.index]
            if newtoken.is_indeterminate():
                newtoken.index = max(nodelist.keys())
            node.token = newtoken
        return node

    def __setitem__(self, key, value):
        if isinstance(value,TraversableList):
            return super().__setitem__(key, value)
        node = self[key]
        if isinstance(value,Traversable):
            token = node.token
            node = node.parent
            if not node:
                raise Exception("No assignment allowed to the root node.")
            nodelist = super(self.__class__,node).__getitem__(token.tag)
            nodelist[token.index] = value
            node = value
            node.token = token
        else:
            node.data = value
            node.phantom = False
        parent = node.parent
        if not parent:
            raise Exception("No assignment allowed to the root node.")
        if not node.phantom:
            while parent:
                parent.phantom = False
                parent = parent.parent
        node.parent.order.append(node.token)

    def __iter__(self):
        return self.children()

    def children(self,ordered=False):
        ret = []
        if ordered:
            for token in self.order:
                ret.append(super().__getitem__(token.tag)[token.index])
        else:
            for travlist in self.values():
                for trav in travlist.values():
                    ret.append(trav)
        return ret

    def traverse(self, ordered=False):
        ret = []
        for trav in self.children(ordered):
            ret.append(trav)
            ret.extend(trav.traverse(ordered))
        return ret

    def __setattr__(self,*args,**kwargs):
        return super().__setattr__(*args,**kwargs)

    @tracer_ignore
    def __hash__(self):
        return hash(self.full_name())

    def __tracer_identifier__(self):
        return self.full_name()

    def display(self, show_phantom=False, _prefix=""):
        ordered_children = self.children(True)
        if show_phantom:
            all_children = set(child for child in self.children(False))
            phantom_children = all_children - set(ordered_children)
        s = _prefix + repr(self) + "\n"
        for child in ordered_children:
            s += child.display(_prefix + "| ")
        if show_phantom:
            for child in phantom_children:
                s += child.display(_prefix + "| ")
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
