from unittest import TestCase
from Flipside.Region import *
import numpy

class TestNode(TestCase):

    class int_dc(DataClass):
        datatype = int
        bitnum = Parameter(typing=[int])
        lower = Parameter(typing=[int])
        upper = Parameter(typing=[int])
        def new_value(self):
            return numpy.random.randint(self.lower,self.upper)
        def match_consume(self,dataobj):
            if len(dataobj) < self.bitnum:
                return None
            return self.bitnum
        def match_validate(self,dataobj):
            j = dataobj.to_int()
            if j<self.lower or j>self.upper:
                return None
            return j
        def give_dataobj(self):
            ret = Data()
            ret.add(self.value,self.bitnum)
            return ret

    class variable_bitnum_int_modulo_dc(DataClass):

        datatype = int

        bitnum = Parameter(typing=[int])

        i = Parameter(typing=[int],print_accesses=True)

        def new_value(self):
            return (self.i+5)%10

        def match_consume(self,dataobj):
            if len(dataobj) < self.bitnum:
                return None
            return self.bitnum

        def match_validate(self,dataobj):
            j = dataobj.to_int()
            if j == (self.i+5)%10:
                return j
            return None

        def give_dataobj(self):
            ret = Data()
            ret.add(self.value,self.bitnum)
            return ret

    class int_modulo_dc(variable_bitnum_int_modulo_dc):
        bitnum = 4

    class nondeterministic_int_modulo_dc(DataClass):
        datatype = int
        nondeterministic = True
        bitnum = 4
        i = Parameter(typing=[int])

        def new_value(self):
            return numpy.random.randint(0,self.i)

        def match_consume(self,dataobj):
            if len(dataobj) < self.bitnum:
                return None
            return self.bitnum

        def match_validate(self,dataobj):
            j = dataobj.to_int()
            if j >= 0 and j < self.i:
                return j
            return None

        def give_dataobj(self):
            ret = Data()
            ret.add(self.value,self.bitnum)
            return ret

    def test_basic(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_modulo_dc(0)

        r = MyRegion()
        r.generate()
        self.assertEqual(r.dataobj.to01(),"0101")

    def test_cross_references(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_modulo_dc(0)
                self["b"] = TestNode.int_modulo_dc(self["a"] + 1)

        r = MyRegion()
        r.generate()
        self.assertEqual(r.dataobj.tobytes(),b"\x51")

        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_modulo_dc(self["b"] + 1)
                self["b"] = TestNode.int_modulo_dc(0)

        r = MyRegion()
        r.generate()
        self.assertEqual(r.dataobj.tobytes(),b"\x15")

    def test_negative_indexed_forward_references_generation(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = self["b:-1"]
                self["b:"] = TestNode.int_modulo_dc(0)
                self["b:"] = TestNode.int_modulo_dc(0)
                self["b:"] = TestNode.int_modulo_dc(1)

        r = MyRegion()
        r.generate()
        self.assertEqual(r.dataobj.tobytes(),b"\x65\x56")

    def test_parsing_basic(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_modulo_dc(0)
                self["b"] = TestNode.int_modulo_dc(1)

        r = MyRegion()
        r.parse(b"\x56")
        self.assertEqual(r["a"].value,5)
        self.assertEqual(r["b"].value,6)

        self.assertRaises(FatalParseError,r.parse,b"\x78")

    def test_parsing_forward_references(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_modulo_dc(self["b"] + 1)
                self["b"] = TestNode.int_modulo_dc(1)

        r = MyRegion()
        r.parse(b"\x26")

        self.assertRaises(FatalParseError,r.parse,b"\x36")

    def test_parse_tree(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_modulo_dc(self["b"] + 1)
                self["b"] = TestNode.int_modulo_dc(1)

        r = MyRegion()

        parse_tree = r.parse(b"\x26")

        self.assertEqual(parse_tree["a"], 2)
        self.assertEqual(parse_tree["b"], 6)

    def test_loop_generation(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_dc(8,0,255)
                for i in self.STAR():
                    self["b:"] = TestNode.int_dc(8,0,255)

        r = MyRegion()
        r.generate()
        print(r.dataobj)

    def test_loop_parsing(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_dc(8,0,255)
                for i in self.STAR():
                    self["b:"] = TestNode.int_dc(8,0,255)

        r = MyRegion()
        parse_tree = r.parse(b"\x0a\x0b\x0b")

        self.assertEqual(parse_tree["b:1"],0xb)

    def test_loop_parsing_with_cross_references(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_dc(8,0,255)
                for i in self.STAR():
                    self["b:"] = TestNode.int_dc(8,self["a"],self["a"])

        r = MyRegion()
        parse_tree = r.parse(b"\x0a\x0a\x0a")

        self.assertEqual(parse_tree["b:1"], 0xa)

    def test_loop_parsing_with_forward_references(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_dc(8,0,255)
                for i in self.STAR():
                    self["b:"] = TestNode.int_dc(8,self["c"],self["c"])
                self["c"] = TestNode.int_dc(8,0,255)
                for i in self.STAR():
                    self["d:"] = TestNode.int_dc(8,0,255)

        r = MyRegion()
        parse_tree = r.parse(b"\x01\x02\x02\x02\x03\x04")

        self.assertEqual(parse_tree["a"], 1)
        self.assertEqual(parse_tree["b:0"], 2)
        self.assertEqual(parse_tree["b:1"], 2)
        self.assertEqual(parse_tree["c"], 2)
        self.assertEqual(parse_tree["d:0"], 3)
        self.assertEqual(parse_tree["d:1"], 4)

    def test_nested_loop_parsing(self):
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_dc(8, 0, 0)
                for i in self.STAR():
                    self["b:"] = TestNode.int_dc(8, 1, 1)
                    for j in self.STAR():
                        self["c:"] = TestNode.int_dc(8, 0, 255)
                    self["d:"] = TestNode.int_dc(8, 2, 2)
                self["e"] = TestNode.int_dc(8, 3, 3)

        r = MyRegion()
        parse_tree = r.parse(b"\x00\x01\x69\x69\x02\x01\x69\x02\x03")

        self.assertEqual(parse_tree["a"], 0)

        self.assertEqual(parse_tree["b:0"], 1)
        self.assertEqual(parse_tree["c:0"], 0x69)
        self.assertEqual(parse_tree["c:1"], 0x69)
        self.assertEqual(parse_tree["d:0"], 2)

        self.assertEqual(parse_tree["b:1"], 1)
        self.assertEqual(parse_tree["c:2"], 0x69)
        self.assertEqual(parse_tree["d:1"], 2)

        self.assertEqual(parse_tree["e"], 3)

    def test_nested_loop_parsing_with_subregions(self):
        class MySubRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_dc(8, 1, 1)
                for j in self.STAR():
                    self["b:"] = TestNode.int_dc(8, 0, 255)
                self["c"] = TestNode.int_dc(8, 2, 2)
        class MyRegion(Region):
            def flip(self):
                self["a"] = TestNode.int_dc(8, 0, 0)
                for i in self.STAR():
                    self["b:"] = MySubRegion()
                self["c"] = TestNode.int_dc(8, 3, 3)

        r = MyRegion()
        parse_tree = r.parse(b"\x00\x01\x69\x69\x02\x01\x69\x02\x03")

        self.assertEqual(parse_tree["a"], 0)

        self.assertEqual(parse_tree["b:0/a"], 1)
        self.assertEqual(parse_tree["b:0/b:0"], 0x69)
        self.assertEqual(parse_tree["b:0/b:1"], 0x69)
        self.assertEqual(parse_tree["b:0/c"], 2)

        self.assertEqual(parse_tree["b:1/a"], 1)
        self.assertEqual(parse_tree["b:1/b:0"], 0x69)
        self.assertEqual(parse_tree["b:1/c"], 2)

        self.assertEqual(parse_tree["c"], 3)

    # todo: write tests for state variables













