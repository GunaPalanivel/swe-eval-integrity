import runpy
import unittest
from fractions import Fraction
from pathlib import Path

study = Path(__file__).resolve().parents[1] / "studies/early-stop-bounds/reproduce.py"
bounds = runpy.run_path(str(study))["bounds"]


class EarlyStopTests(unittest.TestCase):
    def test_missing_slot_and_completed_zero_differ(self):
        self.assertEqual(bounds([3], 2, 4), (Fraction(3, 8), Fraction(7, 8)))
        self.assertEqual(bounds([3, 0], 2, 4), (Fraction(3, 8), Fraction(3, 8)))

    def test_no_observations(self):
        self.assertEqual(bounds([], 3, 4), (0, 1))

    def test_invalid_points_or_population(self):
        for args in [([0, 1], 1, 1), ([], 0, 4), ([], 2, 0), ([5], 2, 4),
                     ([-1], 2, 4), ([True], 2, 4), ([], True, 4), ([], 2, 4.5)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                bounds(*args)
