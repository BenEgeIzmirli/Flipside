from unittest import TestCase
import Flipside.Region
from Flipside.DataClasses import *

class TestRegion(TestCase):
    def basic_region(self):
        class MyRegion(Flipside.Region.Region):
            def flip(self):
                self["a"] = UInt(8,5,5)
                self["b"] = String("hi world")
                self["c"] = MySubRegion
        class MySubRegion(Flipside.Region.Region):
            def flip(self):
                self["a"] = UInt(8,7,7)
                self["b"] = String("hi again")
        return MyRegion

    def test_basic(self):
        reg = self.basic_region()()
        reg._flip()
        # print(reg.display())
        # print(reg.dataobj.display())
        print(reg["/c/a"])
        self.assertEqual(reg.dataobj.tobytes(),b'\x05hi world\x07hi again')
        print(reg["/c/a"])
