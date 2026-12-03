"""Matched nonlinear root paths for the finite-horizon increment-estimator audit."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t as student

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from functions.increment_estimators import estimates, path_moments
from functions.nonlinear_field import evolve
from functions.response_balance import slope
from scripts.run_frozen_response import write_csv
from scripts.run_nonlinear_field import CASES, input_path
from scripts.run_root_variance import OFFSETS, LAGS, SUPPORT

GAMMAS = (.4, .6)
DTS = (.125, .0625, .03125)
PATHS = 12
BURN = 256
HALF = 1024
ESTIMATORS = ("within", "zero_mean", "independent_mean")


def simulate_grid(dt):
    """The same 12 seed families per gamma drive every case and time step."""
    paths, failures = [], []
    for gamma in GAMMAS:
        force = np.stack([input_path(gamma, rep, duration=BURN+2*HALF) for rep in range(PATHS)])
        for case, epsilon, floor in CASES:
            field, failed, reason, *_ = evolve(force, np.full(PATHS, (1-gamma)/2),
                                              np.full(PATHS, epsilon), np.full(PATHS, floor),
                                              half_width=18, dx=.05, dt=dt, nodes=64)
            if np.any(np.isfinite(failed)) or not np.all(np.isfinite(field)):
                raise ArithmeticError(f"Invalid field at {gamma}, {case}, {dt}: {list(zip(failed,reason))}")
            paths.append(field)
            failures.append(np.sum(np.isfinite(failed)))
            print(f"Root paths complete: dt={dt}, gamma={gamma}, case={case}", flush=True)
    return np.asarray(paths), np.asarray(failures)


def measure(raw, means):
    moment = estimates(raw, means)
    vy, vq, vx, cross = np.moveaxis(moment, -1, 0)
    if np.any(vy <= 0) or np.max(abs(vy-vq-vx-2*cross)/vy) > 1e-10:
        raise ArithmeticError("Nonpositive root variance or inconsistent signed decomposition")
    return moment[:, :, len(OFFSETS)//2], slope(OFFSETS, np.log(vy))


def jackknife_se(leave):
    return np.sqrt((len(leave)-1)/len(leave) * np.sum((leave-leave.mean(axis=0))**2, axis=0))


def analyse_design(raw, means, n):
    raw, means = raw[:n], means[:n]
    centre, exponent = measure(raw, means)
    slopes = []
    for held in range(n):
        kept = np.arange(n) != held
        slopes.append(measure(raw[kept], means[kept])[1])
    return centre, exponent, np.asarray(slopes)


def record(rows, dt, gamma, name, block, n, result):
    centre, exponent, leave = result
    # One family per design, case and estimator, across its 17 central lags.
    critical = student.ppf(1-.05/(2*len(LAGS)), n-1)
    width = critical*jackknife_se(leave)
    shift_width = critical*jackknife_se(leave-leave[:, :1])
    for i, estimator in enumerate(ESTIMATORS):
        for j, lag in enumerate(LAGS):
            vy, vq, vx, cross = centre[i, j]
            rows.append(dict(dt=dt, gamma=gamma, case=name, block=block, paths=n, lag=lag,
                             estimator=estimator, Vy=vy, Vq=vq, Vxi=vx, C=cross, rate=vy/lag,
                             slope=exponent[i,j], slope_halfwidth=width[i,j],
                             slope_minus_within=exponent[i,j]-exponent[0,j],
                             paired_halfwidth=shift_width[i,j]))


def verify_history(rows):
    import csv
    reference = ROOT / "outputs/v2/matched-field-variance.csv"
    with reference.open() as stream:
        reference_rows = {(float(r["gamma"]), r["case"], float(r["lag"])): r
                          for r in csv.DictReader(stream) if r["grid"] == "joint"}
    for row in rows:
        if (row["dt"], row["block"], row["paths"], row["estimator"]) != (DTS[-1], "early", 4, "within"):
            continue
        old = reference_rows.pop((row["gamma"], row["case"], row["lag"]))
        for key in ("Vy", "Vq", "Vxi", "C", "slope"):
            np.testing.assert_allclose(row[key], float(old[key]), rtol=1e-8, atol=1e-12)
    if reference_rows:
        raise ArithmeticError("Incomplete historical joint-grid comparison")


def audit(grids):
    import itertools
    rows, sensitivity = [], []
    long_results = {}
    for dt, fields, failures in grids:
        for k, (gamma, case) in enumerate(itertools.product(GAMMAS, CASES)):
            name = case[0]
            designs = [("long", slice(BURN, None), (PATHS,))]
            if dt == DTS[-1]:
                designs = [("early", slice(BURN, BURN+HALF+1), (4, 8, PATHS)),
                           ("late", slice(BURN+HALF, None), (PATHS,)),
                           ("long", slice(BURN, None), (4, 8, PATHS))]
            results = {}
            for block, selection, counts in designs:
                raw, means = path_moments(fields[k, :, selection], SUPPORT)
                for n in counts:
                    result = analyse_design(raw, means, n)
                    record(rows, dt, gamma, name, block, n, result)
                    results[block, n] = result
            long_results[dt, k] = results["long", PATHS]
            if dt != DTS[-1]:
                continue
            for label, first, second in [
                    ("time_1/8_to_1/16", long_results[DTS[0], k], long_results[DTS[1], k]),
                    ("time_1/16_to_1/32", long_results[DTS[1], k], long_results[DTS[2], k]),
                    ("early_to_late", results["early", PATHS], results["late", PATHS]),
                    ("early_to_long", results["early", PATHS], results["long", PATHS])]:
                # Same seeds in both designs; delete the same path from each.
                ratio = second[0][2,:,0]/first[0][2,:,0]
                change = second[1][2]-first[1][2]
                paired = second[2][:,2]-first[2][:,2]
                width = student.ppf(1-.05/(2*len(LAGS)), PATHS-1)*jackknife_se(paired)
                for j, lag in enumerate(LAGS):
                    sensitivity.append(dict(gamma=gamma, case=name, comparison=label, lag=lag,
                                            root_variance_ratio=ratio[j], slope_difference=change[j],
                                            paired_halfwidth=width[j], failed_paths=int(failures[k])))
    verify_history(rows)
    # Use a portable precision for distribution, after all full-precision checks.
    for name, table in [("nonlinear-estimator-audit.csv", rows),
                        ("nonlinear-estimator-sensitivity.csv", sensitivity)]:
        write_csv(name, [{k: format(v, ".12g") if isinstance(v, (float, np.floating)) else v
                          for k, v in row.items()} for row in table])
    print(f"Verified historical joint grid; wrote {len(rows)} estimates and {len(sensitivity)} paired comparisons.")


if __name__ == "__main__":
    audit((dt, *simulate_grid(dt)) for dt in DTS)
