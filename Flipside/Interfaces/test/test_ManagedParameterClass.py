from unittest import TestCase
# import cProfile
# import pstats
import cProfile, pstats
import time
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *
import Flipside.util.Exceptions as Exceptions

class TestManagedParameterClass(TestCase):

    # def setUp(self):
    #     self.pr = cProfile.Profile()
    #     print("\n<<<---")
    #     self.pr.enable()
    #
    # def tearDown(self):
    #     p = pstats.Stats(self.pr)
    #     p.strip_dirs()
    #     p.sort_stats('cumulative')
    #     p.print_stats("ManagedParameterClass.py:")
    #     print("\n--->>>")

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

    def test_mandatoryinheritance_property_callbacks(self):
        class mpc(ManagedParameterClass):
            a = Parameter()
            @MPC_MandatoryInheritance_SetterCallback
            def store_stringified(self, attrname, tentative_value):
                return repr(tentative_value)

        class mpc2(mpc, inherit_callbacks=False):
            b = Parameter()

        m = mpc(3)
        self.assertEqual(m.a,"3")
        self.assertEqual(m._a,"3")
        m = mpc2(3,5)
        self.assertEqual(m.a,"3")
        self.assertEqual(m._a,"3")
        self.assertEqual(m.b,"5")
        self.assertEqual(m._b,"5")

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

    # # This is removed functionality for optimization purposes. To re-enable this functionality, the "del" statement
    # # right below the _ManagedParameterClass class definition should be removed - that statement removes the custom
    # # __getattribute__ definition that neuters Python's normal private variable functionality.
    # def test_underscored_managed_attributes(self):
    #     class mpc(ManagedParameterClass):
    #         u0 = Parameter("",typing=str)
    #         _u1 = Parameter("",typing=str)
    #         __u2 = Parameter("",typing=str)
    #         ___u3 = Parameter("",typing=str)
    #
    #     m = mpc("0","1","2","3")
    #     self.assertEqual(repr(m), "mpc(0, 1, 2, 3)")
    #
    #     class mpc2(mpc):
    #         pass
    #
    #     m2 = mpc2("0","1","2","3")
    #     self.assertEqual(repr(m2), "mpc2(0, 1, 2, 3)")
    #     self.assertEqual(m2.__u2, "2")

    # def test_mpc_chainmap(self):
    #     class mpc1(ManagedParameterClass):
    #         a = InstanceVariable(5, typing=int)
    #         def modify_stuff(self):
    #             self.a = 7
    #             del self.a
    #             self.a = 5
    #
    #     class mpc2(mpc1):
    #         verbosity = 1
    #
    #     class mpc3(mpc2):
    #         pass
    #
    #     m = mpc3()
    #     for d in m.__mpc_chainmap__.maps:
    #         print("NEW MAP")
    #         print("---------------------")
    #         for k,v in d.items():
    #             print(k,":",v)
    #         print()

    def test_verbosity_inheritance(self):

        print("TESTING VERBOSITY INHERITANCE")
        print("-----------------------------")

        print()
        print("This should print nothing:")
        print("--------------------------")
        class mpc1(ManagedParameterClass):
            a = InstanceVariable(5, typing=int)
            def modify_stuff(self):
                self.a = 7
                del self.a
                self.a = 5
        m1 = mpc1()
        m1.modify_stuff()

        print()
        print("This should print stuff for mpc2 only:")
        print("--------------------------------------")
        class mpc2(mpc1):
            verbosity = 1
        m2 = mpc2()
        m2.modify_stuff()

        print()
        print("This should print stuff for mpc3 only:")
        print("--------------------------------------")
        class mpc3(mpc2):
            pass
        m3 = mpc3()
        m3.modify_stuff()

        print()
        print("This should print stuff for mpc5 only:")
        print("--------------------------------------")
        class mpc5(mpc2):
            synchronize_child_verbosities = False
            b = InstanceVariable(typing=mpc1)
            def test_synchronization(self):
                return self.b.a
        m5 = mpc5()
        m5.b = mpc1()
        m5.test_synchronization()

        print()
        print("This should print nothing:")
        print("--------------------------")
        class mpc5(mpc2):
            verbosity = 0
        m5 = mpc5()
        m5.modify_stuff()

        print()
        print("This should print stuff for mpc6 only:")
        print("--------------------------------------")
        class mpc6(mpc1):
            verbosity = 9999
        m6 = mpc6()
        m6.modify_stuff()

        print()
        print("This should print nothing:")
        print("--------------------------------------")
        class mpc7(mpc2):
            verbosity = -1
        m7 = mpc7()
        m7.modify_stuff()

    # def test_list_and_dict_instancevariables(self):
    #     class MPC(ManagedParameterClass):
    #         lstparam = ListParameter(typing=int)
    #         dctparam = DictParameter(typing=[(str,int)])
    #         lstiv = ListInstanceVariable(typing=int)
    #         dctiv = DictInstanceVariable(typing=[(str,int)])
    #         def summer2020(self):
    #             return sum(self.lstparam) + sum(self.dctparam.values()) + sum(self.lstiv) + sum(self.dctiv.values())
    #
    #     m = MPC([1,2,3], {"a":4})
    #
    #     # todo: check m.varspec["lstiv"] data type is a structure of TypingAssertion objects, same for dctiv
    #
    #     m.lstiv = [5,6]
    #     m.dctiv = {"b":7}
    #     self.assertIsInstance(m._lstiv, MPCList)
    #     self.assertIsInstance(m._dctiv, MPCDict)

    def test_overhead(self):
        class MPC1(ManagedParameterClass):
            a = InstanceVariable(5)
        class MPC2(MPC1):
            b = InstanceVariable(typing=int)
            @MPC_GetterCallback
            def increment_all_int_values_by_one_on_get(self, attrname, tentative_value):
                if isinstance(tentative_value, int):
                    return tentative_value + 1
                return tentative_value
        class MPC3(MPC2):
            c = InstanceVariable(typing=str, validation_callback=lambda s: "e" in s)
            @MPC_SetterCallback
            def add_marker_to_all_str_values_on_set(self, attrname, tentative_value):
                if isinstance(tentative_value, str):
                    return tentative_value + " marker"
                return tentative_value

        class Basic:
            def __init__(self):
                self.a = 3

        start = time.time()
        for i in range(100000):
            b = Basic()
        reference_construction_time = time.time()-start
        #print(f"reference construction time: {reference_construction_time}")

        start = time.time()
        pr = cProfile.Profile()
        pr.enable()
        for i in range(100000):
            m = MPC3()
        pr.disable()
        ps = pstats.Stats(pr)
        ps.strip_dirs()
        ps.sort_stats("cumtime")
        #ps.print_stats()
        construction_time = time.time()-start
        #print(f"construction time: {construction_time}")

        print(f"### INITIALIZATION PERFORMANCE RATIO: {construction_time/reference_construction_time}")

        b = Basic()
        m = MPC3()

        start = time.time()
        for i in range(100000):
            v = b.a
        reference_variable_access_time = time.time()-start
        #print(f"reference variable access time: {reference_variable_access_time}")

        start = time.time()
        for i in range(100000):
            v = m.a
        variable_access_time = time.time()-start
        #print(f"reference variable access time: {variable_access_time}")

        print(f"### VARIABLE ACCESS PERFORMANCE RATIO: {variable_access_time/reference_variable_access_time}")

        # todo: add checks for performance of accessing typed variables








