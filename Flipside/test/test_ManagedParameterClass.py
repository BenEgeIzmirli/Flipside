from unittest import TestCase
from Flipside.ManagedParameterClass import *
from Flipside.Exceptions import *

class TestManagedParameterClass(TestCase):
    def test_basic(self):
        class mpc(ManagedParameterClass):
            a = Parameter()
            b = InstanceVariable()
            c = ConfigParameter(7)
            def __mpc_init__(self):
                self.b = 5
        m = mpc(3)
        self.assertEqual(m.a,3)
        self.assertEqual(m.b,5)
        self.assertEqual(m.c,7)

    def test_subclassing(self):
        class mpc(ManagedParameterClass):
            a = Parameter()
            b = InstanceVariable()
            c = ConfigParameter(7)
            def __mpc_init__(self):
                self.b = 5

        class mpc2(mpc):
            pass
        m = mpc2(3)
        self.assertEqual(m.a,3)
        self.assertEqual(m.b,5)
        self.assertEqual(m.c,7)

        class mpc2(mpc):
            a = InstanceVariable()
        m = mpc2()
        def get_a(obj):
            return obj.a
        self.assertRaises(InstanceVariableExceptions.UnassignedValueException,get_a,m)
        self.assertEqual(m.b,5)
        self.assertEqual(m.c,7)

        class mpc2(mpc):
            a = 3
        m = mpc2()
        self.assertEqual(m.a,3)
        self.assertEqual(m.b,5)
        self.assertEqual(m.c,7)

    def test_typing_and_validation_callbacks(self):
        class mpc(ManagedParameterClass):
            a = Parameter(typing=int,validation_callback=lambda i:i==3)
            b = InstanceVariable(typing=int,validation_callback=lambda i:i==5)
            def __mpc_init__(self):
                self.b = 5

        m = mpc(3)
        self.assertEqual(m.a,3)
        self.assertEqual(m.b,5)
        def break_validation_callback(obj):
            obj.b = 6
        def break_typing(obj):
            obj.b = "asdf"
        self.assertRaises(InstanceVariableExceptions.ValidationFailure,break_validation_callback,m)
        self.assertRaises(InstanceVariableExceptions.ValidationFailure.TypingConflict,break_typing,m)

    def test_property_callbacks_inherit_false(self):
        class everything_stored_stringified(ManagedParameterClass):
            @MPC_SetterCallback
            def store_stringified(self, attrname, tentative_value):
                return repr(tentative_value)

        class everything_returned_stringified(ManagedParameterClass):
            @MPC_GetterCallback
            def return_stringified(self, attrname, tentative_value):
                return repr(tentative_value)

        class mpc(everything_stored_stringified):
            a = Parameter()
        class mpc2(mpc,inherit_callbacks=False):
            b = Parameter()
        m = mpc(3)
        self.assertEqual(m.a,"3")
        self.assertEqual(m._a,"3")
        m = mpc2(3,5)
        self.assertEqual(m.a,"3")
        self.assertEqual(m._a,"3")
        self.assertEqual(m.b,5)
        self.assertEqual(m._b,5)

        class mpc(everything_returned_stringified):
            a = Parameter()
        class mpc2(mpc,inherit_callbacks=False):
            b = Parameter()
        m = mpc(3)
        self.assertEqual(m.a,"3")
        self.assertEqual(m._a,3)
        m = mpc2(3,5)
        self.assertEqual(m.a,"3")
        self.assertEqual(m._a,3)
        self.assertEqual(m.b,5)
        self.assertEqual(m._b,5)

    def test_property_callbacks_chaining(self):
        class increment_value_by_1_when_setting(ManagedParameterClass):
            @MPC_SetterCallback
            def increment_value_by_1(self,attrname,tentative_value):
                return tentative_value+1
        class increment_value_by_2_when_setting(ManagedParameterClass):
            @MPC_SetterCallback
            def increment_value_by_2(self,attrname,tentative_value):
                return tentative_value+2
        class increment_value_by_3_when_getting(ManagedParameterClass):
            @MPC_GetterCallback
            def increment_value_by_3(self,attrname,tentative_value):
                return tentative_value+3

        class mpc(increment_value_by_1_when_setting):
            a = Parameter()
        class mpc2(mpc,increment_value_by_2_when_setting):
            b = Parameter()
        class mpc3(mpc2,increment_value_by_3_when_getting):
            c = Parameter()

        m = mpc3(1,2,3)
        # the a parameter should only be subject to the increment_value_by_1_when_setting callback
        self.assertEqual(m.a,2)
        self.assertEqual(m._a,2)
        # the b parameter should be subject to both of the increment_value_by_[1,2]_when_setting callbacks
        self.assertEqual(m.b,5)
        self.assertEqual(m._b,5)
        # the c parameter should be subject to all three callbacks
        self.assertEqual(m.c,9)
        self.assertEqual(m._c,6)

    def test_multiple_inheritance(self):
        class Interface1(ManagedParameterClass):
            a = Parameter(typing=int)
        class Interface2(ManagedParameterClass):
            b = Parameter(typing=int)
        class Implementer(Interface1,Interface2):
            def func(self):
                return self.a * self.b
        self.assertEqual(Implementer(3,5).func(),15)

    def test_adapters(self):
        class mpc1(ManagedParameterClass):
            a = Parameter()
        class mpc2(ManagedParameterClass):
            b = Parameter()
            @MPC_Adapter("mpc1")
            def mpc1_adapter(self):
                return mpc1(self.b)

        self.assertEqual(mpc2(5).cast_to("mpc1").a,5)

        def raise_exception():
            return mpc2(5).cast_to("asdf")
        self.assertRaises(ManagedParameterClassExceptions.MissingAdapterException,raise_exception)

        class mpc3(ManagedParameterClass):
            c = Parameter()
        class mpc4(mpc2,inherit_adapters=True):
            d = Parameter()
            @MPC_Adapter("mpc3")
            def mpc3_adapter(self):
                return mpc3(self.d)

        self.assertEqual(mpc4(5,7).cast_to("mpc1").a,5)
        self.assertEqual(mpc4(5,7).cast_to("mpc3").c,7)

    def test_immutability(self):
        class mpc1(ManagedParameterClass):
            a = Parameter(immutable=True)
        m = mpc1(3)
        def change_a():
            m.a = 5
        def del_a():
            del m.a
        self.assertRaises(ManagedParameterClassExceptions.ImmutableVariableModification,change_a)
        self.assertRaises(ManagedParameterClassExceptions.ImmutableVariableModification,del_a)

    def test_overridability(self):
        class mpc1(ManagedParameterClass):
            a = Parameter(static=True)
        def override_static():
            class mpc2(mpc1):
                a = InstanceVariable()
        self.assertRaises(ManagedParameterClassExceptions.StaticVariableOverride,override_static)

        # this should succeed without issue
        class mpc3(ManagedParameterClass):
            a = Parameter(static=False)
        class mpc4(mpc3):
            a = InstanceVariable()
        m = mpc4()











