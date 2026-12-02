"""Regression checks for the two resolution interventions in the accuracy tables."""
import json
from pathlib import Path
import unittest

from scripts.run_frozen_accuracy import resolution_rows


class FrozenAccuracyTests(unittest.TestCase):
    def test_doubling_at_fixed_resilience_and_fixed_z(self):
        root = Path(__file__).resolve().parents[1]
        config = json.loads((root/"config/profile-definitions-v1.json").read_text())
        rows = resolution_rows(config, {"Delta": (1., 2.), "gamma": (.55,)})
        centre = {row["control"]: row for row in rows if row["branch"] == "high_z"
                  and row["m"] == 0 and row["tau0"] == .001 and row["delta"] == 2}
        fixed_z, fixed_nu = centre["fixed_z"], centre["fixed_nu"]
        self.assertEqual((fixed_z["nu"], fixed_z["z"]), (5., 10.))
        self.assertEqual((fixed_nu["nu"], fixed_nu["z"]), (10., 20.))
        self.assertAlmostEqual(fixed_z["rate_zero_ratio"], 2**(-.55), places=12)
        self.assertAlmostEqual(fixed_nu["rate_zero_ratio"], .513754, places=6)
        self.assertAlmostEqual(fixed_nu["rate_finite_ratio"], .521847, places=6)
