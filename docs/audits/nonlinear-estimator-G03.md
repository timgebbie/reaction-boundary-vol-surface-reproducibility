# G03 · Finite-trajectory centering of nonlinear root increments

## What the three estimators measure

For a fixed lag let $d_{ij}$ be the interpolated increment of path $i$ at integer origin $j$. The estimand is the variance over independent forcing paths and a uniformly sampled admissible origin. Write $a_i=\overline{d_i}$, $b_i=\overline{d_i^2}$ and $R$ for the number of paths. The historical estimate averages $b_i-a_i^2$. The symmetry-based estimate averages $b_i$. The independent-mean estimate is

$$
\widehat V=\frac1R\sum_i b_i-
\frac{1}{R(R-1)}\sum_{i\ne k}a_i a_k.
$$

Independent identically distributed paths give $E[\widehat V]=E[b_i]-E[a_i]^2$, even with overlapping origins. The historical estimator loses $\operatorname{Var}(a_i)$ in expectation. On a particular sample the independent-mean and historical estimates differ by the sample variance of the path means. The uncentered estimate assumes a zero population mean, as suggested by sign symmetry of the forcing and reflection of the field. The independent-mean calculation also accommodates a common drift. A variation of the population mean across origins contributes to this pooled-origin target. The early and late windows provide a check on time homogeneity.

For the phase and residual shape, the same three calculations use signed products. Every fitted lag and offset satisfies $V_y=V_q+V_\xi+2C_{q\xi}$ to relative tolerance $10^{-10}$. The exponent is the nine-point least-squares slope of $\log V_y$ against $\log\Delta$ over $[\Delta/\sqrt2,\sqrt2\Delta]$ at each of the 17 historical central lags from 32 to 320.

## Controlled linear calculation

For stationary increments with covariance $K_h$ and $m$ admissible origins, the lost variance is $[m K_0+2\sum_{h=1}^{m-1}(m-h)K_h]/m^2$. Unit Brownian motion gives $K_h=(\Delta-h)_+$ at integer lag. Fractional lags use the autocovariance of the actual interpolating weights. For the aligned linear phase, each Fourier mode carries the exact interpolated increment multiplier and the squared gain of the finite-origin averaging filter. These are discrete, finite-period targets for the historical observation design. The linear phase is stationary on the periodic forcing grid. The nonlinear field starts from its prescribed initial profile.

| Control (1,025 observations) | Exact variance lost at lag 32 | At lag 320 |
|---|---:|---:|
| Brownian | 3.19% | 38.52% |
| Aligned linear, γ = 0.4, floor 10⁻⁷ | 2.47% | 33.44% |
| Aligned linear, γ = 0.6, floor 10⁻⁷ | 2.28% | 32.79% |
| Aligned linear, γ = 0.4, floor 0.02 | 8.21% | 49.05% |
| Aligned linear, γ = 0.6, floor 0.02 | 5.24% | 43.57% |

With 256 independent paths per control, all 255 variance estimates and all 255 fitted exponents agree with their exact counterparts within the respective 99% Bonferroni-adjusted Monte Carlo bands. Each family covers five controls, three estimators and 17 lags. The differences among the controls rule out a universal Brownian percentage correction. [Variance controls](../../outputs/v2/centering-linear-controls.csv) · [Local-slope controls](../../outputs/v2/centering-linear-slopes.csv)

## Nonlinear design and uncertainty

The Eulerian field, feedback, unique descending zero, phase measurement and input law are those of the historical joint refinement. The two forcing exponents use 12 independent seeds each. All four structural cases and all three time steps reuse the same seeds within each exponent. This gives 288 field evolutions from 24 independent drivers. The spatial step is 0.05, half-width 18, rate grid 64 nodes and input interval 0.25. The field runs to operational time 2304. After burn-in to 256, the early and late blocks each span 1024 units and meet at time 1280. The long block spans 2048. Increments never wrap. The FFT input period remains 4096 with DC and Nyquist removed.

The finest step is 1/32. Prefixes of 4, 8 and 12 paths isolate sample-count sensitivity on the early and long blocks. The early four-path historical estimator also reproduces all 136 joint-grid lag rows for the variance components and local slopes. The paired time refinements hold paths, spatial resolution and observations fixed. Each uncertainty estimate deletes a whole independent path. Half-widths use the path jackknife and a Student multiplier with Bonferroni adjustment across 17 lags within one case, design and estimator. They are approximate at these sample sizes. Comparison bands delete the same path from both fits. Overlapping increments, cases and repeated grids supply no extra independent replication.

## Measured root at the finest time step

All 288 evolutions retained a valid unique root and phase. The table gives point-estimate ranges over the 17 centres on the long block with 12 paths. The last two columns give the percentage of independently centered $V_y$ removed by within-path centering at lag 320 in each sample. They measure paired differences on those trajectories.

| γ | Profile | Historical estimator, long | Independent mean, long | Removed, early | Removed, long |
|---|---|---:|---:|---:|---:|
| 0.4 | aligned | 0.736–0.994 | 0.923–1.000 | 28.0% | 7.5% |
| 0.4 | narrow | 0.737–0.998 | 0.925–1.004 | 28.1% | 7.6% |
| 0.4 | broad | 0.734–0.991 | 0.921–0.997 | 27.9% | 7.5% |
| 0.4 | raised floor | 1.163–1.316 | 1.256–1.394 | 57.4% | 15.4% |
| 0.6 | aligned | 0.821–1.004 | 0.994–1.061 | 14.9% | 13.6% |
| 0.6 | narrow | 0.823–1.008 | 0.996–1.063 | 14.9% | 13.6% |
| 0.6 | broad | 0.819–1.000 | 0.992–1.058 | 14.8% | 13.6% |
| 0.6 | raised floor | 1.096–1.222 | 1.179–1.335 | 25.6% | 19.1% |

On the *original* four paths and original 1,024-unit block, within-path centering removes 28.89–32.58% of the independently centered lag-320 variance for the six low-floor cases, and 49.68% or 67.19% for the two raised-floor cases. Changing only the estimator raises the minimum aligned slope from 0.168 to 0.582 at γ = 0.4 and from 0.227 to 0.745 at γ = 0.6. Those original samples still give aligned point slopes below 0.9. The longer, larger sample supplies distinct evidence.

All six low-floor cases have independently centered point slopes in the historical 0.9–1.1 band throughout the decade. The within-path estimates in these same runs dip below 0.9. The aligned case's maximum-to-minimum variance-rate ratio is 1.114 for γ = 0.4 and 1.054 for γ = 0.6. Both raised-floor controls give point slopes above 1.1 throughout, with rate ratios of 2.145 and 1.850. Only the γ = 0.4 raised-floor control has adjusted slope intervals entirely above 1.1, at lags 36.95 and 42.67. None of the eight cases has all 17 intervals contained in the band. No paired slope-change interval on the long block excludes zero under the same within-case adjustment. The exact downward loss in the variance has a firmer basis than a significance claim for the change in its logarithmic derivative.

### Precision and numerical sensitivity

- **Centering assumption.** On the long aligned runs, replacing the independent mean correction with a known zero mean changes a local slope by at most 0.065 (γ = 0.4) or 0.0051 (γ = 0.6). The corrected slopes and rates for all three estimators are tabulated.
- **Horizon and sample.** The largest early-to-late point-slope change across the cases is 0.388 for the independently centered estimator. Comparing nested sets of four or eight paths against the 12-path long block gives maximum changes of 0.283 and 0.166. The longest-lag information remains particularly sparse. The post-burn-in record spans only 6.4 central lag-320 intervals.
- **Time step.** With the 12 paths, long window and independent mean correction fixed, the largest point-slope changes across all cases are 0.0075 from 1/8 to 1/16 and 0.0038 from 1/16 to 1/32 (rounded). The largest root-variance changes are 4.06% and 2.04%, relative to the preceding grid. Successive changes shrink at the tested steps. The time-step study holds the mesh, walls, forcing bandwidth and rate discretisation fixed.
- **Inference.** The six low-floor cases support a candidate intermediate regime for this parameterisation. More independent paths and independent longer driver records would be needed to resolve full-decade uncertainty or test horizon stability. The positive-floor controls discriminate numerically between the regimes at the point-estimate level. Their finite-window slopes alone cannot identify an asymptotic exponent.

### Relation to the paper and release decision

The v3.0.5 manuscript derives a finite-resolution operational second cumulant. Its conditional collective balance $2b+\gamma=1$ concerns a prescribed response and spectral window. The manuscript explicitly leaves nonlinear diffusion and independent selection of $b$ open. G03 measures increments of the simulated moving zero under two imposed matched-balance exponents and a raised-floor control. The result refines the interpretation of the earlier short-record slopes. It supplies no inference about an infinitesimal generator, a calendar-time projection, or a pricing law.

The centering criticism is **confirmed** for the historical finite-record estimator. The full-decade nonlinear scaling claim is **unresolved**. The paired nonlinear study, exact controls and their replay constitute a substantive computational extension. This evidence supports a minor release. The choice between bundling with G01–G02 and a separate v2.3.0 milestone belongs to the release assessment.

## Replay

Run the following from the repository root using the response dependencies. The field audit checks the released joint-grid values before writing the new tables. The complete replay also regenerates those historical inputs.

~~~bash
OPENBLAS_NUM_THREADS=1 python -W error scripts/check_increment_centering.py
OPENBLAS_NUM_THREADS=1 python -W error scripts/run_nonlinear_estimator_audit.py
~~~

[All 3,672 estimator rows](../../outputs/v2/nonlinear-estimator-audit.csv) · [544 paired time-step and horizon comparisons](../../outputs/v2/nonlinear-estimator-sensitivity.csv) · [Historical joint-grid data](../../outputs/v2/matched-field-variance.csv)

### Independent replay receipt

The complete runner exited successfully from a fresh extraction of the 301-file G03 source archive. Its SHA-256 was `046ef122bb35efc2bff1ef679d1f6c89988e23723f5987e1039a00300e0fefb4`. All code, tests and scientific inputs in that archive match the [scientific commit](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/37f1088e16e35afbe43aea0be681991a8567ec64) byte for byte. That commit also contains the four generated G03 tables and updated documentation. The tables were absent from the replay input and all four regenerated byte for byte.

All 39 scientific tests, 42 historical diagnostics and 19 sensitivity checks passed. All 35 compared PDFs matched in extracted text and 72-dpi rendered pixels. Two historical CSVs differed in floating-point values by at most 4.45 × 10⁻¹⁶. One historical low-resilience PNG differed in 428 pixels by at most two colour levels, as in G02. These checks cover the gate implementation. G05 retains the clean extracted **release** archive test after the documentation and release files are final.
