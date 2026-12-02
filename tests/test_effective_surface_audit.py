"""Two resilience controls on identical central states at two lags."""
import unittest
import numpy as np

from scripts.run_effective_cumulant_surface import GAMMA
from scripts.run_effective_surface_audit import elasticities


class EffectiveSurfaceAuditTests(unittest.TestCase):
    def test_controls_on_the_same_book(self):
        slopes, fixed_dimensional = elasticities(np.array([10., 1000.]), .005)
        fixed_dimensionless = GAMMA + slopes[:, 0] - 1
        np.testing.assert_allclose(fixed_dimensionless, [-.248430, .503001], atol=2e-6)
        np.testing.assert_allclose(fixed_dimensional, [-.381533, -.041484], atol=2e-6)
