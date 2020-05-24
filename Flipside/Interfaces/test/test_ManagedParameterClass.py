from unittest import TestCase
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
import Flipside.util.Exceptions as Exceptions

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
        self.assertRaises(
            Exceptions.ManagedParameterClass.InstanceVariable.UnassignedValueException,
            get_a,
            m)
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
        self.assertRaises(
            Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure,
            break_validation_callback,
            m)
        self.assertRaises(
            Exceptions.ManagedParameterClass.InstanceVariable.ValidationFailure.TypingConflictException,
            break_typing,
            m)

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

    def test_noninheriting_property_callbacks(self):
        class mpc(ManagedParameterClass):
            a = Parameter()
            @MPC_NonInheriting_SetterCallback
            def store_stringified(self, attrname, tentative_value):
                return repr(tentative_value)

        class mpc2(mpc):
            b = Parameter()

        m = mpc(3)
        self.assertEqual(m.a,"3")
        self.assertEqual(m._a,"3")
        m = mpc2(3,5)
        self.assertEqual(m.a,"3")
        self.assertEqual(m._a,"3")
        self.assertEqual(m.b,5)
        self.assertEqual(m._b,5)

        class mpc(ManagedParameterClass):
            a = Parameter()
            @MPC_NonInheriting_GetterCallback
            def return_stringified(self, attrname, tentative_value):
                return repr(tentative_value)

        class mpc2(mpc):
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

    def test_to_adapters(self):
        class mpc1(ManagedParameterClass):
            a = Parameter()
        class mpc2(ManagedParameterClass):
            b = Parameter()
            @MPC_AdapterTo(mpc1)
            def convert_to_mpc1(self):
                return mpc1(self.b)

        self.assertEqual(mpc2(5).cast_to(mpc1).a,5)
        class asdf:
            pass
        self.assertRaises(Exceptions.ManagedParameterClass.Adapters.MissingAdapterException, mpc2(5).cast_to, asdf)

        class mpc3(ManagedParameterClass):
            c = Parameter()
        class mpc4(mpc2,inherit_adapters=True):
            d = Parameter()
            @MPC_AdapterTo(mpc3)
            def convert_to_mpc3(self):
                return mpc3(self.d)
        class mpc5(mpc2,inherit_adapters=False):
            e = Parameter()
            @MPC_AdapterTo(mpc3)
            def convert_to_mpc3(self):
                return mpc3(self.e)

        self.assertEqual(mpc4(5,7).cast_to(mpc1).a,5)
        self.assertEqual(mpc4(5,7).cast_to(mpc3).c,7)

        self.assertEqual(mpc5(5,7).cast_to(mpc3).c,7)
        self.assertRaises(Exceptions.ManagedParameterClass.Adapters.MissingAdapterException, mpc5(5,7).cast_to, mpc1)

    def test_from_adapters(self):
        class mpc1(ManagedParameterClass):
            a = Parameter()
        class mpc2(ManagedParameterClass):
            b = Parameter()
            @MPC_AdapterFrom(mpc1)
            def convert_from_mpc1(mpc1_object):
                return mpc2(mpc1_object.a)

        m1 = mpc1(5)
        self.assertEqual(mpc2.cast_from(m1).b, 5)

        class mpc3(ManagedParameterClass):
            c = Parameter()
            @MPC_AdapterFrom(mpc1)
            def convert_from_mpc1(mpc1_object):
                return mpc2(mpc1_object.a)

        self.assertRaises(Exceptions.ManagedParameterClass.Adapters.InvalidAdapterReturnValueException,
                          mpc3.cast_from, m1)

    def test_mixed_adapters(self):
        class mpc1(ManagedParameterClass):
            a = Parameter()
        class mpc2(ManagedParameterClass):
            b = Parameter()
            @MPC_AdapterFrom("mpc1")
            def convert_from_mpc1(mpc1_object):
                return mpc2(mpc1_object.a)
        class mpc3(ManagedParameterClass):
            c = Parameter()
            @MPC_AdapterTo("mpc2")
            def convert_to_mpc2(self):
                return mpc2(self.c)




    def test_immutability(self):
        class mpc1(ManagedParameterClass):
            a = Parameter(immutable=True)
        m = mpc1(3)
        def change_a():
            m.a = 5
        def del_a():
            del m.a
        self.assertRaises(
            Exceptions.ManagedParameterClass.InstanceVariable.ImmutableVariableModificationException,
            change_a)
        self.assertRaises(
            Exceptions.ManagedParameterClass.InstanceVariable.ImmutableVariableModificationException,
            del_a)

    def test_overridability(self):
        class mpc1(ManagedParameterClass):
            a = Parameter(static=True)
        def override_static():
            class mpc2(mpc1):
                a = InstanceVariable()
        self.assertRaises(
            Exceptions.ManagedParameterClass.InstanceVariable.StaticVariableOverrideException,
            override_static)

        # this should succeed without issue
        class mpc3(ManagedParameterClass):
            a = Parameter(static=False)
        class mpc4(mpc3):
            a = InstanceVariable()
        m = mpc4()

    def test_cachedproperty(self):
        class mpc(ManagedParameterClass):
            s = InstanceVariable("",typing=str)

            def _a_getter(self):
                self.s += "_a_getter"
                return 5
            a = CachedProperty(getter=_a_getter)

            def _b_setter(self, newval):
                self.s += "_b_setter"
                return newval+1
            b = CachedProperty(setter=_b_setter)

            def _c_deller(self):
                self.s += "_c_deller"
            c = CachedProperty(deller=_c_deller)

        m = mpc()
        self.assertFalse(m.attribute_resolved("a"))
        self.assertEqual(m.a, 5)
        self.assertTrue(m.attribute_resolved("a"))

        m = mpc()
        self.assertFalse(m.attribute_resolved("b"))
        m.b = 5
        self.assertEqual(m.b, 6)
        self.assertTrue(m.attribute_resolved("b"))

        m = mpc()
        self.assertFalse(m.attribute_resolved("c"))
        m.c = 5
        self.assertTrue(m.attribute_resolved("c"))
        del m.c
        self.assertEqual(m.s, "_c_deller")

    def test_underscored_managed_attributes(self):
        class mpc(ManagedParameterClass):
            u0 = Parameter("",typing=str)
            _u1 = Parameter("",typing=str)
            __u2 = Parameter("",typing=str)
            ___u3 = Parameter("",typing=str)

        m = mpc("0","1","2","3")
        self.assertEqual(repr(m), "mpc(0, 1, 2, 3)")

        class mpc2(mpc):
            pass

        m2 = mpc2("0","1","2","3")
        self.assertEqual(repr(m2), "mpc2(0, 1, 2, 3)")
        self.assertEqual(m2.__u2, "2")

    def test_verbosity_inheritance(self):
        class mpc1(ManagedParameterClass):
            a = InstanceVariable(5, typing=int)
            def modify_stuff(self):
                self.a = 7
                del self.a
                self.a = 5

        class mpc2(mpc1):
            verbosity = 1

        class mpc3(mpc2):
            pass

        class mpc4(mpc2):
            verbosity = 0

        class mpc5(mpc1):
            verbosity = 9999

        class mpc6(mpc2):
            verbosity = -1

        m1 = mpc1()
        m1.modify_stuff()
        m2 = mpc2()
        m2.modify_stuff()
        m3 = mpc3()
        m3.modify_stuff()
        m4 = mpc4()
        m4.modify_stuff()
        m5 = mpc5()
        m5.modify_stuff()
        m6 = mpc6()
        m6.modify_stuff()












