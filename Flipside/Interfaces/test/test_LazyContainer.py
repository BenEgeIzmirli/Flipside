from unittest import TestCase
from Flipside.Interfaces.LazyContainer import *
import Flipside.util.Exceptions as Exceptions
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import _None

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

    def test_datatype_evaluation(self):
        class DynamicallyTyped(LazyContainer):
            v = Parameter()
            def new_value(self):
                return str(self.v)

        fw = DynamicallyTyped(5)

        def get_datatype(obj):
            return obj.datatype
        self.assertRaises(Exceptions.LazyContainer.UnresolvedDatatypeException, get_datatype, fw)

        self.assertEqual(fw.value,"5")
        self.assertEqual(fw.datatype,str)


        class DynamicallyTyped(LazyContainer):
            proxytype_attrname = "v"
            v = Parameter()
            def new_value(self):
                return self.v

        class StaticallyTyped(StaticallyTypedLazyContainer):
            datatype = int
            v = Parameter(typing=int)
            def new_value(self):
                return self.v + 1

        dt = DynamicallyTyped(StaticallyTyped(5))
        self.assertEqual(dt.datatype,int)
        self.assertEqual(dt.value.value,6)

    def test_acyclicity(self):
        class DynamicallyTyped(LazyContainer):
            v = Parameter()
            def new_value(self):
                return self.v+1

        obj1 = DynamicallyTyped(3)
        obj2 = DynamicallyTyped(obj1)
        def create_cyclical_dependency():
            obj1.v = obj2
        self.assertRaises(Exceptions.Interfaces.DependencyManagement.CyclicalDependencyException,
                          create_cyclical_dependency)

    def test_nested_lazycontainers(self):
        class FakeInt(LazyContainer):
            i = Parameter(typing=int)
            def new_value(self):
                return self.i

        i1 = FakeInt(5)
        i2 = FakeInt(i1)
        self.assertEqual(i2.value.value,5)

        i = FakeInt(FakeInt(5))
        self.assertEqual(i.value.value,5)



















