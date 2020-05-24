from unittest import TestCase
from Flipside.trash.DataClass import *
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import _None
from Flipside.util.Data import *


class TestDataClass(TestCase):
    def test_basic(self):
        class int_dc(DataClass):
            datatype = int

            i = Parameter(typing=[int])

            def new_value(self):
                return (self.i+5)%10

        for do_dereferencing in [True, False]:
            DataClass.__do_dereferencing__ = do_dereferencing

            dc = int_dc(5)
            self.assertEqual(dc._value,_None)
            self.assertEqual(dc.value,0)
            self.assertEqual(dc._value,0)

    def test_nested_dataclasses(self):
        class int_dc(DataClass):
            datatype = int

            i = Parameter(typing=[int])

            def new_value(self):
                return (self.i+5)%10

            def match_consume(self,dataobj):
                if len(dataobj) < 8:
                    return None
                return 8

            def match_validate(self,dataobj):
                j = dataobj.to_int()
                if j == (self.i+5)%10:
                    return j
                return None

        for do_dereferencing in [True, False]:
            DataClass.__do_dereferencing__ = do_dereferencing

            dc = int_dc(int_dc(5)) # int_modulo_dc(5).value evaluates to 0, so i=0 effectively
            d = Data()
            d.add(1,8)
            self.assertEqual(dc.match_consume(d),8)
            self.assertEqual(dc.match_validate(d),None)
            self.assertIsInstance(dc._i,int_dc)
            d = Data()
            d.add(5,8)
            self.assertEqual(dc.match_consume(d),8)
            self.assertEqual(dc.match_validate(d),5)

    def test_parsing_mode(self):
        class int_dc(DataClass):
            datatype = int

            i = Parameter(typing=[int])

            def new_value(self):
                return (self.i+5)%10

        for do_dereferencing in [True, False]:
            DataClass.__do_dereferencing__ = do_dereferencing

            dc = int_dc(5)
            dc.parse_mode = True

            def get_value():
                return dc.value
            self.assertRaises(NonGenerationModeUninitializedValueException,get_value)

            dc.parse_mode = False
            self.assertEqual(dc.value,0)

    def test_nested_dataclasses_in_parsing_mode(self):
        class int_dc(DataClass):
            datatype = int

            i = Parameter(typing=[int])

            def new_value(self):
                return (self.i+5)%10

        for do_dereferencing in [True,False]:
            DataClass.__do_dereferencing__ = do_dereferencing

            dc = int_dc(int_dc(5))
            dc.parse_mode = True

            def get_value():
                return dc.value
            self.assertRaises(NonGenerationModeUninitializedValueException,get_value)

            dc.parse_mode = False
            if dc.value != 5:
                self.fail()



















