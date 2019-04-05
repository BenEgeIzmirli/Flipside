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

