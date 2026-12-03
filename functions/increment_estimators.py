"""Non-wrapping, overlapping increments with paths as independent sampling units."""
import numpy as np


def increments(paths, lag):
    """Interpolate endpoints on the integer observation grid; use common valid origins."""
    j = int(np.floor(lag))
    fraction = lag - j
    count = paths.shape[1] - int(np.ceil(lag))
    if j < 0 or count <= 0:
        raise ValueError("Lag outside the observation window")
    end = (1 - fraction) * paths[:, j:j+count]
    if fraction:
        end += fraction * paths[:, j+1:j+1+count]
    return end - paths[:, :count]


def products(values):
    """Root, phase and shape squares, followed by the signed phase–shape product."""
    return np.stack((values[..., 0]**2, values[..., 1]**2, values[..., 2]**2,
                     values[..., 1]*values[..., 2]), axis=-1)


def path_moments(paths, lags):
    """Retain each path's raw products and mean increments at every requested lag."""
    raw = np.empty((len(paths), *lags.shape, 4))
    means = np.empty((len(paths), *lags.shape, 3))
    for index, lag in np.ndenumerate(lags):
        d = increments(paths, lag)
        raw[(slice(None), *index)] = products(d).mean(axis=1)
        means[(slice(None), *index)] = d.mean(axis=1)
    return raw, means


def estimates(raw, means):
    """Return within-path, raw second moment, and independent-path mean correction."""
    n = len(means)
    if n < 2:
        raise ValueError("The independent-path correction requires at least two paths")
    second = raw.mean(axis=0)
    mean_products = products(means).mean(axis=0)
    # Ordered pairs of distinct paths estimate the product of population means.
    independent_product = (n*products(means.mean(axis=0))-mean_products)/(n-1)
    return np.stack((second-mean_products, second, second-independent_product))
