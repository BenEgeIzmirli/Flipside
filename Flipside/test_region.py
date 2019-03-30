from unittest import TestCase
from Flipside.DataClasses import *

class TestRegion(TestCase):
    def basic_region(self):
        # class MyRegion(Region):
        #     def flip(self):
        #         self["a"] = UInt(8,5,5)
        #         self["b"] = String("hi world")
        #         self["c"] = MySubRegion
        # print(dir(MyRegion()))
        class MyRegion(Region):
            def flip(self):
                self["a"] = UInt(8,5,5)
                self["b"] = String("hi world")
                self["c"] = MySubRegion
        # print(dir(MyRegion()))
        class MySubRegion(Region):
            def flip(self):
                self["a"] = self["/a"] + 1
                self["b"] = String("hi again")
        # print(dir(MySubRegion()))
        return MyRegion

    def test_basic(self):
        reg = self.basic_region()()
        reg._flip()
        # TODO: Wrapper does not play well with descriptor objects. Remove Wrapper from the framework, it sux.
        print(reg.display())
        self.assertEqual(reg.dataobj.tobytes(),b'\x05hi world\x07hi again')