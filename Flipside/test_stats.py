from unittest import TestCase
from Flipside.Stats import *


class TestDataClasses(TestCase):
    def test_ModificationProbability(self):
        # See the comments of ModificationProbability for the justification
        # behind these tests.
        self.assertAlmostEqual(ModificationProbability(0.9,1),0.05)
        self.assertAlmostEqual(ModificationProbability(0.9,99999999),5)

