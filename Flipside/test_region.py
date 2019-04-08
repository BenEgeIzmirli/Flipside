from unittest import TestCase
from Flipside.DataClasses import *

class TestRegion(TestCase):

    def test_basic(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,5,5)
                self["b"] = String("hi world")
        reg = MyRegion()
        reg._flip()
        self.assertEqual(reg.dataobj.tobytes(),b'\x05hi world')

    def test_region_arithmetic(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8, 0, 100)
                self["b"] = MySubRegion

        class MySubRegion(Region):
            def flip(self):
                self["a"] = (self["/a"] + 1) * 2

        for i in range(1):
            reg = MyRegion()
            reg._flip()
            nums = [int(b) for b in reg.dataobj.tobytes()]
            self.assertEqual(nums[1],(nums[0]+1)*2)

    def test_bitwise_regions(self):
        class MyRegion(Region):
            def flip(self):
                self["byte:"] = UInt(3,MAXVAL)
                self["byte:"] = UInt(2,0)
                self["byte:"] = UInt(3,MAXVAL)
        reg = MyRegion()
        reg._flip()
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
            reg._flip()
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
            reg._flip()
            nums = [int(b) for b in reg.dataobj.tobytes()]
            self.assertEqual(nums[0],nums[1]*5)