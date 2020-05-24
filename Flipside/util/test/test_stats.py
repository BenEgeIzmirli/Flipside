from unittest import TestCase
from Flipside.util.Stats import *


class TestStats(TestCase):
    def test_ModificationProbability(self):
        # See the comments of ModificationProbability for the justification
        # behind these tests.
        self.assertAlmostEqual(ModificationProbability(1000000,0.9),0.000005) # about 5 elements will be modified
        self.assertAlmostEqual(ModificationProbability(1,0.9),0.05) # about 5% chance of modifying it

