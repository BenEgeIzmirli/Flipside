from unittest import TestCase
from Flipside.DataClasses import *
from Flipside.Data import Data

class TestDataClasses(TestCase):
    def test_laziness(self):
        u = UInt(8)
        self.assertIsNone(u._value)
        u.value
        self.assertIsNotNone(u._value)

    def test_unary_magic_methods(self):
        # test unary operations
        a = UInt(8)
        if abs(a) != a:
            self.fail("abs({}) != {}".format(abs(a).value,a.value))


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

        dc = RandomAscii(8)
        do = Data()
        do.add(b"abcdABCDeE")
        match = dc.match(do)
        self.assertIsNotNone(match)
        self.assertEqual(match.matched_dataobj.tobytes(),b"abcdABCD")

    # Check that a DataClasses with indeterminate lengths or values match successfully
    def test_match_indeterminate(self):
        dc = RandomAscii(STAR)
        do = Data()
        do.add(b"Here is an ASCII string.\x00")
        match = dc.match(do)
        self.assertIsNotNone(match)
        self.assertIsNotNone(match.matched_dataobj)
        self.assertEqual(match.matched_dataobj.tobytes(),b"\xff")

        # UInt(8,1,0xff)*STAR