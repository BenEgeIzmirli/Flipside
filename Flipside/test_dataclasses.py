from unittest import TestCase
from Flipside.DataClasses import *
from Flipside.Data import Data
from Flipside.Region import *
from Flipside.Config import Config
from Flipside.LazyClass import _None
import numpy

class TestDataClasses(TestCase):
    def test_laziness(self):
        u = UInt(8)
        self.assertEqual(u._value, _None)
        u.value
        self.assertNotEqual(u._value, _None)

    def test_unary_magic_methods(self):
        # test unary operations
        a = UInt(8)
        a2 = a + 4
        if abs(a) != a:
            self.fail("abs({}) != {}".format(abs(a).value,a.value))

    def test_int_output_distributions(self):
        uint_bitnum = 16
        num_values = 8092
        num_bins = 64
        output_height = 16
        output_height_maxstrlen = len(f"{output_height}")
        with Config(INTEGER_STRICTNESS=-1.):
            uint = UInt(uint_bitnum)
            values = [uint.new_value() for i in range(num_values)]
            hist, bin_edges = numpy.histogram(values, bins=num_bins)
            scaled_hist = [int(hist_value) for hist_value in output_height*hist/max(hist)]
            out = "\n"
            for height in range(output_height, 0, -1):
                out += f"{{:0{output_height_maxstrlen}d}} |".format(height)
                for column_num in range(len(scaled_hist)):
                    if scaled_hist[column_num] == height:
                        out += "_"
                    else:
                        out += " "
                out += "\n"
            out += f"{'0'*output_height_maxstrlen} |" + "_"*len(scaled_hist) + "\n"
            out += f"{' '*output_height_maxstrlen} 0" + " "*(len(scaled_hist)-1) + f"2**{uint_bitnum}" + "\n"
            print(out)

    def test_binary_magic_methods(self):
        # test binary operations with non-DataClass second operand
        a = UInt(8,59,59)
        if a+1 != 60:
            self.fail("{} != 60".format((a+1).value))

        if 1+a != 60:
            self.fail("{} != 60".format((1+a).value))

        # test binary operations with DataClass type second operand
        a = UInt(8,5,5)
        b = UInt(8,6,6)
        c = a+b

        if c != 11:
            self.fail("{} != {}".format(c,11))

    def test_bounds(self):
        minval = 255
        maxval = 0
        for i in range(1000):
            newval = UInt(8).value
            if minval > newval:
                minval = newval
            if maxval < newval:
                maxval = newval
        self.assertGreaterEqual(minval,0)
        self.assertLessEqual(maxval,255)

    def test_deepcopy(self):
        for i in range(20):
            a = UInt(8)
            b = a.deepcopy()
            if a != b:
                break
        else:
            self.fail("deepcopy()'d LazyClass instances don't have unique values")

    def test_signed_integers(self):
        for i in range(100):
            a = SInt(8)
            if a<-128 or a>127:
                self.fail("{} is an invalid value for an 8-bit signed integer".format(a.value))

    # def test_lazy_conditionals(self):
    #     for i in range(20):
    #         a = UInt(8)
    #         b = If(a>128,String("greater"),String("less than"))
    #         if a.value > 128:
    #             self.assertEqual(b.value,b"greater")
    #         else:
    #             self.assertEqual(b.value,b"less than")

    def test_typecast_fuzzing(self):
        class My_Bytes(Bytes):
            def typecast_to_super(self):
                pass
        with Config(BYTES_STRICTNESS=-1.):
            self.assertNotEqual(My_Bytes(b'abcdefgh').value, b'abcdefgh')

    # not comprehensive, just spot check some DataClasses' .match methods for sanity
    def test_match_basic(self):
        dc = UInt(8, 0xff)
        do = Data()
        do.add(b"\xff")
        match = dc.match(do)
        self.assertIsNotNone(match)
        self.assertIsNotNone(match.matched_dataobj)
        self.assertEqual(match.matched_dataobj.tobytes(),b"\xff")

        dc = UInt(8, 0x80, 0xff)
        do1 = Data()
        do1.add(b"\xb0")
        do2 = Data()
        do2.add(b"\x40")
        match1 = dc.match(do1)
        match2 = dc.match(do2)
        self.assertIsNotNone(match1)
        self.assertIsNotNone(match2)
        self.assertIsNotNone(match1.matched_dataobj)
        self.assertIsNone(match2.matched_dataobj)

        dc = UInt(5, 0b10101)
        do = Data()
        do.add("1010101010")
        match = dc.match(do)
        self.assertIsNotNone(match)
        self.assertIsNotNone(match.matched_dataobj)
        self.assertEqual(match.matched_dataobj.to01(),"10101")

        from random import randint
        dc = UInt(8)
        do = Data()
        do.add(bytes([randint(0,0xff)]))
        match = dc.match(do)
        self.assertIsNotNone(match)
        self.assertEqual(match.matched_dataobj.tobytes(),do.tobytes())

        dc = Bytes(b"\x01\x02\x03\x04")
        do = Data()
        do.add(b"\x01\x02\x03\x04\x05")
        match = dc.match(do)
        self.assertIsNotNone(match)
        self.assertEqual(match.matched_dataobj.tobytes(),b"\x01\x02\x03\x04")

        dc = RandomBytes(8)
        do = Data()
        do.add(b"abcdABCDeE")
        match = dc.match(do)
        self.assertIsNotNone(match)
        self.assertEqual(match.matched_dataobj.tobytes(),b"abcdABCD")

    # # Check that a DataClasses with indeterminate lengths or values match successfully
    # def test_match_indeterminate(self):
    #     dc = RandomBytes(STAR)
    #     do = Data()
    #     do.add(b"Here is an ASCII string.\x00")
    #     match = dc.match(do)
    #     self.assertIsNotNone(match)
    #     self.assertIsNotNone(match.matched_dataobj)
    #     self.assertEqual(match.matched_dataobj.tobytes(),b"\xff")
    #
    #     # UInt(8,1,0xff)*STAR

    def test_baseclass(self):
        #@BaseClass
        class D1(DataClass, baseclass=True):
            def new_value(self):
                return "D1"
        class D1_1(D1):
            def new_value(self):
                return "D1_1"
        #@BaseClass
        class D1_2(D1, baseclass=True):
            def new_value(self):
                return "D1_2"
        class D1_2_1(D1_2):
            def new_value(self):
                return "D1_2_1"
        class D1_2_2(D1_2):
            def new_value(self):
                return "D1_2_2"
        #@BaseClass
        class D2(DataClass, baseclass=True):
            def new_value(self):
                return "D2"

        self.assertTrue(isinstance(D1_1(),D1))
        self.assertTrue(isinstance(D1_2_1(),D1_2))
        self.assertTrue(isinstance(D1_2_1(),D1))

        self.assertTrue(D1_1().baseclass() is D1,str(D1_1().baseclass()))
        self.assertTrue(D1_2_1().baseclass() is D1_2,str(D1_2_1().baseclass()))

        try:
            print((D1()+D2()).baseclass())
            self.fail()
        except DataClassMixingError:
            pass
        except:
            raise

        self.assertTrue((D1_2_1()+D1_2_2()).baseclass() is D1_2)

    # todo: make a test for parameter inheritance