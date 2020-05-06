from unittest import TestCase
from Flipside.Types import *
from Flipside.LazyContainer import *
from Flipside.Exceptions import *
from Flipside.ManagedParameterClass import *
from Flipside.ManagedParameterClass import _None

class TestLazyContainer(TestCase):
    def test_basic(self):
        class FakeInt(LazyContainer):
            i = Parameter(typing=int)
            def new_value(self):
                return self.i
        i = FakeInt(5)
        self.assertEqual(i._value,_None)
        self.assertEqual(i.value,5)
        self.assertEqual(i._value,5)

        op = i+7
        self.assertEqual(op._value,_None)
        self.assertEqual(op.target._value,5)
        self.assertEqual(op.value,12)

    def test_datatype_evaluation(self):
        class DynamicallyTyped(LazyContainer):
            v = Parameter()
            def new_value(self):
                return self.v

        class StaticallyTypedToInt(StaticallyTypedLazyContainer):
            datatype = int
            v = Parameter()
            def new_value(self):
                return self.v

        class FakeWrapper(ProxyTypedLazyContainer):
            proxytype_attrname = "v"
            v = Parameter(typing=[get_global_type("LazyContainer")])
            def new_value(self):
                return self.v.value

        fw = FakeWrapper(DynamicallyTyped(5))
        def get_datatype(obj):
            return obj.datatype
        self.assertRaises(LazyContainerExceptions.UnresolvedDatatype,get_datatype,fw)

        fw = FakeWrapper(StaticallyTypedToInt(5))
        self.assertEqual(fw.datatype,int)

        class StaticallyTypedToStr(StaticallyTypedLazyContainer):
            datatype = str
            v = Parameter()
            def new_value(self):
                return self.v

        class FakeWrapper(ProxyTypedLazyContainer):
            proxytype_attrname = "v"
            v = Parameter(typing=[int])
            def new_value(self):
                return self.v.value

        self.assertRaises(
            InstanceVariableExceptions.ValidationFailure.TypingConflict,
            FakeWrapper,StaticallyTypedToStr("blah")
        )
        fw = FakeWrapper(StaticallyTypedToInt(5))
        self.assertIsInstance(fw.v,StaticallyTypedToInt)
        self.assertEqual(fw.datatype,int)
        self.assertEqual(fw.value,5)



















