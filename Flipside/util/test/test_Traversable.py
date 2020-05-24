from unittest import TestCase
from Flipside.util.Traversable import *
import Flipside.util.Exceptions as Exceptions

class TestTraversable(TestCase):
    def make_reference_traversable(self):
        t = Traversable()
        t["a"] = 420
        t["b/a"] = 69
        t["b/b/a"] = 666
        t["b/b/b"]
        for i in range(5):
            t["c:"] = i
        t["d"]
        return t

    def test_children(self):
        t = self.make_reference_traversable()
        self.assertEqual(len(t.children(ordered=False)),8)
        self.assertEqual(len(t.children(ordered=True)),7,msg=repr(t.children(ordered=True)))

    def test_traversal(self):
        t = self.make_reference_traversable()
        self.assertEqual(len(t.traverse(ordered=False)),10)
        self.assertEqual(len(t.traverse(ordered=True)),8)

    def test_assignment(self):
        t = self.make_reference_traversable()
        self.assertEqual(t["a"].data, 420)
        self.assertEqual(t["b/a"].data, 69)

    def test_indexing(self):
        t = self.make_reference_traversable()
        self.assertEqual(t["a"],t["/a"])
        self.assertEqual(t["b/../a"].data,420)
        self.assertEqual(t["b/b/a/.."].data,None)
        self.assertEqual(t["b/b/../a/././."].data,69)
        node = t["b/b"]
        self.assertEqual(node["../a"].data,69)

    def test_overriding(self):
        t = Traversable()
        t["a"] = 1
        t["b"] = 2
        t["a"] = 3
        children = t.children(ordered=True)
        self.assertEqual(len(children),2)
        self.assertEqual(children[0].name(),"a")
        self.assertEqual(children[0].data,3)

    def test_merging(self):
        t1 = self.make_reference_traversable()
        t2 = self.make_reference_traversable()
        t1["d"] = t2
        self.assertEqual(t1["d/a"].data,420)

    def test_phantom(self):
        t = self.make_reference_traversable()
        self.assertTrue(t["d"].phantom)
        self.assertFalse(t["a"].phantom)

    def test_indeterminate_indexing(self):
        t = Traversable()
        t["a:"] = 5 # fine
        def fails_with_indexerror():
            return t["a:"] # should fail because indeterminate indexing is only valid within the LHS of assignment expressions
        self.assertRaises(Exceptions.Traversable.IndeterminateIndexException,fails_with_indexerror)