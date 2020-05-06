from unittest import TestCase
from Flipside.ExceptionTree import ExceptionDomainMisuseException,ExcTree,AbstractException
from Flipside.Exceptions import *

class TestExceptionTree(TestCase):

    def test_basic(self):
        class Exc1(ExcTree):
            class Exc2(ExcTree):
                pass
        self.assertIsInstance(Exc1.Exc2(), Exc1)
        self.assertIsInstance(Exc1(),Exc1)
        self.assertNotIsInstance(Exc1(), Exc1.Exc2)

        self.assertTrue(issubclass(Exc1.Exc2, Exc1))
        self.assertTrue(issubclass(Exc1,Exc1))
        self.assertFalse(issubclass(Exc1, Exc1.Exc2))

        def raiser():
            raise Exc1.Exc2()
        self.assertRaises(Exc1,raiser)
        self.assertRaises(Exc1.Exc2,raiser)

    def test_exception_domains(self):
        @AbstractException
        class Exc1(ExcTree):
            class Exc2(ExcTree):
                pass

        self.assertRaises(ExceptionDomainMisuseException, Exc1, "error string")

        def raiser():
            raise InstanceVariableExceptions.UnassignedValue("ASDF")
        self.assertRaises(FlipsideExceptions,raiser)
        self.assertRaises(FlipsideExceptions.ManagedParameterClassExceptions,raiser)
        self.assertRaises(FlipsideExceptions.ManagedParameterClassExceptions.InstanceVariableExceptions,raiser)
        self.assertRaises(FlipsideExceptions.ManagedParameterClassExceptions.InstanceVariableExceptions.UnassignedValue,raiser)


    def test_pretty_printing(self):
        class Exc1(ExcTree):
            class Exc2(ExcTree):
                class Exc3(ExcTree):
                    pass

        excstr = str(Exc1.Exc2.Exc3(
            "Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the "+
            "industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type and "+
            "scrambled it to make a type specimen book. It has survived not only five centuries, but also the leap "+
            "into electronic typesetting, remaining essentially unchanged. It was popularised in the 1960s with the "+
            "release of Letraset sheets containing Lorem Ipsum passages, and more recently with desktop publishing "+
            "software like Aldus PageMaker including versions of Lorem Ipsum."))
        print(excstr)
        self.assertEqual(bytes(excstr,'ascii'),b"\n\n=================\n| Exc1.Exc2.Exc3:\n|   Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been\n|   the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley\n|   of type and scrambled it to make a type specimen book. It has survived not only five centuries,\n|   but also the leap into electronic typesetting, remaining essentially unchanged. It was\n|   popularised in the 1960s with the release of Letraset sheets containing Lorem Ipsum passages,\n|   and more recently with desktop publishing software like Aldus PageMaker including versions of\n|   Lorem Ipsum.")