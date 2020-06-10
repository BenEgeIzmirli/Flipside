from unittest import TestCase
from Flipside.Node import *
from Flipside.util.Data import Data
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import _None
from Flipside.util.Traversable import *
from Flipside.test._fake_dataclasses import *


class TestNode(TestCase):

    class Basic_NodeContainer:
        def __init__(self):
            self.trav = Traversable()

            self.trav["a"] = Node(self.trav["a"])
            # self.trav["a"] refers to the Node object, .data refers to the .data attribute of the Traversable object,
            # .data.data refers to the .data attribute of the Node object contained by the Traversable object.
            self.trav["a"].data.data = int_stlc(8,5,255)

            self.trav["b"] = Node(self.trav["b"])
            # self.trav["b"] refers to the Node object, .data refers to the .data attribute of the Traversable object,
            # .data.data refers to the .data attribute of the Node object contained by the Traversable object.
            self.trav["b"].data.data = variable_bitnum_int_modulo_stlc(8,8)

            self.trav["c"] = NodeWrapper(self.trav["b"])
            # # self.trav["b"] refers to the Node object, .data refers to the .data attribute of the Traversable object,
            # # .data.data refers to the .data attribute of the Node object contained by the Traversable object.
            # # self.trav["b"].data refers to the variable_bitnum_int_modulo_stlc object contained in the "b" node of
            # # the Traversable object.
            # self.trav["c"].data.data = self.trav["b"].data


    def test_basic(self):
        nc = TestNode.Basic_NodeContainer()
        a_value = nc.trav["a"].data.value
        self.assertGreaterEqual(a_value, 5)
        self.assertLessEqual(a_value, 255)
        self.assertEqual(nc.trav["b"].data.value, 3)

    def test_basic_expiry(self):
        nc = TestNode.Basic_NodeContainer()
        nc.trav["b"].data.expire(nc.trav["a"].data)
        self.assertEqual(nc.trav["b"].data._value,_None)
        b_value = nc.trav["b"].data.value
        self.assertGreaterEqual(b_value, 5)
        self.assertLessEqual(b_value, 255)

    def test_basic_give_dataobj(self):
        nc = TestNode.Basic_NodeContainer()
        d = nc.trav["b"].data.give_dataobj()
        self.assertEqual(d, Data("00000011"))

    def test_basic_value_tree(self):
        nc = TestNode.Basic_NodeContainer()
        vt = nc.trav["b"].data.value_tree()
        self.assertEqual(vt["b"].data.value, 3)

    def test_basic_removal(self):
        nc = TestNode.Basic_NodeContainer()
        nc.trav["b"].data.remove()
        self.assertEqual(nc.trav["b"].data, None)

    def test_nodewrapper(self):
        nc = TestNode.Basic_NodeContainer()
        nw = nc.trav["c"].data
        nw_plus_3 = nw + 3

        self.assertEqual(_None, nw._value)
        self.assertEqual(_None, nw._data)

        self.assertEqual(_None, nw_plus_3._value)

        self.assertEqual(3, nw)

        self.assertEqual(6, nw_plus_3)

    def test_repr(self):
        nc = TestNode.Basic_NodeContainer()
        self.assertEqual(repr(nc.trav["b"].data), "Node(/b)[variable_bitnum_int_modulo_stlc(8, 8)]")

    def test_oprepr(self):
        nc = TestNode.Basic_NodeContainer()
        nw = NodeWrapper(nc.trav["b"])
        nw_plus_3 = nw + 3

        self.assertEqual(f"{nw_plus_3}", "/b + 3")


















