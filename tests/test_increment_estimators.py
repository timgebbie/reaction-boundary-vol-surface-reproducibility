import unittest

import numpy as np

from functions.increment_estimators import estimates, path_moments
from scripts.check_increment_centering import brownian_target
from scripts.run_nonlinear_field import increment_stats, input_path


class IncrementEstimators(unittest.TestCase):
    def test_integer_and_interpolated_brownian_loss(self):
        # Two origins: adjacent length-two increments share a single shock.
        np.testing.assert_allclose(brownian_target(2, 4), [2, 1.5])
        np.testing.assert_allclose(brownian_target(1.5, 4), [1.25, .875])

    def test_signed_products_and_drift(self):
        rng = np.random.default_rng(131)
        q, x = rng.normal(size=(2, 5, 30))
        q += np.arange(30)
        paths = np.stack((q+x, q, x), axis=-1)
        lags = np.array([2., 3.5])
        raw, means = path_moments(paths, lags)
        within, second, corrected = estimates(raw, means)
        np.testing.assert_allclose(within, np.mean([increment_stats(p, lags) for p in paths], axis=0))
        pairs = [(a,b) for i,a in enumerate(means) for j,b in enumerate(means) if i != j]
        mu = np.mean([np.stack((a[:,0]*b[:,0], a[:,1]*b[:,1], a[:,2]*b[:,2], a[:,1]*b[:,2]), axis=1)
                      for a,b in pairs], axis=0)
        np.testing.assert_allclose(second-mu, corrected)
        for v in (within, second, corrected):
            np.testing.assert_allclose(v[:,0], v[:,1]+v[:,2]+2*v[:,3])

    def test_historical_forcing_prefix(self):
        np.testing.assert_array_equal(input_path(.4, 0), input_path(.4, 0, duration=2304)[:5121])
