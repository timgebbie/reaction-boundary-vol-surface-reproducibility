# Frozen-response accuracy and resolution sensitivity

2 December 2026 · G01 on main · tagged reference [v2.1.0](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/tree/v2.1.0)

The operational observable is the stationary unconditional increment variance divided by its physical lag. [Supplement addendum](../../supplementary-materials/Frozen-response-accuracy-G01.pdf) · [Manuscript provenance](../../figure-table-manifest.md#manuscript-provenance)

## Grid and denominators

The [accuracy table](../../outputs/v2/frozen-accuracy.csv) gives 1,932 samples. Both regimes use the released marker minimum, baseline and maximum, the skew values 0, 1 and 2, the memory exponents 0.30, 0.55 and 0.80, and physical cutoffs 0.001 and 0.08. The baseline marker and skew use every one of the 121 historical state points at each exponent. The other profiles use five equally spaced states including both endpoints. Lag is one. Each accuracy row represents the scalar response with unit amplitudes. Multiplication by the common activity and forcing/liquidity prefactors cancels from the relative errors. These comparisons apply to all three historical profiles by using their respective local z values.

The three rates are the leading branch, the unapproximated zero-cutoff crossover, and the finite-cutoff spectral rate. Each relative error column names the estimate and reference. Rate error is estimate/reference minus one. Volatility error is the square root of the same ratio minus one. The finite-cutoff runs use the shifted Abel kernel and the regularised forcing covariance from Appendix A. They are numerical controls. The historical structural profiles specify no calibrated physical cutoff.

| Memory exponent | Largest low-branch excess over full zero-cutoff rate | Largest high-branch excess | High-branch excess at baseline centre |
|---|---:|---:|---:|
| 0.30 | 2.62% | 83.97% | 42.78% |
| 0.55 | 1.29% | 21.64% | 8.61% |
| 0.80 | 0.49% | 3.77% | 0.98% |

Each low-branch maximum occurs at marker 0.1, skew 2, m=0.3 (z=0.18221). Each high-branch maximum occurs at marker 5, skew 2, m=−0.3 (z=2.74406). On the baseline high-z profile itself the errors span 37.66–48.93%, 7.19–10.37%, and 0.76–1.26%, respectively. Across all samples, the largest branch/finite rate ratio occurs at gamma 0.80, z=45.553 and cutoff 0.08. There, nu times the cutoff is 3.64 and the ratio is about 1.32 million. This large ratio reflects a heavily suppressed finite-cutoff denominator outside the scale separation needed for using the zero-cutoff plateau. At gamma 0.55, z=10 and cutoff 0.001 the corresponding ratio is 2.191, of which a factor 1.086 is attributable to use of the leading branch and a factor 2.017 to removal of the cutoff.

## Two resolution controls

The [resolution table](../../outputs/v2/frozen-resolution.csv) uses the two baseline markers, each exponent, both cutoffs, the centre and endpoints in m, and lags 0.5, 1 and 2. The 216 rows give the physical resilience, both cutoff ratios and rate ratios to lag one at the same m, gamma and cutoff. At fixed z the physical resilience moves inversely with lag. At fixed resilience z moves proportionally with lag. The physical cutoff remains constant in each sweep. A central log difference with half-width 0.001 measures the crossover contribution to the fixed-resilience zero-cutoff elasticity. This derivative is local; the ratio column measures the actual finite change.

| Doubling lag at gamma 0.55, z initially 10 | Fixed z | Fixed physical resilience |
|---|---:|---:|
| Zero-cutoff rate ratio | 0.68302 | 0.51375 |
| Finite-cutoff rate ratio, cutoff 0.001 | 0.80502 | 0.52185 |
| Finite-cutoff rate ratio, cutoff 0.08 | 3.09388 | 0.57400 |

The illustrative variance separates into an activity factor in maturity and a state factor. At one resolution the amplitude contains the ratio of effective forcing to squared liquidity slope. A simultaneous rescaling of liquidity by c and forcing by c² gives an identical surface. One-channel profiles show sensitivity under controlled restrictions and do not separately identify empirical parameters.

## Replay and checks

Run `python scripts/run_frozen_accuracy.py` with the response requirements, or `python scripts/run_all_v2.py` for all figures, tables, tests and supplements. The new calculation reads the existing profile and parameter-range configuration. It leaves the historical calculations at their released defaults.

The [36 validation rows](../../outputs/v2/frozen-accuracy-checks.csv) pair the Bessel autocorrelation integral at 18 exponent–lag pairs with time-domain finite-cutoff evaluations at both cutoffs. They cover the baseline centre and both sampled z extremes in each regime. Doubling the spectral rate quadrature order to 128 and tightening the tolerance to 1e−10 checks the finite-cutoff calculation. The maximum relative discrepancies were 1.71e−10 or less for the zero-cutoff time–frequency comparison and 1.12e−11 or less for both finite-cutoff comparisons. The runner enforces 1e−6 at every validation point. The [resolution regression test](../../tests/test_frozen_accuracy.py) checks both experimental controls at doubled lag.

G01 is ready for acceptance. The nonlinear estimator study and the additional in-window surface remain separate proposed gates.

### Clean-extraction replay

The tested [G01 scientific commit](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/20fc529850213c25bb747054dbf5402dc3f3c1a9) has tree `ec42c0ab5d467fca8b078f17beb5481201c45df0`. A fresh extraction of its 290-file tree completed the full runner with exit status zero on Linux with Python 3.12.16 and the v2 response requirements. All 35 scientific tests passed. The 42 historical diagnostics and 19 sensitivity checks verified.

The 1,932 accuracy rows, 216 resolution rows and 36 independent-check rows regenerated byte for byte. Of 36 extension CSVs, 35 were byte-identical. The largest difference in the remaining feedback-time table was 1.12e−16 or less. Five historical sensitivity-summary cells differed by at most 4.45e−16. The 34 compared PDFs matched in text and rendered pixels at 72 dpi, including the 40-page baseline supplement and the two-page G01 addendum. Of 29 PNGs, 28 matched in decoded pixels. The historical low-z resilience-only raster retained the previously documented 428-pixel difference, with at most 2/255 per channel.
