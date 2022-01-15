from unittest import TestCase
from Flipside.DataClasses import *
from Flipside.Region import Region
from Flipside.Traversable import *
from random import randint
from Flipside.Syntax import *
from Flipside.Config import Config

class TestRegion(TestCase):

    def test_basic(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,5,5)
                self["b"] = String("hi world")
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'\x05hi world')

    def test_endianness(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(32,5,5)
                self["b"] = UInt(32,6,6, endianness='little')
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'\x00\x00\x00\x05\x06\x00\x00\x00')

        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(32,5,5)
                with Config(ENDIANNESS='little'):
                    self["b"] = UInt(32,6,6)
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.dataobj.tobytes(),b'\x00\x00\x00\x05\x06\x00\x00\x00')

    def test_matching(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(32,5,5)
                self["b"] = UInt(32,6,6, endianness='little')
                self["c"] = RandomBytes(5)
        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.match(b'\x00\x00\x00\x05\x06\x00\x00\x00hello').length, 104)

    def test_nonstrict_parsing(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(32,5,5)
                self["b"] = UInt(32,6,6, endianness='little')
                self["c"] = RandomBytes(5)
        reg = MyRegion()
        reg.generate()
        parsed = reg.parse(b'\x00\x00\x00\x07\x08\x00\x00\x00world', strict=False)
        self.assertIsNotNone(parsed)
        self.assertEqual(reg["b"], 8)
        self.assertEqual(reg["c"], b'world')

    def test_fuzzed_generation_after_parse(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(32, 5, 5)
                self["b"] = UInt(32, 6, 6, endianness='little')
                self["c"] = Bytes(b'hello')

        reg = MyRegion()
        reg.generate()
        parsed = reg.parse(b'\x00\x00\x00\x07\x08\x00\x00\x00world', strict=False)
        self.assertIsNotNone(parsed)
        reg.mangle_values()
        self.assertEqual(reg["b"], 8)
        with Config(INTEGER_STRICTNESS=-1.):
            reg.generate()
            parsed = reg.parse(b'\x00\x00\x00\x07\x08\x00\x00\x00world', strict=False)
            self.assertIsNotNone(parsed)
            reg.mangle_values()
            self.assertNotEqual(reg["b"], 8)

    def test_parse_after_strict_generation(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(32, 5, 5)
                self["b"] = UInt(32, 6, 6, endianness='little')
                self["c"] = Bytes(b'hello')

        reg = MyRegion()
        for i in range(100):
            reg.generate()
            self.assertIsNotNone(reg.parse(reg.dataobj.tobytes()))

    def test_bitlength(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(32, 5, 5)
                self["b"] = UInt(8, 6, 6, endianness='little')
                self["c"] = Bytes(b'hello')
                self["d"] = UInt(6, 5, 5)

        reg = MyRegion()
        reg.generate()
        self.assertEqual(reg.bitlength(), 32+8+(8*5)+6)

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

    def test_immediate_conditionals(self):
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
                # we need to use the capitalized Len function, because by default, Python
                # takes the result of __len__ and feeds it into __index__ which requires
                # that the return value of __len__ is an integer, while we want it to
                # return a lazily-evaluated integer as a LazyClass instance.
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
                self["/b/d"] = self["/a"]
        r = A()
        r.generate()
        r["b"].merge(B())
        self.assertEqual(r.dataobj.tobytes(),b"\x05\x00\x07\x00\x05")

        # Test 1.2
        class B(Region):
            def flip(self):
                self["c"] = UInt(8,11)
        r = A()
        r.generate()
        r["b"].merge(B())
        self.assertEqual(r.dataobj.tobytes(),b"\x05\x00\x0b\x00")

        # Test 2.3
        class B(Region):
            def flip(self):
                self["d"] = UInt(8, 11)
        r = A()
        r.generate()
        r["b"].merge(B())
        self.assertEqual(r.dataobj.tobytes(),b"\x05\x00\x07\x00\x0b")

    def test_node_removal(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,1)
                self["b"] = UInt(8,2)
        r = MyRegion()
        r.generate()
        r["b"].remove()
        self.assertEqual(r.dataobj.tobytes(),b"\x01")

    def test_conditional_generation_with_subregions(self):

        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,0,3)
                self["b"] = ThenRegion() if self["a"]<2 else ElseRegion()
        class ThenRegion(Region):
            def flip(self):
                self["c"] = UInt(8,0xa) if self["/a"]==0 else UInt(8,0xb)
        class ElseRegion(Region):
            def flip(self):
                self["c"] = UInt(8,0xc)

        # note: it may be necessary to handle Conditional objects differently
        # in the Region.__setitem__ logic.

        r = MyRegion()
        r.generate()

        print(r.tree.display())
        rbytes = r.dataobj.tobytes()
        print(r.tree.display())
        if int(rbytes[0]) == 0:
            self.assertEqual(int(rbytes[1]),0xa)
        elif int(rbytes[0]) == 1:
            self.assertEqual(int(rbytes[1]),0xb)
        else:
            self.assertEqual(int(rbytes[1]),0xc)

    def test_forward_reference_into_conditional_generation(self):
        class MyRegion(Region):
            def flip(self):
                self["sum"] = self["b/c"]+1
                self["a"] = UInt(8,0,3)
                self["b"] = ThenRegion() if self["a"]<2 else ElseRegion()
        class ThenRegion(Region):
            def flip(self):
                self["c"] = UInt(8,0xa) if self["/a"]==0 else UInt(8,0xb)
        class ElseRegion(Region):
            def flip(self):
                self["c"] = UInt(8,0xc)


        # The issue in this test case is that the /b node is marked phantom
        # (as it has children), so assigning a LazyClass to it has undefined behavior.


        r = MyRegion()
        r.generate()
        print(r.tree.display(show_phantom=True))
        rbytes = r.dataobj.tobytes()
        print(r.tree.display(show_phantom=True))
        print(rbytes)
        self.assertEqual(int(rbytes[0]),int(rbytes[2])+1)
