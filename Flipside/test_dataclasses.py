from unittest import TestCase
from Flipside.DataClasses import *

class TestDataClasses(TestCase):
    def test_laziness(self):
        u = UInt(8)
        self.assertIsNone(u._value)
        val = u.value
        self.assertIsNotNone(u._value)

    def test_magic_method_passthrough(self):
        # test unary operations
        a = UInt(8)
        #self.assertEqual(a,abs(a))

        # test binary operations with non-DataClass second operand
        a = UInt(8,5,5)
        if a+1 != 6:
            self.fail("{} != 6".format((a+1).value))

        if 1+a != 6:
            self.fail()

        # test binary operations with DataClass type second operand
        a = UInt(8,5,5)
        b = UInt(8,6,6)
        c = a+b

        if c != 11:
            self.fail("{} != {}".format(a+b,11))

        # DataClass objects don't work this way any more.
        # self.assertIsNone(a._value)
        # self.assertIsNone(b._value)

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