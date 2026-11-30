"""Render the frozen and effective volatility surfaces on common log-moneyness, maturity and volatility axes."""
from importlib import import_module
from math import gamma, pi, sin

import numpy as np
from run_effective_cumulant_surface import B, GAMMA, row

from compose_readme_low_z import FIGURES, compose

stage = import_module("05_generate_matplotlib_figures_v3")


def main():
    directory = FIGURES / "v2" / "structural"
    directory.mkdir(exist_ok=True)
    config = stage.load_config()
    m, maturity = stage.planned_grid(config)
    for profile in stage.PROFILE_NAMES:
        for regime in ("low_z", "high_z"):
            vol = stage.projected_volatility_surface(m, maturity, config["baseline"], profile, regime)
            stage.save_surface(profile, regime, m, maturity, vol, limits=(0.4, 1.6), directory=directory)
    # Apply the same absolute forcing, liquidity and clock as the high-z comparator.
    # Restoring dimensions of the benchmark transfers contributes G0^2 nu^(gamma-1).
    params = config["baseline"]
    assert params["gamma"] == GAMMA and np.isclose(B, (1-GAMMA)/2)
    from functions.structural_profiles import activity_profile, profile_components
    profile = profile_components("combined_structural", m, params, "high_z")
    z = profile["z"]
    nu = z/params["Delta"]
    floor = 1e-6
    terms = row(floor, 128, z)
    assert np.allclose(terms[:, 0], terms[:, 1:].sum(axis=1), rtol=1e-10, atol=0)
    assert np.allclose(terms[:, 0], row(floor, 64, z)[:, 0], rtol=1e-5, atol=0)
    spectral_factor = 2*gamma(1-GAMMA)*sin(pi*GAMMA/2)
    scale = spectral_factor*profile["A_eff"]*nu**GAMMA/(4*pi*profile["L"]**2)
    clock = activity_profile(maturity, params["alpha0"], params["a_short"], params["tau_alpha"])
    vol = np.sqrt(clock[:, None]*scale*terms[:, 0])
    assert np.allclose(vol**2/clock[:,None], scale*terms[:, 0], rtol=1e-12)
    stage.save_surface("combined_structural", "eft", m, maturity, vol, limits=(.4,1.6), directory=directory)
    stage.save_contour("combined_structural", "eft", m, maturity, vol, directory=directory)
    np.savetxt(stage.PROJECT_ROOT/"outputs/v2/eft-projected-volatility.csv",
               np.column_stack((np.tile(m,len(maturity)), np.repeat(maturity,len(m)), vol.ravel())),
               delimiter=",", header="log_moneyness,maturity_years,sigma_candidate", comments="")
    for regime in ("high-z", "low-z", "eft"):
        compose(regime, directory, directory)


if __name__ == "__main__":
    main()
