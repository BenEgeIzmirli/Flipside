from unittest import TestCase
from Flipside.util.Types import *
from Flipside.Interfaces.TransparentWrapper import *
import Flipside.util.Exceptions as Exceptions
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import _None

class TestTransparentWrapper(TestCase):
    def test_basic(self):
        class FakeInt(TransparentWrapper):
            i = Parameter(typing=int)
            def new_value(self):
                return self.i + 1

        i = FakeInt(5)
        op = i+7

        self.assertEqual(op._value,_None)
        self.assertEqual(op.target._value,_None)
        self.assertIsInstance(op.target,FakeInt)

        if op.target != 6:
            self.fail()

        self.assertTrue(op == 13)

    def test_iops(self):
        class FakeInt(TransparentWrapper):
            i = Parameter(typing=int)
            def new_value(self):
                return self.i + 1

        i = FakeInt(5)
        i += 1

        self.assertTrue(i == 7)

    def test_datatype_evaluation(self):
        class DynamicallyTyped(TransparentWrapper):
            v = Parameter()
            def new_value(self):
                return self.v

        class StaticallyTypedToInt(StaticallyTypedTransparentWrapper):
            datatype = int
            v = Parameter()
            def new_value(self):
                return self.v

        class FakeWrapper(TransparentWrapper):
            proxytype_attrname = "v"
            v = Parameter(typing=[get_global_type("TransparentWrapper")])
            def new_value(self):
                return self.v.value

        fw = FakeWrapper(DynamicallyTyped(5))
        def get_datatype(obj):
            return obj.datatype
        # This should raise an UnresolvedDatatypeException exception because FakeWrapper is a dynamically typed LazyContainer,
        # so it has an undefined datatype until its proxytype_attrname is resolved.
        self.assertRaises(Exceptions.Interfaces.LazyContainer.UnresolvedDatatypeException, get_datatype, fw)
        fw.value # this will resolve fw's proxytype_attrname, namely fw.v
        self.assertEqual(fw.datatype, int)
        self.assertIsInstance(fw._v,DynamicallyTyped)

        class StaticallyTypedToStr(StaticallyTypedTransparentWrapper):
            datatype = str
            v = Parameter()
            def new_value(self):
                return self.v

        class FakeWrapper(TransparentWrapper):
            proxytype_attrname = "v"
            v = Parameter(typing=int)
            def new_value(self):
                return self.v.value

        # Attempting to instantiate FakeWrapper with StaticallyTypedToStr("blah") should raise a TypingConflictException
        # because FakeWrapper.v requires an input of datatype int.
        self.assertRaises(
            Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure.TypingConflictException,
            FakeWrapper,StaticallyTypedToStr("blah")
        )
        fw = FakeWrapper(StaticallyTypedToInt(5))
        self.assertEqual(fw.datatype,int)
        self.assertIsInstance(fw.v,StaticallyTypedToInt)
        self.assertEqual(fw.value,5)

    def test_nesting(self):
        class StaticallyTypedToInt(StaticallyTypedTransparentWrapper):
            verbosity = 3
            datatype = int
            v = Parameter(typing=int)
            def new_value(self):
                return self.v

        class IntPlusOne(StaticallyTypedToInt):
            def new_value(self):
                return self.v + 1

        i1 = StaticallyTypedToInt(5)
        i2 = IntPlusOne(i1)

        self.assertEqual(i1._value, _None)
        self.assertEqual(i2._value, _None)
        self.assertEqual(i2._v, i1)

        self.assertEqual(i2, 6)

    def test_acyclicity(self):
        class StaticallyTypedToInt(StaticallyTypedTransparentWrapper):
            datatype = int
            v = Parameter(typing=int)

            def new_value(self):
                return self.v

        obj1 = StaticallyTypedToInt(3)
        obj2 = StaticallyTypedToInt(obj1)

        def create_cyclical_dependency():
            obj1.v = obj2

        self.assertRaises(
            Exceptions.Interfaces.DependencyManagement.CyclicalDependencyException,
            create_cyclical_dependency
        )



















