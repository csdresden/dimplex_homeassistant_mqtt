"""Regression tests for the pure experimental power helpers."""
import importlib.util
from pathlib import Path
import unittest

path = (Path(__file__).resolve().parents[1] / "custom_components"
        / "dimplex_homeassistant_mqtt" / "utils" / "power.py")
spec = importlib.util.spec_from_file_location("dimplex_power", path)
power = importlib.util.module_from_spec(spec)
spec.loader.exec_module(power)


class PowerTests(unittest.TestCase):
    def test_scale_and_invalid(self):
        self.assertAlmostEqual(power.electrical_power(633), 6.33)
        self.assertEqual(power.electrical_power(0), 0)
        for raw in (None, -1, True, "bad", float("inf"), float("nan")):
            self.assertIsNone(power.electrical_power(raw))

    def test_cop(self):
        self.assertEqual(power.calculate_cop(2767, 633), 4.37)
        for values in ((0, 0), (1, 0), (-1, 1), (None, 1), (1, -1)):
            self.assertIsNone(power.calculate_cop(*values))

    def test_left_rule_restore_and_gaps(self):
        counter = power.EnergyAccumulator()
        counter.restore(10)
        self.assertEqual(counter.update(0, 6), 10)
        self.assertAlmostEqual(counter.update(60, 3), 10.1)
        self.assertAlmostEqual(counter.update(120, 0), 10.15)
        self.assertAlmostEqual(counter.update(180, None), 10.15)
        self.assertAlmostEqual(counter.update(240, 6), 10.15)
        self.assertAlmostEqual(counter.update(500, 6), 10.15)
        self.assertAlmostEqual(counter.update(560, 6), 10.25)
