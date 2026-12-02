"""Measure frozen-branch accuracy and lag sensitivity at the released profile scales."""
import csv
from functools import lru_cache
from itertools import product
import json
from math import exp, isclose, log, pi, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad
from scipy.special import k0

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from functions.frozen_response import crossover, frozen_variance, time_covariance_check
from functions.response_regimes import response_factor
from functions.structural_profiles import z_profile
from scripts.run_frozen_response import write_csv

# The same two physical cutoffs as the v2.1.0 time/frequency benchmark.
CUTOFFS = (0.001, 0.08)


@lru_cache(maxsize=None)
def rates(branch, gamma, nu, tau0, delta):
    """Variance per operational lag, in units with A_m = D = L = 1."""
    z = nu * delta
    factor = delta**(-gamma)
    asymptote = float(response_factor(branch, gamma, z)) * factor
    zero = crossover(gamma, z) * factor
    finite = frozen_variance(gamma, nu, tau0, delta) / delta
    if not all(np.isfinite(v) and v > 0 for v in (asymptote, zero, finite)):
        raise ArithmeticError(f"Invalid rate at {(branch, gamma, nu, tau0, delta)}")
    return dict(rate_branch=asymptote, rate_zero=zero, rate_finite=finite)


def grid_rows(config, ranges):
    base = config["baseline"]
    axis = config["state_axis"]
    states = np.linspace(*axis["range"], axis["num_points"])
    for branch, marker_name in (("low_z", "z_low"), ("high_z", "z_high0")):
        for gamma, marker, skew in product(ranges["gamma"], ranges[marker_name], ranges["nu_skew"]):
            baseline_profile = marker == base[marker_name] and skew == base["nu_skew"]
            sample = states if baseline_profile else np.linspace(*axis["range"], 5)
            delta = base["Delta"]
            for m, z in zip(sample, z_profile(sample, marker, skew)):
                for tau0 in CUTOFFS:
                    values = rates(branch, gamma, z / delta, tau0, delta)
                    row = dict(branch=branch, gamma=gamma, marker=marker, nu_skew=skew,
                               m=m, delta=delta, nu=z/delta, z=z, tau0=tau0,
                               tau0_over_delta=tau0/delta, nu_tau0=z/delta*tau0, **values)
                    for estimate, reference in (("branch", "zero"), ("zero", "finite"), ("branch", "finite")):
                        ratio = values["rate_"+estimate] / values["rate_"+reference]
                        key = f"{estimate}_vs_{reference}"
                        row[f"rate_rel_{key}"] = ratio - 1
                        row[f"vol_rel_{key}"] = sqrt(ratio) - 1
                    yield row


def resolution_rows(config, ranges):
    base = config["baseline"]
    m_min, m_max = config["state_axis"]["range"]
    reference = base["Delta"]
    for branch, name in (("low_z", "z_low"), ("high_z", "z_high0")):
        for gamma, m, tau0 in product(ranges["gamma"], (m_min, 0., m_max), CUTOFFS):
            z_ref = float(z_profile(m, base[name], base["nu_skew"]))
            nu_ref = z_ref / reference
            original = rates(branch, gamma, nu_ref, tau0, reference)
            for control, delta in product(("fixed_z", "fixed_nu"), ranges["Delta"]):
                nu = z_ref/delta if control == "fixed_z" else nu_ref
                values = rates(branch, gamma, nu, tau0, delta)
                ratios = {key+"_ratio": value/original[key] for key, value in values.items()}
                if control == "fixed_z" and not isclose(ratios["rate_zero_ratio"], (delta/reference)**(-gamma)):
                    raise ArithmeticError("Zero-cutoff fixed-z resolution law failed")

                # A symmetric, fixed-physical-coefficient log derivative at the current z.
                z = nu * delta
                h = 1e-3
                elasticity = -gamma
                if control == "fixed_nu":
                    elasticity += log(crossover(gamma, z*exp(h))/crossover(gamma, z*exp(-h)))/(2*h)
                yield dict(control=control, branch=branch, gamma=gamma, m=m, delta=delta,
                           nu=nu, z=z, tau0=tau0, tau0_over_delta=tau0/delta,
                           nu_tau0=nu*tau0, zero_rate_log_derivative=elasticity, **values, **ratios)


def validation_rows(config, ranges):
    """Check independent time integrals and spectral refinement at the sampled extremes."""
    base = config["baseline"]
    m_min, m_max = config["state_axis"]["range"]
    skew = max(ranges["nu_skew"])
    for name in ("z_low", "z_high0"):
        zs = (min(ranges[name])*exp(skew*m_min), base[name], max(ranges[name])*exp(skew*m_max))
        for gamma, z in product(ranges["gamma"], zs):
            # Frozen kernel autocorrelation at unit resilience is K_0(|h|)/(4 pi).
            # Isolate the |x-z| cusp before subtraction. The substitution
            # u = |x-z|**(1-gamma) supplies its Jacobian analytically.
            power = 1 / (1-gamma)
            level = quad(lambda u: power*k0(u**power), 0., 1.)[0]
            level += quad(lambda x: k0(x)*x**(-gamma), 1., 100.)[0]
            half = z/2
            left = quad(lambda x: k0(x)*(z-x)**(-gamma), 0., half)[0]
            left += quad(lambda u: power*k0(z-u**power), 0., half**(1-gamma))[0]
            right = quad(lambda u: power*k0(z+u**power), 0., (100-z)**(1-gamma))[0]
            smooth = quad(lambda x: k0(x)*(z+x)**(-gamma), 0., z)[0]
            smooth += quad(lambda x: k0(x)*(z+x)**(-gamma), z, 100.)[0]
            real = 2*level-left-right-smooth
            zero_time = real*z**(gamma-1)/(2*pi)
            zero_spec = crossover(gamma, z)
            for tau0 in CUTOFFS:
                finite_spec = frozen_variance(gamma, z, tau0, 1.)
                fine = frozen_variance(gamma, z, tau0, 1., tol=1e-10, rate_order=128)
                finite_time, _ = time_covariance_check(gamma, z, tau0, 1., tol=1e-9)
                errors = dict(zero_domain_rel=abs(zero_spec/zero_time-1),
                              finite_domain_rel=abs(finite_spec/finite_time-1),
                              finite_refinement_rel=abs(finite_spec/fine-1))
                if not all(v < 1e-6 for v in errors.values()):
                    raise ArithmeticError(f"Quadrature discrepancy at {(gamma,z,tau0)}: {errors}")
                yield dict(gamma=gamma, z=z, delta=1., tau0=tau0, zero_spectral=zero_spec,
                           zero_time=zero_time, finite_spectral=finite_spec, finite_time=finite_time,
                           finite_refined=fine, **errors)


def main():
    config = json.loads((ROOT/"config/profile-definitions-v1.json").read_text())
    with (ROOT/"config/parameter-ranges-v1.csv").open(newline="") as handle:
        ranges = {r["parameter"]: tuple(float(r[k]) for k in ("range_min", "baseline", "range_max"))
                  for r in csv.DictReader(handle)}
    # Verify before writing the new tables.
    checks = list(validation_rows(config, ranges))
    accuracy = list(grid_rows(config, ranges))
    resolution = list(resolution_rows(config, ranges))
    for name, rows in (("frozen-accuracy", accuracy), ("frozen-resolution", resolution),
                       ("frozen-accuracy-checks", checks)):
        write_csv(name+".csv", rows)
        print(f"{name}: {len(rows)} rows")


if __name__ == "__main__":
    main()
