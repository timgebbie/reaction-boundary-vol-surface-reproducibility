"""G02: measure the same common-input book at two operational resolutions."""
from math import gamma, pi, sin
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from functions.structural_profiles import activity_profile, profile_components
from scripts.check_effective_cumulant import rate
from scripts.run_effective_cumulant_surface import B, G, GAMMA, K, STYLE, UNIT, memory, row, rule
from scripts.run_frozen_response import write_csv

FLOOR = 1e-6
LAGS = (1., 100.)
LABELS = ("full", "frozen", "collective", "cross")
OUTPUT = ROOT / "outputs/v2"


def elasticities(z, step):
    """Partial elasticities at each state of its physical book."""
    perturbation = np.exp(step)
    plus = row(FLOOR, 128, z*perturbation)
    minus = row(FLOOR, 128, z/perturbation)
    lag_slopes = 1 + np.log(plus[:, :3]/minus[:, :3])/(2*step)
    # At fixed dimensional mobility, feedback and floor, restore their
    # dimensionless values in the units of the perturbed resilience.
    def physical_rates(factor):
        return factor**GAMMA * row(FLOOR/factor, 128, z*factor,
                                   mobility=K/np.sqrt(factor), feedback=G/factor**B)
    up = physical_rates(perturbation)
    down = physical_rates(1/perturbation)
    dimensional = np.log(up[:, :3]/down[:, :3])/(2*step)
    # The collective transfer has no explicit resilience in physical units.
    np.testing.assert_allclose(dimensional[:, 2], 0., atol=1e-9)
    return lag_slopes, dimensional[:, 0]


def physical_derivative(z):
    """Differentiate the frozen transfer at fixed physical frequency inside the integral."""
    x, weights = rule(128)
    result = []
    for lag in z:
        w = x/lag
        frozen = np.sqrt(pi)/np.sqrt(1+1j*w)
        collective = K/(1j*w*(1+G*memory(w, FLOOR)))
        derivative = -np.real((frozen+collective).conj()*frozen/(1+1j*w))
        result.append(np.dot(weights*w**(GAMMA-1)/lag**2, derivative))
    return np.asarray(result)


def audited_terms(z):
    terms = row(FLOOR, 128, z)
    coarse = row(FLOOR, 64, z)
    np.testing.assert_allclose(terms, coarse, rtol=1e-5, atol=0)
    np.testing.assert_allclose(terms[:, 0], terms[:, 1:].sum(axis=1), rtol=1e-10, atol=0)
    if np.any(abs(terms[:, 3]) > 2*np.sqrt(terms[:, 1]*terms[:, 2])*(1+1e-12)):
        raise ValueError("Cross covariance exceeds its bound")
    def floor_memory(w):
        return memory(np.array([w]), FLOOR)[0]
    adaptive = np.array([[rate(lag, j, floor_memory) for j in range(4)] for lag in z])
    np.testing.assert_allclose(terms, adaptive, rtol=1e-5, atol=0)
    slopes, physical = elasticities(z, .005)
    coarse_slopes, coarse_physical = elasticities(z, .01)
    np.testing.assert_allclose(slopes, coarse_slopes, rtol=0, atol=1e-5)
    np.testing.assert_allclose(physical, coarse_physical, rtol=0, atol=1e-5)
    np.testing.assert_allclose(physical, physical_derivative(z)/terms[:, 0], rtol=0, atol=1e-5)
    return terms, slopes, physical, np.max(abs(terms/adaptive-1), axis=1)


def verify_window(z):
    """Check the full and collective lag slopes for a further decade at every state."""
    grid = np.genfromtxt(OUTPUT/"effective-cumulant-surface.csv", names=True, delimiter=",")
    grid = grid[grid["r"] == FLOOR]
    edges = grid["z"]
    if not edges[0] <= min(z) <= 10*max(z) <= edges[-1]:
        raise ValueError("Requested window exceeds the operational reference grid")
    overlaps = (edges[1:] >= min(z)) & (edges[:-1] <= 10*max(z))
    for column in ("Xi_full", "Xi_collective"):
        slope = 1 + np.diff(np.log(grid[column]))/np.diff(np.log(edges))
        if not np.all((slope[overlaps] >= .9) & (slope[overlaps] <= 1.1)):
            raise ValueError(f"{column} has a lag interval outside the slope band")
        print(f"{column} decade checks: {slope[overlaps].min():.6f} to {slope[overlaps].max():.6f}")


def plot(m, maturity, surfaces):
    from matplotlib.colors import Normalize
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(9.3, 7.8), layout="constrained")
    norm = Normalize(.2, 1.6)
    mesh_m, mesh_t = np.meshgrid(m, maturity)
    levels = np.arange(.20, 1.61, .05)
    for i, (delta, vol) in enumerate(zip(LAGS, surfaces)):
        if not norm.vmin <= vol.min() <= vol.max() <= norm.vmax:
            raise ValueError("Common physical volatility axis would clip this surface")
        ax = fig.add_subplot(2, 2, 2*i+1, projection="3d")
        surf = ax.plot_surface(mesh_m, mesh_t, vol, cmap="viridis", norm=norm,
                               linewidth=.18, edgecolor=(.93, .93, .93, .55),
                               antialiased=True, rcount=70, ccount=70)
        STYLE.style_3d_axes(ax)
        ax.set(xlim=(m[0], m[-1]), ylim=(maturity[0], maturity[-1]),
               zlim=(.2, 1.6), zticks=np.arange(.2, 1.61, .2),
               xticks=(-.3, 0, .3), yticks=(.25, 1., 2.),
               xlabel="log-moneyness $m$", ylabel="maturity $T$ (years)",
               zlabel="projected volatility")
        ax.set_title(f"Operational lag $\\Delta={delta:g}$", fontsize=11)
        contour = fig.add_subplot(2, 2, 2*i+2)
        lines = contour.contour(mesh_m, mesh_t, vol, levels=levels, colors="black", linewidths=.8)
        contour.clabel(lines, fmt="%.2f", fontsize=8)
        contour.set(xlabel="log-moneyness $m$", ylabel="maturity $T$ (years)")
        contour.set_title("Projected volatility contours", fontsize=11)
        contour.grid(color=".9", lw=.5)
    bar = fig.colorbar(surf, ax=fig.axes, location="bottom", shrink=.55, pad=.035, aspect=35)
    bar.set_label("Projected volatility (common units)")
    for suffix in ("pdf", "png"):
        fig.savefig(ROOT/f"figures/v2/structural/eft-lag-comparison.{suffix}", dpi=180)
    plt.close(fig)


def main():
    config = STYLE.load_config()
    m, maturity = STYLE.planned_grid(config)
    params = config["baseline"]
    profile = profile_components("combined_structural", m, params, "high_z")
    nu = profile["z"]/params["Delta"]
    factor = 2*gamma(1-GAMMA)*sin(pi*GAMMA/2)
    scale = factor*profile["A_eff"]*nu**GAMMA/(4*pi*profile["L"]**2)
    activity = activity_profile(maturity, params["alpha0"], params["a_short"], params["tau_alpha"])
    published = np.genfromtxt(OUTPUT/"eft-projected-volatility.csv", names=True, delimiter=",")
    np.testing.assert_array_equal(published["log_moneyness"], np.tile(m, len(maturity)))
    np.testing.assert_array_equal(published["maturity_years"], np.repeat(maturity, len(m)))
    records, surfaces = [], []
    for delta in LAGS:
        z = nu*delta
        terms, slopes, physical, error = audited_terms(z)
        vol = np.sqrt(activity[:, None]*scale*terms[:, 0])
        if delta == LAGS[0]:
            np.testing.assert_allclose(vol.ravel(), published["sigma_candidate"], rtol=1e-12)
        else:
            verify_window(z)
        surfaces.append(vol)
        for j, state in enumerate(m):
            record = dict(m=state, delta=delta, nu=nu[j], z=z[j], r=FLOOR,
                          rate_scale=scale[j], full_over_ideal=terms[j, 0]/UNIT)
            for k, name in enumerate(LABELS):
                record["Xi_"+name] = scale[j]*terms[j, k]
                if k:
                    record["fraction_"+name] = terms[j, k]/terms[j, 0]
            record.update(p_full=slopes[j, 0], p_frozen=slopes[j, 1], p_collective=slopes[j, 2],
                          elasticity_fixed_dimensionless=GAMMA+slopes[j, 0]-1,
                          elasticity_fixed_dimensional=physical[j], max_adaptive_rel=error[j])
            records.append(record)
    write_csv("eft-structural-components.csv", records)
    np.savetxt(OUTPUT/"eft-in-window-volatility.csv",
               np.column_stack((np.tile(m, len(maturity)), np.repeat(maturity, len(m)), surfaces[1].ravel())),
               delimiter=",", header="log_moneyness,maturity_years,sigma_candidate", comments="")
    plot(m, maturity, surfaces)


if __name__ == "__main__":
    main()
