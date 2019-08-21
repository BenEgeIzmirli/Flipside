from unittest import TestCase
from Flipside.DataClasses import *
from Flipside.Region import Region
from random import randint
from urllib.parse import urlparse

class TestRegion(TestCase):
    def test_basic(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,5,5)
                self["b"] = String("hi world")
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'\x05hi world')

    def test_region_arithmetic(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8, 0, 100)
                self["b"] = MySubRegion()

        class MySubRegion(Region):
            def flip(self):
                self["a"] = (self["/a"] + 1) * 2

        for i in range(1):
            reg = MyRegion()
            reg.generate()
            nums = [int(b) for b in reg.dataobj.tobytes()]
            self.assertEqual(nums[1],(nums[0]+1)*2)

    def test_bitwise_regions(self):
        class MyRegion(Region):
            def flip(self):
                self["byte:"] = UInt(3,MAXVAL)
                self["byte:"] = UInt(2,0)
                self["byte:"] = UInt(3,MAXVAL)
        reg = MyRegion()
        reg.generate()
        num = int(reg.dataobj.tobytes()[0])
        self.assertEqual(num, int("11100111",2))

    def test_conditionals(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(2)
                if self["a"]:
                    self["b"] = UInt(6,MAXVAL)
                else:
                    self["b"] = UInt(6,0)
        for i in range(20):
            reg = MyRegion()
            reg.generate()
            num = int(reg.dataobj.tobytes()[0])
            n1 = num >> 6
            n2 = num & 0x3f
            if n1:
                self.assertEqual(n2,0x3f)
            else:
                self.assertEqual(n2,0)

    def test_forward_references(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = self["b"] * 5
                self["b"] = UInt(8,0,50)
        for i in range(10):
            reg = MyRegion()
            reg.generate()
            nums = [int(b) for b in reg.dataobj.tobytes()]
            self.assertEqual(nums[0],nums[1]*5)

    def test_nested_references(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8)
                self["b"] = UInt(8,0,self["a"])
                self["c"] = UInt(8,0,self["d"])
                self["d"] = UInt(8)
        for i in range(20):
            reg = MyRegion()
            reg.generate()
            nums = [int(b) for b in reg.dataobj.tobytes()]
            self.assertGreaterEqual(nums[0],nums[1])
            self.assertGreaterEqual(nums[3],nums[2])

    def test_subclass_arg_passing(self):
        class MyRegion(Region):
            def flip(self):
                self["hi"] = String("hello")
                for i in range(5):
                    self["a:"] = MySubRegion(i)
        class MySubRegion(Region):
            def flip(self,i):
                self["a"] = UInt(8,i)
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'hello\x00\x01\x02\x03\x04')

    def test_reassigning_values(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,5)
                self["b"] = self["a"] + 1
                self["a"] = UInt(8,7)
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'\x07\x08')

    def test_len(self):
        class MyRegion(Region):
            testing=True
            def flip(self):
                self["length"] = UInt(8,Len(self["data"]))
                self["data"] = String("")
                while randint(0,5):
                    self["data"] += b"e"
        reg = MyRegion()
        reg.generate()

        b = reg.dataobj.tobytes()
        self.assertEqual(len(b),int(b[0]+1))

    def test_dataclass_region_mixing(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,self["b"]+1)
                self["b"] = UInt(8,5)
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'\x06\x05')

    def test_modify_after_solidify(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = MySubRegion()
                self["a"].solidify()
                self["a/b"] = UInt(8,5)
        class MySubRegion(Region):
            def flip(self):
                self["b"] = UInt(8,3)
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'\x05')

    def test_iops(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,5)
                self["a"] += 2
                self["a"] %= 5
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'\x02')

    def test_non_iop_self_modifications(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,5)
                self["a"] = self["a"] + UInt(8,7)
                self["a"] = self["a"]
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'\x0C')

    def test_empty_subregion(self):
        class MySubRegion(Region):
            def flip(self):
                pass
        class MyRegion(Region):
            def flip(self):
                self["a"] = MySubRegion()
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'')

    # This one is not really a test, more for visual inspection of the output.
    def test_URL_spec(self):
        from Flipside.Generators.URL import BaseURLClass
        class URL(BaseURLClass):
            STRING_STRICTNESS = 0.95
            UNICODE_ENCODING_STYLE = "\\u{}{}"
            INNOVATION_STRICTNESS = 0.8
            TREE_MANGLE_STRICTNESS = 0.5

            RANDOMSTRING_LENGTH_STRICTNESS = 0.
            RANDOMSTRING_MAXLENGTH_MULTIPLIER = 100

        testparseresult = urlparse("https://google.com?test=https%3A%2F%2Fgoogle.com%2F%0A")

        for i in range(10):
            url = URL(pr=testparseresult)
            url.generate()
            print(url.dataobj.tobytes())

    def test_JSON_spec(self):
        from Flipside.Generators.JSON import JSON_object
        class _JSON_object(JSON_object):
            STRING_STRICTNESS = 0.9
            TREE_MANGLE_STRICTNESS = 0.97
            TREE_MANGLE_OPERATIONS = {
                "move_swap": 0.0,
                "move_randomly": 0.0,

                "duplicate_consecutive": 1.0,
                "duplicate_randomly": 1.0,

                "remove_randomly": 1.0
            }
        for i in range(10):
            j = _JSON_object({"publisherDomain":"casabatest.com"})
            j.generate()
            print(j.dataobj.tobytes())

    def test_config_scoping(self):
        class MySubRegion(Region):
            INTEGER_STRICTNESS = -1
            def flip(self):
                self["b"] = UInt(8,self["../a"])
        class MyRegion(Region):
            INTEGER_STRICTNESS = 1
            def flip(self):
                self["a"] = UInt(8)
                self["b"] = UInt(8,self["a"])
                self["child"] = MySubRegion()
        for i in range(10):
            reg = MyRegion()
            reg.generate()
            out = reg.dataobj.tobytes()
            self.assertEqual(out[0],out[1])
            self.assertNotEqual(out[0],out[2])

    def test_node_expiry(self):
        class MyRegion(Region):
            def flip(self,expire_in_flipfunction=False):
                self["a"] = UInt(8,5)
                self["b"] = UInt(8,7)
                if expire_in_flipfunction:
                    self["a"].expire(self["b"])

        reg = MyRegion(True)
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b"\x07\x07")

        reg = MyRegion(False)
        reg.generate()
        reg["a"].expire(reg["b"])
        self.assertEqual(reg.dataobj.tobytes(),b"\x07\x07")

    def test_merge_predicate(self):
        class MyRegion(Region):
            __merge_predicate__ = "/a/b"
            def flip(self):
                self["c"] = UInt(8,5)
                self["../d"] = UInt(8,7)
        r = MyRegion()
        r.generate()
        self.assertEqual(r.dataobj.tobytes(),b"\x05\x07")

    def test_merge(self):
        class A(Region):
            def flip(self):
                self["a"] = UInt(8,5)
                self["b"] = ASubRegion()
        class ASubRegion(Region):
            def flip(self):
                self["placeholder:"] = UInt(8,0)
                self["c"] = UInt(8,7)
                self["placeholder:"] = UInt(8,0)

        # We want to test the cases 1.1, 1.2, 2.2, and 2.3 from the merge() comments.

        # Test 1.1
        class B(Region):
            def flip(self):
                self["d"] = self["../a"]
        r = A()
        r.generate()
        print(r.tree.display(show_phantom=True))
        r["b"].merge(B)
        print(r.tree.display(show_phantom=True))
        self.assertEqual(r.dataobj.tobytes(),b"\x05\x00\x07\x00\x05")

        # Test 1.2
        class B(Region):
            def flip(self):
                self["c"] = UInt(8,11)
        r = A()
        r.generate()
        r["b"].merge(B)
        self.assertEqual(r.dataobj.tobytes(),b"\x05\x00\x0b\x00")

        # Test 2.3
        class B(Region):
            def flip(self):
                self["d"] = UInt(8, 11)
        r = A()
        r.generate()
        r["b"].merge(B)
        self.assertEqual(r.dataobj.tobytes(),b"\x05\x00\x07\x00\x0b")

    # This test just confirms that the matching functionality is able to identify
    # matches for the simplest case, non-cross-referenced terminal nodes.
    def test_match_terminal_non_xref(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,5)
                self["b"] = Bytes("\x07")
                self["c"] = RandomAscii(5)

        r = MyRegion()
        r.generate()
        match = r.match(b"\x05\x07AAAAA\x69\x69")
        self.assertIsNotNone(match)
        match = r.match(b"\x03\x07AAAAA\x69\x69")
        self.assertIsNone(match)
        match = r.match(b"\x05\x09AAAAA\x69\x69")
        self.assertIsNone(match)

    # This test checks that, if one node is matched already, and another node
    # as a backward-reference to the first node's value, then the node
    # successfully ingests and validates the new node.
    def test_match_terminal_backwards_xref(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,0,4)
                self["b"] = RandomAscii(self["a"])

        r = MyRegion()
        r.generate()
        match = r.match(b"\x03ABCD")
        self.assertEqual(match["b"],b"ABC")

    # This test confirms the following properties of the non-terminal matching
    # functionality:
    #    - Matches arbitrary-length content greedily
    #    - Backtracks successfully to satisfy remaining subexpressions
    def test_match_non_terminal_non_xref(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = RandomAscii(FS_STAR)

        r = MyRegion()
        r.generate()
        match = r.match(b"ABCD")
        self.assertEqual(match["a"],b"ABCD")

        class MyRegion(Region):
            def flip(self):
                self["a"] = RandomAscii(FS_STAR)
                self["b"] = String("AA")

        r = MyRegion()
        r.generate()
        match = r.match(b"ABCDAA")
        self.assertEqual(match["a"],b"ABCD")
        self.assertEqual(match["b"],b"AA")

    # The two test cases below, if you can get them working with a generic and
    # elegantly coded solution, you are a genius. I have thought about this for
    # a long while, and every approach to supporting forward references in
    # matching groups requires a complicated recursive resolution that requires
    # mixed knowledge of the lengths, acceptable values, and already-decided
    # values of various nodes of either forward-referenced or backward-referenced
    # variety. Combining this into a concise interface was too difficult a task
    # for the amount of time I was willing to spend on it, but it would be supremely
    # cool to see a working solution.
    # ---------------------------------------
    # # Tests the case where the region consists only of terminal symbols, but
    # # the length of the symbols are dependent on forward references.
    # def test_match_terminal_xref(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = RandomAscii(self["b"])
    #             self["b"] = UInt(8,4)
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"asd\x03")
    #     self.assertIsNotNone(match)
    #
    # # Tests the case where the region consists of a mix of terminal and
    # # non-terminal symbols, with forward references. This is intended to be
    # # the most comprehensive test case I can manage.
    # def test_match_non_terminal_xref(self):
    #     class MyRegion(Region):
    #         def flip(self):
    #             self["a"] = self["c"]*self["e"]
    #             self["b"] = RandomAscii(self["e"])
    #             self["c"] = RandomAscii(self["d"])
    #             self["d"] = UInt(8,0,4)
    #             self["e"] = UInt(8,0,4)
    #
    #     r = MyRegion()
    #     r.generate()
    #     match = r.match(b"AAAABCA\x01\x03")
    #     self.assertEqual(match["a"],b"AAA")
    #     self.assertEqual(match["b"],b"ABC")
    #     self.assertEqual(match["c"],b"A")
    #     self.assertEqual(match["d"],b"\x01")
    #     self.assertEqual(match["e"],b"\x03")