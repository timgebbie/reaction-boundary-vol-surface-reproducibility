"""Known Brownian and matched spectral controls for the nonlinear sampling design."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t as student

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from functions.increment_estimators import increments
from scripts.run_frozen_response import write_csv
from functions.response_balance import slope
from scripts.run_root_variance import LAGS, OFFSETS, SUPPORT, phase_filter


def brownian_target(lag, length):
    j = int(np.floor(lag))
    weights = np.r_[np.ones(j), lag-j]
    cov = np.correlate(weights, weights, mode="full")[j:]
    count = length - int(np.ceil(lag))
    h = np.arange(1, min(len(cov), count))
    lost = (count*cov[0] + 2*np.dot(count-h, cov[h]))/count**2
    return cov[0], lost


def spectral_target(omega, power, lag, length):
    j = int(np.floor(lag))
    f = lag-j
    # Unit-spaced observations alias the quarter-time Fourier frequencies.
    angle = (omega + np.pi) % (2*np.pi) - np.pi
    jump = np.expm1(1j*angle*j) + f*np.exp(1j*angle*j)*np.expm1(1j*angle)
    count = length-int(np.ceil(lag))
    window = np.sinc(count*angle/(2*np.pi))/np.sinc(angle/(2*np.pi))
    density = abs(jump)**2*power
    n = 2*(len(omega)-1)
    return (2*density.sum()/n, 2*np.dot(density, window**2)/n)


def compare(paths, target, model, gamma, floor):
    rows = []
    for lag in LAGS:
        variance, lost = target(lag, paths.shape[1])
        d = increments(paths, lag)
        mean = d.mean(axis=1)
        raw = np.mean(d*d, axis=1)
        within = raw - mean**2
        n = len(paths)
        # The independent-mean estimator is a U-statistic; use path jackknife.
        def corrected(total, sum_mean, sum_square, size):
            return total/size-(sum_mean**2-sum_square)/(size*(size-1))
        val = corrected(raw.sum(), mean.sum(), np.dot(mean, mean), n)
        leave = corrected(raw.sum()-raw, mean.sum()-mean, np.dot(mean, mean)-mean**2, n-1)
        se_corrected = np.sqrt((n-1)/n * np.sum((leave-leave.mean())**2))
        for estimator, point, theory, se in (
                ("within", within.mean(), variance-lost, within.std(ddof=1)/np.sqrt(n)),
                ("zero_mean", raw.mean(), variance, raw.std(ddof=1)/np.sqrt(n)),
                ("independent_mean", val, variance, se_corrected)):
            # One validation family covers all 5 controls, 17 lags and 3 estimators.
            half = student.ppf(1-.01/(2*5*len(LAGS)*3), n-1)*se
            if abs(point-theory) > half:
                raise ArithmeticError(f"Linear control outside Monte Carlo band: {model}, {lag}, {estimator}")
            rows.append(dict(model=model, gamma=gamma, floor=floor, paths=n, observations=paths.shape[1],
                             lag=lag, estimator=estimator, target=theory, estimate=point,
                             exact_loss_fraction=lost/variance, path_se=se, halfwidth_99_family=half))
    return rows


def compare_slopes(paths, target, model, gamma, floor):
    """Apply the same nine-offset fit to exact, ensemble and delete-one variances."""
    n = len(paths)
    values = np.empty((3, *SUPPORT.shape))
    theory = np.empty_like(values)
    leaves = np.empty((n, *values.shape))
    for key, lag in np.ndenumerate(SUPPORT):
        d = increments(paths, lag)
        mean, raw = d.mean(axis=1), (d*d).mean(axis=1)
        within = raw-mean**2
        v, lost = target(lag, paths.shape[1])
        theory[(slice(None), *key)] = (v-lost, v, v)
        def summary(total_raw, total_within, total_mean, total_sq, size):
            return (total_within/size, total_raw/size,
                    total_raw/size-(total_mean**2-total_sq)/(size*(size-1)))
        sums = (raw.sum(), within.sum(), mean.sum(), np.dot(mean, mean))
        values[(slice(None), *key)] = summary(*sums, n)
        deleted = [total-obs for total, obs in zip(sums, (raw, within, mean, mean**2))]
        leaves[(slice(None), slice(None), *key)] = np.asarray(summary(*deleted, n-1)).T
    exact, estimated, loo = [slope(OFFSETS, np.log(v)) for v in (theory, values, leaves)]
    se = np.sqrt((n-1)/n * np.sum((loo-loo.mean(axis=0))**2, axis=0))
    width = student.ppf(1-.01/(2*5*len(LAGS)*3), n-1)*se
    if np.any(abs(estimated-exact) > width):
        raise ArithmeticError(f"Linear slope outside validation band: {model}, {gamma}, {floor}")
    return [dict(model=model, gamma=gamma, floor=floor, paths=n, lag=lag, estimator=name,
                 target=exact[i,j], estimate=estimated[i,j], path_se=se[i,j], halfwidth_99_family=width[i,j])
            for i, name in enumerate(("within", "zero_mean", "independent_mean"))
            for j, lag in enumerate(LAGS)]


def main():
    length, count, n, h = 1025, 256, 16384, .25
    rng = np.random.default_rng(33001)
    brownian = np.column_stack((np.zeros(count), np.cumsum(rng.normal(size=(count, length-1)), axis=1)))
    rows = compare(brownian, brownian_target, "Brownian", "", "")
    slopes = compare_slopes(brownian, brownian_target, "Brownian", "", "")
    omega = 2*np.pi*np.fft.rfftfreq(n, h)
    for gamma in (.4, .6):
        amp = np.zeros_like(omega)
        amp[1:-1] = .1/np.sqrt(h)*(2*np.sin(omega[1:-1]*h/2)/h)**((gamma-1)/2)
        for floor in (1e-7, .02):
            filt = amp * phase_filter(omega, (1-gamma)/2, 4., floor, 64)
            paths = []
            for rep in range(count):
                rng = np.random.default_rng([1700, round(100*gamma), rep])
                spectrum = np.fft.rfft(rng.standard_normal(n))*filt
                paths.append(np.fft.irfft(spectrum, n=n)[4*256:4*(256+length):4])
            def target(lag, samples):
                return spectral_target(omega, abs(filt)**2, lag, samples)
            rows.extend(compare(np.asarray(paths), target, "aligned_linear", gamma, floor))
            slopes.extend(compare_slopes(np.asarray(paths), target, "aligned_linear", gamma, floor))
    write_csv("centering-linear-controls.csv", rows)
    write_csv("centering-linear-slopes.csv", slopes)
    print(f"Verified {len(rows)} matched variance and {len(slopes)} local-slope targets.", flush=True)


if __name__ == "__main__":
    main()
