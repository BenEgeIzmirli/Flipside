from unittest import TestCase
from Flipside.trash.Wrapper import Wrapper

class TestWrapper(TestCase):
    def test_singleton(self):
        class test:
            pass
        v = test()
        x1 = Wrapper(v)
        x2 = Wrapper(v)
        self.assertEqual(x1,x2)

    def test_passthrough(self):
        x = Wrapper(5)
        self.assertEqual(x+5,10)
        self.assertEqual(5+x,10)

    def test_arbitrary(self):
        class test:
            def __init__(self, val):
                self.val = val

            def __mul__(self, other):
                return self.val + 1

            def __mod__(self, other):
                return self.val + 2

            __rmul__ = __mul__
            __rmod__ = __mod__
        v = test(6)
        x1 = Wrapper(v)
        self.assertEqual(x1 * 69,7)
        self.assertEqual(x1 % 3,8)

    def test___pre__(self):
        class pretest(Wrapper):
            def __pre__(self,wrapped_obj):
                if hasattr(wrapped_obj,"expired"):
                    return wrapped_obj.expired
        class obj(int):
            def value(self):
                return int(self)
        v1 = obj(5)
        v2 = obj(7)
        x = pretest(v1)
        self.assertEqual(x.value(),5)
        x.expired = v2
        self.assertEqual(x.value(),7)