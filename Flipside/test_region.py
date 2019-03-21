from unittest import TestCase
from Flipside import *

class TestRegion(TestCase):
    def test_xrefs(self):
        r = Region()
        r['a'] = Const(3,8)
        d = r['a']
        v1 = d.v
        r['a'] = Const(5,8)
        v2 = d.v
        self.assertEqual(v1,3)
        self.assertEqual(v2,5)