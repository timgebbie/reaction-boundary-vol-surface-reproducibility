# Reaction-boundary volatility surface reproducibility bundle

**v2.2.0 release tree** · Finite-resolution accuracy, collective scaling and nonlinear estimator audit · [Release notes](RELEASE-NOTES-v2.2.0.md)

Supplementary code and materials for:

> Chris Angstmann and Tim Gebbie, **“Reaction-boundary variance and adjoint-consistent local-volatility projection,”** [arXiv:2607.05011v4](https://arxiv.org/abs/2607.05011v4).

The post-release audit uses the [v3.0.5 manuscript provenance and figure inventory](figure-table-manifest.md#manuscript-provenance). The consolidated mathematical and computational supplement follows the frozen-boundary calculation through the translating zero, its response to liquidity reassessment and the variance of its increments. Section 16 tests the operational-scale regime map and conditional price memory. Appendix C brings together the frozen-branch errors, the two-lag common-input surface and the paired nonlinear estimator study. Section 8 and Appendix B connect the effective second cumulant to the three volatility surfaces and the lag–rate-floor diagnostic.

> [Current computational supplement (v2.2.0, PDF)](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.2.0.pdf)

The principal observable is the finite-resolution second cumulant of the reaction boundary in operational time. The structural surfaces multiply a prescribed activity by an operational variance rate and display its square root. Interpreting that quantity as a local pricing volatility requires a state-conditioned law under the pricing measure and a clock projection consistent with the forward and backward equations.

## Key figure: the operational-scale regime map

[![Three-panel regime map showing the response exponent, moving-zero variance slope and residual price memory](figures/v2/scale-window.png)](figures/v2/scale-window.pdf)

**Figure. The intermediate response window of the aligned translating boundary.** Panel A shows the displacement-response exponent $`\beta_{\mathrm{eff}}`$ against operational lag $`z=\nu\Delta`$ and the slowest reassessment rate $`r_{\min}/\nu`$. The diagonal $`r_{\min}\Delta=1`$ marks one relaxation time of the slowest mode. Panel B tests the response against an independent measurement of the moving zero. Across lags 32–320, the variance-slope envelope is 0.937–1.073 at the reference rate floor and rises to 1.285–1.584 when the slowest relaxation enters the window. Panel C measures the dependence between earlier and later prices after conditioning on the present price, at equal operational-time separations. The reference case combines approximately linear variance growth with little residual price memory on the tested scales. A Markov description of the nonlinear zero remains open. [Supplement §§16.1–16.2](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L1489) · [Vector figure](figures/v2/scale-window.pdf)

## Frozen-response accuracy on main

The G01 comparison measures the accuracy of the low- and high-$z$ branches over the historical structural profiles. At the centre of the high-$z$ profile ($z=10$), the leading branch exceeds the full zero-cutoff variance rate by 42.78%, 8.61% and 0.98% for $\gamma=0.30,0.55,0.80$. At $\gamma=0.55$, doubling the observation lag gives a zero-cutoff rate ratio of 0.6830 at fixed $z$ and 0.5138 at fixed physical resilience. Finite-cutoff comparisons use the regularised kernel and forcing covariance. [Scientific addendum](supplementary-materials/Frozen-response-accuracy-G01.pdf) · [Grid design, errors and replay](docs/audits/frozen-accuracy-G01.md)

## The physics

### 1. From the structural surfaces to the frozen variance (v1.0.0–v1.1.0)

The first calculation asks how liquidity slope, forcing intensity and resilience shape the projected surface. For the stationary frozen boundary let $`V_\Delta`$ be the variance of a log-price increment over an operational lag $`\Delta`$. The variance per unit operational time has the separated-scale form

```math
\frac{V_\Delta}{\Delta}\simeq
\frac{\mathcal A_{\mathrm{eff}}}{\mathcal L^2}\cdot\Delta^{-\gamma}
\mathcal F_\gamma(\nu\Delta).
```

The dimensionless lag $`z=\nu\Delta`$ compares the observation interval $`\Delta`$ with the liquidity replenishment time $`\nu^{-1}`$. On the ultraviolet (short-time) side of this crossover, $`\tau_0\ll\Delta\ll\nu^{-1}`$. The boundary responds to persistent signed order flow before liquidity has time to replenish, giving $`V_\Delta\propto\Delta^{1-\gamma}`$. Resilience therefore drops out of the leading variance law, and the microscopic cutoff $`\tau_0`$ sets the lower limit of this scaling window. On the infrared (long-time) side, $`z\gg1`$, replenishment limits the displacement of the frozen boundary. Its increment variance approaches twice the stationary level variance, so the variance per unit operational time falls as $`1/\Delta`$. This distinction motivates the proposed renormalisation-group calculation for the translating boundary: when fast liquidity-reassessment modes are integrated out, which memory terms must be retained to reproduce the root response at lower frequencies?

A state-conditioned local-pricing coefficient requires additional information even when the stationary variance is known. The accepted W01 calculation checks the finite-cutoff result in both time and frequency. [Supplement §3, including the finite-cutoff comparison](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L159)

When the deposition profile follows the observed zero, the auxiliary field admits translated profiles $`\Phi_{\ast}(x-q)`$. Their tangent $`\psi=-\Phi_{\ast}'`$ is a neutral mode. The transverse spectrum lies at or below $`-\nu`$. For initial data on this family and forcing aligned with $`\psi`$, the observed root is exactly $`y=q`$. A shape perturbation with zero spectral phase can still move the observed zero. This distinction determines which coordinate must be measured in later variance tests. [Supplement §10, translating profile and observed zero](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L706)

### 2. Order-flow persistence and the Bouchaud balance

For signed order flow with covariance proportional to $`h^{-\gamma}`$, the variance of the **accumulated order flow** grows as $`\Delta^{2-\gamma}`$. The flow is superdiffusive. The frozen boundary filters that same input through its diffusive liquidity field: its **price-increment variance** grows only as $`\Delta^{1-\gamma}`$ between the microscopic cutoff and the resilience time, and ultimately saturates. A translating boundary has a neutral mode on which displacement can accumulate. Delayed liquidity reassessment determines how much of the order-flow persistence survives in that mode.

Write $`H(s)`$ for the transfer from signed input to root **velocity**. The impulse response of the **root displacement** has transform $`\widehat G_{\mathrm{eff}}(s)=H(s)/s`$. The response slope and the balance to be tested are

```math
\beta_{\mathrm{eff}}(\Delta)=-\frac{d\log |G_{\mathrm{eff}}(\Delta)|}{d\log\Delta}
```

```math
B(\Delta)=2\beta_{\mathrm{eff}}(\Delta)+\gamma-1.
```

If the displacement response decays approximately as $`G_{\mathrm{eff}}(\Delta)\propto\Delta^{-\beta}`$ over a broad band, the corresponding velocity transfer scales as $`|H(i\omega)|\propto |\omega|^\beta`$. Multiplying the input spectrum by the squared transfer gives a velocity spectral exponent of $`2\beta+\gamma-1`$. The **Bouchaud relation** sets this exponent to zero. For the reference input $`\gamma=0.4`$, accumulated-flow variance has exponent 1.6 and frozen-boundary variance has exponent 0.6 in its separated short-lag window. The translating-root balance instead calls for $`\beta=0.30`$. Across operational lags 32–320, the measured response exponent is 0.2978–0.2987 and the independently measured root-variance slope spans 0.937–1.073. Raising the slow-rate floor breaks this balance. The principal figure shows where this finite-window result holds. [Bouchaud et al., arXiv:cond-mat/0307332](https://arxiv.org/abs/cond-mat/0307332) · [Supplement §16](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L1448)

v1.3.0 measures the causal transfer and the error from eliminating fast reassessment rates. v1.4.0 independently estimates the input exponent $`\gamma`$. v1.5.0 measures the aligned actual-root increment variance $`V_y(\Delta)`$, and a positive, approximately constant $`V_y(\Delta)/\Delta`$ on the same prespecified interval. Off-match rates, a finite slow-rate floor and non-aligned forcing test the limits of the construction. The feedback spectrum is prescribed in this construction. v1.6.0 measures the transverse contribution in a specified linearised field. The v1.7.0 calculation observes the nonlinear zero directly. Section 16 follows the same nonlinear paths under finer spatial and temporal resolution. The paths converge to the stated displacement tolerance, while each tested nonlinear case retains lags outside the variance-slope band. The EFT project takes up the kinetic origin of the reassessment spectrum. [Supplement §§11–16](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L780)

### 3. From response balance to the effective second cumulant

The balance exponent selects a candidate collective response. **Equation (37)** asks what variance rate a boundary increment inherits if the same primary signed flow drives both the frozen and collective responses. At fixed coefficients and operational lag $\Delta$, write $\widehat G_{\mathrm{EFT}}=\widehat G_f+\widehat G_c$. With the two-sided angular-frequency spectrum $S_m$, the second cumulant per unit operational lag is

$$
\Xi_{\mathrm{EFT}}(\Delta)
=\frac{V_{\mathrm{EFT}}(\Delta)}{\Delta}
=\frac{1}{2\pi\Delta}\int_{\mathbb R}
4\sin^2(\omega\Delta/2)
\left|\widehat G_f(i\omega)+\widehat G_c(i\omega)\right|^2
S_m(\omega) d\omega .
$$

The squared transfer contains the signed cross term $2\mathrm{Re}(\widehat G_f\overline{\widehat G_c})$. For the ideal reference at $\gamma=0.55$, $b=0.225$ and $z=100$, the frozen and collective contributions are 0.07330 and 0.12604. Their cross contribution of 0.03163 brings the full rate to 0.23097. [Supplement Eq. (37)](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L1892) · [Independent component calculation](scripts/check_effective_cumulant.py)

The operational diagnostic varies the slow reassessment-rate floor at fixed local coefficients. A sustained near-constant rate requires the measured slope $\partial\log V_{\mathrm{EFT}}/\partial\log\Delta$ to stay near one across a lag interval. Inferring a state-conditioned pricing coefficient still requires a clock and a pricing-measure projection. [Measured intervals](outputs/v2/effective-cumulant-windows.csv)

[![Figure 4. Square heat map (a) and labelled contours (b) of the effective second-cumulant rate on common axes](figures/v2/effective-cumulant-heatmap.png)](figures/v2/effective-cumulant-heatmap.pdf)

**Figure 4. Response-balance diagnostic, $\Xi_{\mathrm{EFT}}/\Xi_*$.** Panel (a) shows the full common-input variance rate relative to the ideal balanced rate of 0.16. Panel (b) traces contours of that same ratio on identical axes. Each white segment in (a) marks consecutive lag intervals with variance slope between 0.9 and 1.1 for at least one decade at that positive floor. At $r=10^{-6}$ the qualifying interval extends from $z=501$ to approximately 200,000. By $r=5.62\times10^{-5}$ no sampled decade qualifies. [Original 3D surface and contours](figures/v2/effective-second-cumulant.pdf) · [Python](scripts/run_effective_cumulant_surface.py) · [Grid values](outputs/v2/effective-cumulant-surface.csv) · [Zero-floor reference](outputs/v2/effective-cumulant-ideal.csv)

**Reading Figure 4.** In Eq. (37), $\Xi_{\mathrm{EFT}}=V_{\mathrm{EFT}}(\Delta)/\Delta$ is the second cumulant (increment variance) per unit operational lag for the full candidate response. The subscript “eff” on $G_{\mathrm{eff}}$ denotes the collective translation response dressed by liquidity reassessment ($G_c$ in the README). The same signed flow drives $G_f$ and $G_c$, giving $\Xi_{\mathrm{EFT}}=\Xi_f+\Xi_c+\Xi_{\mathrm{cross}}$, including the signed cross term. Figure 1 uses the high-$z$ approximation to the **frozen** contribution $\Xi_f$ before clock projection and the square root. At fixed resilience and large lag, $z=\nu_u\Delta\gg1$, the stationary frozen increment variance saturates, so $\Xi_f$ decays as $1/\Delta$. The star denotes the **ideal balanced collective rate** at zero reassessment-rate floor: $\Xi_*=\lim_{\Delta\to\infty}\Xi_c(\Delta)=(1.2/3)^2=0.16$ in the figure’s dimensionless units and unit input spectral amplitude. Every cell uses this same denominator. A ratio of one gives equality with the reference at that lag; the white segments test persistence across lags.

### 4. What this means for the local-volatility surface

The near-constant ratio $`V_y(\Delta)/\Delta`$ gives an operational variance scale for the aligned moving zero over the measured decade. The two frozen surfaces below ask a different, complementary question: how does a prescribed variation in liquidity, forcing and resilience across log-moneyness shape volatility at each maturity? A local-volatility surface derived from the moving zero would require its **state-conditioned** operational coefficient under the pricing measure and a clock that maps it to calendar time. Through v2.0.0 the reproducible results are the structural surfaces and the finite-window variance measurement. Deriving their connection dynamically, establishing a general diffusion law and testing whether price alone is a sufficient Markov state belong to the subsequent EFT project. [Pricing projection (§6.1)](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L363) · [Finite-window interpretation (§17)](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L1736)

## Figures 1–3. Volatility over log-moneyness and maturity

![Combined structural high-z surface and contour pair](figures/v2/structural/readme-combined-structural-high-z-pair-v1.png)

**Figure 1. High-<i>z</i> structural volatility, $\sigma_{\mathrm{loc}}^{\mathrm{high}}(m,T)$.** Panel A gives the boxed surface view of the projected local volatility $`\sigma_{\mathrm{loc}}`$ over log-moneyness $`m=\ln(x/x_0)`$ and maturity $`T`$. Panel B gives the corresponding black-line contour projection of the same surface. Both views show the skew generated by the prescribed liquidity and resilience profiles. The high-<i>z</i> case emphasises the response-sensitive regime in which liquidity, resilience, and the structural response profile combine to produce a persistent skew-like surface over maturity. The underlying rate uses the stationary unconditional frozen increment variance. In the saturated Gaussian tangent model the variance conditional on the current level is half the unconditional plateau. The contour view is included because it is easier to compare shape, monotonicity, and curvature across regimes without the visual distortion of a 3D perspective plot.

![Combined structural low-z surface and contour pair](figures/v2/structural/readme-combined-structural-low-z-pair-v1.png)

**Figure 2. Low-<i>z</i> structural volatility, $\sigma_{\mathrm{loc}}^{\mathrm{low}}(m,T)$.** Panel A shows the surface on the same log-moneyness and maturity grid as the high-<i>z</i> pair above. Panel B shows its contours. At fixed forcing exponent the leading low-<i>z</i> response is independent of resilience, so liquidity and downside forcing account for the state dependence. The high-<i>z</i> branch adds a resilience-dependent tilt. All six structural surfaces use the same log-moneyness and maturity bounds, height limits and colour scale (0.4–1.6 in projected local volatility).

Both pairs show the **frozen** boundary at a prescribed operational resolution. The [principal regime map](#key-figure-the-operational-scale-regime-map) uses the same dimensionless lag to ask when slow reassessment allows the **translating** zero to sustain approximately linear variance growth. [Supplement §8.3, comparison of the two surfaces](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L565) · [Supplement §16, moving-zero regime map](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L1448) · [Profile definitions](config/profile-definitions-v1.json) · [Sensitivity summary](outputs/stage09-sensitivity-summary-v1.csv) · [Figure provenance](figure-table-manifest.md)

[![Figure 3. Candidate EFT volatility on the shared axes](figures/v2/structural/readme-combined-structural-eft-pair-v1.png)](figures/v2/structural/mpl-surface3d-combined-structural-eft-v3.pdf)

**Figure 3. Candidate EFT volatility, $\sigma_{\mathrm{EFT}}^{\mathrm{cand}}(m,T)$.** The height is $\sqrt{U'(T) \Xi_{\mathrm{EFT}}}$, the square root of the product of the activity rate and the full operational increment variance rate. Figure 3 uses the combined high-<i>z</i> state profile from Figure 1 and fixes the dimensionless slow-rate floor at $r=10^{-6}$. All three volatility surfaces use the same axes, volatility units and colour limits. At these states the local operational lag-variance exponent is 0.183–0.229. At the centre the frozen, collective and signed cross terms supply 70.89%, 11.19% and 17.92% of the full variance rate. [Python](scripts/render_shared_structural_surfaces.py) · [Plotted values](outputs/v2/eft-projected-volatility.csv)

**Same book at a longer observation lag.** At lag 100 the collective channel supplies 88.85–93.26% of the rate and the local full variance exponent is 0.931–0.970. At fixed dimensionless feedback, mobility and floor, resilience sensitivity turns positive across this window. Holding their physical values fixed gives a small negative elasticity. The paired comparison uses a common 0.2–1.6 volatility axis so that both lags are visible. [Two-lag figure](figures/v2/structural/eft-lag-comparison.pdf) · [G02 supplement and controls](docs/audits/effective-surface-G02.md)

## Scientific evidence on main

The v2.1.0 supplement compares three volatility surfaces on common axes. Figure 4 tests how long the underlying common-input variance rate stays approximately constant at positive reassessment-rate floors. The v2.0.1 portability patch supplies the pinned numerical environment and complete replay command.

The nonlinear moving-zero audit reproduced the historical four-path calculation and compared three centering methods on matched trajectories. With 12 paths and 2,048 post-burn-in time units, all six low-floor cases give point slopes of 0.921–1.063 across lags 32–320 after independent-path centering. The uncertainty intervals leave full-decade nonlinear scaling unresolved. The two raised-floor controls give point slopes of 1.179–1.394. [G03 methods, uncertainty and paired refinements](docs/audits/nonlinear-estimator-G03.md)

**Evidence inventory**

| Version | Calculation | Finding | Evidence |
|---|---|---|---|
| **v2.1.0** | Effective response and common-input second cumulant | At $r=10^{-6}$, the near-unit variance slope persists from $z=501$ to about 200,000. | [Component checks](docs/audits/effective-kernel-v2.1.0.md) · [Measured windows](outputs/v2/effective-cumulant-windows.csv) |
| v2.0.1 | Finite-cutoff portability | Pinned environment and direct continuity and positivity checks across $q=1$. | [Regression tests](tests/test_frozen_response.py) · [Replay entry point](scripts/run_all_v2.py) |
| v2.0.0 | Accepted scope and consolidated companion | The frozen surfaces, aligned translating-root variance and nonlinear controls reproduce on the operational clock. | [Supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.pdf) · [Release notes](RELEASE-NOTES-v2.0.0.md) |
| v2.0.0-rc.1 | End-to-end reproduction | 28 of 29 extension tables agree byte for byte. The largest absolute difference in the remaining table is 1.12 × 10⁻¹⁶ or less. | [Replay](docs/audits/release-candidate-v2.0.0-rc.1.md) · [Supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0-rc.1.pdf) |
| v1.9.0 | Combined surface comparison and Bouchaud balance | Shared activity cancels in the ratio of the two frozen surfaces. The translating-root balance uses an independent variance measurement. | [Surface ratio](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex#L561) · [Response and variance](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex#L1353) |
| v1.8.0 | Operational scale and price memory | All 32 paths met the refined displacement tolerance. Each nonlinear case still has lags outside the diffusion-slope band. | [Scale map](figures/v2/scale-window.pdf) · [Supplement §16](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex#L1353) |
| v1.7.0 | Nonlinear moving zero | All 192 trajectories kept a unique zero. Only 20 of 32 baseline paths met the displacement tolerance. | [Supplement §15](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex#L1199) · [Resolution](outputs/v2/nonlinear-field-audit.csv) |
| v1.6.0 | Phase and shape | Reversing forcing placement reverses the covariance sign. No projected case met both scaling criteria. | [Supplement §14](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex#L1083) · [Lag results](outputs/v2/phase-shape-window.csv) |
| v1.5.0 | Aligned moving zero | Both matched cases passed the variance test across the decade. All four primary offset tests remained inconclusive. | [Supplement §13](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex#L917) · [Lag results](outputs/v2/root-variance-window.csv) |
| v1.4.0 | Forcing and response | Both prescribed matches passed at all 17 lags. One of four primary offsets separated across the window. | [Supplement §12](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex#L791) · [Measurements](outputs/v2/balance-window.csv) |
| v1.3.0 | Reassessment and memory | The aligned response agrees with independent pole inversion to within 4.02 × 10⁻⁹ on the tested lags. | [Supplement §11](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex#L685) · [Fast-rate error](outputs/v2/feedback-shell.csv) |
| v1.2.0 | Translating front | Translation has a neutral mode. Transverse modes have a resilience gap and can displace the measured zero. | [Supplement §10](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex#L611) · [Spectrum](figures/v2/translation-modes.svg) |
| v1.1.0 | Frozen boundary | Time and frequency calculations agree to within 3.84 × 10⁻¹¹ in relative variance across 48 cases. | [Variance checks](outputs/v2/frozen-variance-checks.csv) · [Crossover](figures/v2/response-crossover.svg) |
| v1.0.1 | Historical replay | All 42 diagnostics and 19 sensitivity checks passed. The audit identifies differences between the staged archive and tagged source. | [Preservation audit](docs/audits/baseline-v1.0.0.md) |
| v1.0.0 | Published structural surfaces | Three liquidity and resilience profiles generate low- and high-<i>z</i> surface and contour pairs. | [Figures](figures) · [Published release](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/releases/tag/v1.0.0) |

### Theoretical antecedents

| Source | Result used here |
|---|---|
| [Angstmann and Gebbie, arXiv:2607.05011v4](https://arxiv.org/abs/2607.05011v4) | Frozen-boundary variance and local-volatility projection, Eqs. (21) and (47). Appendix D specifies the Gaussian tangent-state conditioning. |
| [Supplement §§10–11](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L706) | Translation of the observed zero, its neutral mode and the causal response induced by liquidity reassessment. |
| [Supplement §§12–14](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L886) | Response balance, independent measurement of aligned-root variance and signed covariance between phase and shape. |
| [Supplement §§15–16](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L1294) | Nonlinear root dynamics, the operational-scale regime map and conditional price memory. |

## Future situation: possible extensions

![Operational flow from persistent forcing to the frozen response, collective translation and conditional calendar-time projection](figures/operational-eft-flow.png)

The frozen branches describe one Abel response. The collective branch adds a
neutral translation and prescribed reassessment spectrum. Appendices A and B
derive its ideal balance and calculate the signed cross contribution for a
candidate common-input kernel. [Supplement kernel figure in colour](figures/effective-kernel-comparison-colour.pdf) · [Companion kernel figure in monochrome](figures/effective-kernel-comparison.pdf) · [Appendix figure code](scripts/reproduce_kernel_figure.py) · [Calculation and replay checks](docs/audits/effective-kernel-v2.1.0.md)

### Beyond v2.0.0: an effective field theory from bid and ask liquidity

The EFT project asks whether the underlying liquidity dynamics select a general diffusion law, whether a price-only Markov state suffices, and how a state-conditioned local-volatility surface follows under a pricing measure and activity clock. The aligned finite-window result and its nonlinear controls supply the benchmarks.

Can the separately evolving bid and ask densities, with depletion and delayed, displaced replenishment, supply the kinetics for an effective theory of the moving boundary? A first comparison would extract the zero of the simulated signed imbalance wherever it is unique and simple, and measure its displacement alongside the threshold-quote log midpoint and quoted spread on the same operational clock. The difference between the root and the midpoint would itself be an observable. Matched perturbations of replenishment placement or delay could then test whether a single boundary coordinate predicts the measured response, or whether spread or pending replenishment must remain explicit slow variables. A further question is whether the measured relaxation spectrum accounts for the feedback law currently prescribed in the auxiliary model. [Two-field spread paper](https://arxiv.org/abs/2610.07985) · [Simulated density paths, quotes and controls](https://github.com/timgebbie/two-field-spread-reproducibility)

### Other possible extensions

- **Can observed order flow explain the imposed liquidity, resilience and forcing profiles?** The six structural surfaces use declared synthetic profiles. The [sensitivity summary](outputs/stage09-sensitivity-summary-v1.csv) shows how the surface changes when these inputs vary. Estimate the profiles from book and order-flow data. Test their predictive content on held-out observations.
- **Are the low- and high-<i>z</i> regimes observable in market data?** W01 resolves the frozen-response crossover in $`z=\nu\Delta`$ under controlled parameters. Estimate resilience and the observation scale on a common operational clock and test whether the two regimes can be distinguished statistically.
- **How do persistent order flow and replenishment affect the moving root?** W01 establishes the frozen variance. W02 separates translation and shape, and tests the aligned root. W03–W04 establish the response of the aligned construction to prescribed feedback. W05 tests the input and response slopes independently. W06 measures the moving-zero variance. W07–W09 address the covariance of phase and shape and the placement of forcing. A kinetic derivation from bid and ask liquidity remains the separate question above.
- **Can the structural surface be compared quantitatively with option-implied local volatility?** The existing plots illustrate surface shape. The stationary high-<i>z</i> coefficient has an unconditional interpretation. Specify the pricing measure and state conditioning, map state and maturity coordinates, and quantify the effect of no-arbitrage projection or regularisation before making a calibration claim.
- **How sensitive are the conclusions to the response law?** The historical workflow already includes 19 sensitivity checks. W09 addresses alternative rate spectra, finite rate floors, and forcing alignment. Broader empirical kernel and profile comparisons remain open.

The complete replay uses the pinned Python environment and external graphics tools listed below.

## Scientific boundary

The code simulates projected structural volatility surfaces from the reaction-boundary variance construction. It does not estimate a calibrated Dupire local-volatility surface from market option data. The local-volatility comparison in the supplement is qualitative and phenomenological.

The high-<i>z</i> figures illustrate the unconditional stationary variance response. A pricing coefficient requires a state-conditioned law under the pricing measure. The companion derives the backward and forward operators using a density per unit log price and gives their boundary term. [Supplement §6.1](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L363)

## Repository structure

```text
VERSION_POLICY.md        Checkpoint acceptance, tags and major releases
tests/                   Claim-bearing numerical checks for the extension
docs/audits/             Baseline replay and checkpoint evidence
outputs/v2/              Supplement extension data, including pre-v2.0.0 work
figures/v2/              Supplement extension figures
config/                  Parameter ranges and profile definitions
functions/               Reusable numerical helpers
scripts/                 Full v2 replay, historical v1 route and individual calculations
data/                    Data instructions; no empirical data are required
figures/                 Preferred generated v3 figure outputs and README figure
tables/                  Generated CSV and LaTeX tables
diagnostics/             Diagnostic and sensitivity-check reports
outputs/                 Sensitivity summary outputs
captions/                Standalone caption drafts for generated figures
supplementary-materials/ Supplementary-materials TeX and PDF
provenance/              Stage notes, audits, registers, source freeze, legacy scripts
```

## Installation

The historical Windows author run used Python 3.13.9. The November replay and v1.1.0–v1.8.0 calculations used Linux, Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.11.0. The v2 replay pins the Python packages in the requirements files.

### Obtain the scientific source

```bash
git clone https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility.git
cd reaction-boundary-vol-surface-reproducibility
# Current audit and computational supplement.
git switch main
```

A source ZIP can be extracted and used directly. To replay the historical baseline in a Git clone, select `git switch --detach v2.1.0` before running the same entry point.

The scientific source used for the historical v2.0.0 replay is pinned at [`a3c4eab`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/a3c4eab3290c4de4ea36e0eb7476bc0aa8d6ce4e). Its accepted companion is pinned at [`8aee853`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/tree/8aee853482fced712fbe543a2093f2449e4ad603). For the v2.0.0 source and companion, use tag `v2.0.0` or the versioned release bundle. For the accepted v1.7.0 calculation, use commit `f83f8690c45505b5f73cbc9a2a707dc88d0faf32`. For the original published surfaces alone, use the same repository at tag `v1.0.0`.

### Install dependencies

From a fresh clone:

```bash
python -m venv .venv
```

Activate the environment.

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

Install the pinned Python dependencies for the full workflow. This file includes the historical figure requirements.

```bash
python -m pip install -r requirements-response.txt
```

The numerical replay uses NumPy, SciPy, Matplotlib and Pillow. ReportLab supports the archived renderers. For the full graphics and document build, install Inkscape, Poppler (`pdftoppm`) and a TeX distribution with `pdflatex`, `latexmk`, the standalone class, TikZ and PGFPlots. The December audit used Linux and Python 3.12.16. The historical Windows run covered the v1 route.

## Reproducing the accepted outputs

### Inputs and configuration

| Input | Source / location | Version or fingerprint | Access conditions |
|---|---|---|---|
| Structural profiles and parameter ranges | [Profiles](config/profile-definitions-v1.json) · [Ranges](config/parameter-ranges-v1.csv) | Released v1.0.0 Git tree | Public synthetic inputs. |
| Frozen-variance quadrature and parameter grid | [Calculation](functions/frozen_response.py) · [Experiment](scripts/run_frozen_response.py) | v1.1.0 source in the version table | Deterministic calculation. The grid and numerical tolerances are given in the audit. |

### Reproducing the active outputs

For the complete v2 route, run `python scripts/run_all_v2.py` after installing the response requirements. This reproduces the numerical tests, surfaces, appendix figures and supplement. The graphics stages use Inkscape, pdfLaTeX, latexmk and pdftoppm.

For the historical v1 figures and tables, run:

```bash
python scripts/run_all.py
```

or run the scripts explicitly:

```bash
python scripts/03_run_diagnostics.py
python scripts/01_make_tables.py
python scripts/05_generate_matplotlib_figures_v3.py
python scripts/06_run_sensitivity_checks.py
```

The historical route regenerates or checks the following outputs.

- tables in `tables/`;
- preferred v3 figures in `figures/`;
- diagnostics in `diagnostics/`;
- sensitivity summaries in `outputs/`;
- figure captions in `captions/`.

### Individual v2 calculations

The [full runner](scripts/run_all_v2.py) lists the stages in dependency order and sets the BLAS thread limits on all platforms. To repeat the accepted audit calculations individually using the tracked prerequisite tables, run the following from the repository root.

```bash
python -W error scripts/run_frozen_accuracy.py
python -W error scripts/run_effective_surface_audit.py
python -W error scripts/check_increment_centering.py
python -W error scripts/run_nonlinear_estimator_audit.py
```

| Output | Location | Format | Acceptance criterion |
|---|---|---|---|
| Six structural surfaces and sensitivity summary | [Figures](figures) · [Summary](outputs/stage09-sensitivity-summary-v1.csv) | PNG, PDF, CSV | Baseline diagnostics and sensitivity checks, with rendering and rounding differences recorded. |
| Finite-cutoff coefficient | [Comparisons](outputs/v2/frozen-variance-checks.csv) | CSV | Relative discrepancy and refinement changes below $`10^{-6}`$ for each of 48 cases. |
| Crossover and its running slope | [Figure](figures/v2/response-crossover.svg) · [Data](outputs/v2/response-crossover.csv) | SVG, CSV | Low- and high-<i>z</i> checks against Eq. (22), using the tolerances in the [tests](tests/test_frozen_response.py). |
| Translating front | [Field and root tests](docs/audits/translating-front-v1.2.0.md) · [Root residuals](outputs/v2/aligned-root-checks.csv) | CSV, SVG | On the finest grid the aligned weak residual was $`3.16\times10^{-5}`$ and the displaced-forcing control gave 0.218. |
| Causal feedback | [Frequency](outputs/v2/feedback-frequency.csv) · [Time](outputs/v2/feedback-time.csv) · [Shell](outputs/v2/feedback-shell.csv) | CSV, SVG | At cutoff 2 the first-derivative memory has maximum relative transfer error 0.0002532 on the retained band. |
| Matched and offset response | [Window estimates](outputs/v2/balance-window.csv) | CSV | Two prescribed matches pass the response criterion. |
| Aligned moving zero | [Per-design variances](outputs/v2/root-variance-designs.csv) · [Joint lag table](outputs/v2/root-variance-window.csv) | CSV, SVG | Both matched root-variance intervals pass on the accepted common window. |
| Phase and shape | [Per-design comparisons](outputs/v2/phase-shape-designs.csv) · [Whole-window outcomes](outputs/v2/phase-shape-window.csv) | CSV, SVG | All 612 expected cross terms lie inside the corresponding design intervals. Two additive configurations meet both scaling criteria. |
| Nonlinear moving zero | [Fields, speeds and lag estimates](docs/audits/nonlinear-field-v1.7.0.md) | CSV, SVG | Five output CSVs and the figure reproduced byte for byte from clean source. |
| Operational-scale regime map and matched refinement | [Regime map](figures/v2/scale-window.pdf) · [Response grid](outputs/v2/response-surface.csv) · [Refinement](outputs/v2/matched-field-refinement.csv) | PNG, PDF, CSV | Six tables and both figure formats reproduced byte for byte in the recorded environment. |
| Effective cumulant and positive-floor window | [Direct and component rates](outputs/v2/effective-cumulant-surface.csv) · [Intervals](outputs/v2/effective-cumulant-windows.csv) | CSV, PNG, PDF | Direct and component integrals agree, and the plateau classification survives tail refinement. |
| Candidate volatility projection | [Projected grid](outputs/v2/eft-projected-volatility.csv) · [Shared-axis panels](figures/v2/structural) | CSV, PNG, PDF | Squared volatility divided by activity recovers the operational rate on the plotted grid. |

### Repeating the analysis in an already-used tree

The same commands regenerate the derived files in place. Use the reference checkout above to compare against the accepted outputs. For an existing checkout, inspect local edits before rerunning the figure and table scripts.

## Verification status

| Check category | Command or evidence record | Result |
|---|---|---|
| Environment and dependencies | [Baseline replay](docs/audits/baseline-v1.0.0.md) · [Finite-cutoff run](docs/audits/frozen-response-v1.1.0.md) | Recorded on 22 November 2026. |
| Current audit on main | [G04 replay and provenance](docs/audits/reproducibility-G04.md) | 39 scientific tests, including the G01–G03 regressions. |
| v2.1.0 replay | [Full workflow](scripts/run_all_v2.py) · [Cumulant checks](docs/audits/effective-kernel-v2.1.0.md) | 34 scientific tests plus the historical diagnostics, sensitivity checks, effective-kernel quadratures, figure generation and supplement build. |
| v2.0.0-rc.1 replay | [Numerical and rendering comparisons](docs/audits/release-candidate-v2.0.0-rc.1.md) | 33 scientific tests, 42 baseline diagnostics and 19 sensitivity checks passed. All 33 companion pages matched in rendered pixels and extracted text. |
| Unit and scientific regression | v1.7.0 scientific suite | All 29 tests passed with warnings treated as errors, including checks of root interpolation, fractional lag increments and spectral normalisation. |
| Operational-scale regression | v1.8.0 scientific suite | All 33 tests passed with warnings treated as errors. |
| Source integrity | [Archived file and checksum reconciliation](docs/audits/baseline-v1.0.0.md) | Frozen TeX and BibTeX verified. The staged inventory differs from the Git tree. |
| Clean source reproduction | Independent checkout of the v1.5.0 source | The response and root-variance CSVs and SVGs reproduced byte-for-byte with single-threaded BLAS. Changing BLAS threading moved two earlier time-response columns by at most 1.12 × 10⁻¹⁶. All 61 historical checks passed. |
| Cross-platform evidence | [Original author and clean-clone report](TEST-REPORT-v1.0.md) | Windows evidence applies to the historical route. The extension was verified on Linux. |

### Execution gates passed

The reduced v1.0 bundle has passed two execution gates:

1. **Author local execution gate:** Windows, Python 3.13.9, `venv` under an Anaconda installation. The author confirmed successful completion of Stage 7 diagnostics, Stage 8 table generation, Matplotlib v3 figure generation, and Stage 9 sensitivity checks.
2. **Private GitHub clean-clone gate:** the private GitHub repository was cloned into a fresh directory, dependencies were installed into a fresh virtual environment, and `python scripts/run_all.py` completed successfully.

The expected final status line is:

```text
Active v1.0 reproducibility route completed successfully.
```

The original staged workspace recorded:

- Stage 7 diagnostics: 42 checks, 0 failures;
- Stage 9 sensitivity checks: 19 checks, 0 failures.

### Note on regenerated PDF figures

Running the figure-generation script may cause Git to mark generated PDF figures as modified even when the run has succeeded. This is expected: Matplotlib PDF output can differ byte-for-byte across local systems because of backend metadata, font embedding, or rendering details. The reproducibility claim is that the scripts regenerate the intended scientific figures, tables, diagnostics, and sensitivity checks; it is not a claim of byte-identical PDF files across all machines.

## Version-control and release policy

Development proceeds on `main`. Accepted checkpoints can receive immutable version tags. GitHub releases require a separately approved major scientific or reproducibility milestone. See the [version policy](VERSION_POLICY.md).

| Version | Repository status | Source and evidence |
|---|---|---|
| v2.2.0 | G01–G04 accepted. [G05 release materials](RELEASE-NOTES-v2.2.0.md). | [Accuracy](docs/audits/frozen-accuracy-G01.md) · [Common-input surface](docs/audits/effective-surface-G02.md) · [Nonlinear estimator](docs/audits/nonlinear-estimator-G03.md) · [Reproducibility](docs/audits/reproducibility-G04.md) |
| v2.1.0 | Immutable tag at [`deb1295`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/tree/v2.1.0) | [`65ecd56`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/65ecd56dbcbdd6419a1ae3f5e05a222008a164cf) (Figure 4) · [Scientific checks](docs/audits/effective-kernel-v2.1.0.md) |
| v2.0.1 | Portability patch on `main`; untagged | [`75d9567`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/75d95672dc518978774eb7ed2eb49b765bec3d6f) · [Finite-cutoff implementation](functions/frozen_response.py) |
| v2.0.0 | Immutable tag and published GitHub release | [GitHub release](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/releases/tag/v2.0.0) · [`a6ea1f7`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/a6ea1f7f8d7de88afea2ed06475fc4f634e25338) · [Release notes](RELEASE-NOTES-v2.0.0.md) |
| v2.0.0-rc.1 | Replay checkpoint preceding the milestone | [`4e7c1f3`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/4e7c1f3ca4c7ce49d566725de3437ef350fc7c3c) · [Replay record](docs/audits/release-candidate-v2.0.0-rc.1.md) |
| v1.0.1–v1.9.0 | Untagged preservation and scientific checkpoints | [Checkpoint evidence](#scientific-evidence-on-main) · [Versioned source map](reproducibility-manifest.md) |
| v1.0.0 | Tagged baseline and published software release | [`ee37d99`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/ee37d994b72b64395560de1126531bb259c1f794) · [GitHub release](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/releases/tag/v1.0.0) · [Software deposit](https://doi.org/10.25375/uct.32936867) |

The supplement, the paper revision and the deposited archive retain their own identifiers. [Hosted releases](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/releases)

## Release archive and provenance

| Record | Reference | Scope |
|---|---|---|
| Archived software | [ZivaHub deposit](https://doi.org/10.25375/uct.32936867), `ReactionBoundaryVolSurface-Reproducibility-v1.0-stage5.zip` | Staged v1 software deposit. |
| Released Git source | [v1.0.0](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/releases/tag/v1.0.0) · [Release notes](RELEASE-NOTES-v1.0.md) | Reduced public repository and historical supplement. |
| Inventory | [Staged checksums](FILE-MANIFEST-SHA256.csv) · [Workflow source map](reproducibility-manifest.md) | Of 132 staged entries, 98 match tagged Git bytes, six match with CRLF conversion, 27 differ and one file is absent. |
| Frozen-response extension | [v1.1.0 source](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/tree/33332cfd7ce707079e6bac288b739aa28d6837bd) | Accepted mainline computation. The v1 deposit describes the staged historical archive. |
| Translating-front extension | [`b65bf06`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/b65bf066e28466faa6781548a1f21e1b994e780c) | Accepted W02 source, including the integrated clean replay. |
| Causal liquidity reassessment | [`fcc1f40`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/fcc1f40cb7b401c2408f13a324ed06e0e97261ef) | Accepted transfer, time-response and shell-reduction source and consolidated supplement. |
| Independent response balance | [`1052471`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/10524718cda8aa53bc605a3f8bce49f79f99c03f) | Input path estimates, collective response, all controls and consolidated supplement. |
| Moving-zero variance | [`3ea466e`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/3ea466ecb17673b7d695efde696bab26a591479a) | Accepted common-window root variance, controls and consolidated supplement. |
| Signed phase–shape covariance | [`018d011`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/018d01162f09d2986c937c286297ec966d437bda) | Common-input and independent benchmarks, projected field and consolidated supplement. |
| Nonlinear moving boundary | [`f83f869`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/f83f8690c45505b5f73cbc9a2a707dc88d0faf32) | Accepted unique-root evidence, matched pathwise resolution, speed benchmark and consolidated supplement. |
| Operational scales and price memory | [`e9853ce`](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/e9853ce59321304ac3d9a40fd197387e573685be) | Accepted scale map, conditional history, matched refinement and six data tables. |
| Integrated response and structural surfaces | [Scientific source](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/a3c4eab3290c4de4ea36e0eb7476bc0aa8d6ce4e) | Accepted v1.9.0 derivations, implementation and figure provenance. |

## DOI, citation, and license

The v2.2.0 software citation is available in [CITATION.cff](CITATION.cff). ZivaHub records the historical v1.0.0 software deposit at

https://doi.org/10.25375/uct.32936867

Suggested citation for the historical deposit

Gebbie, Tim and Angstmann, Chris (2026). *Reaction-boundary volatility surface reproducibility code for arXiv:2607.05011*. University of Cape Town. Software. https://doi.org/10.25375/uct.32936867

| Item | Value |
|---|---|
| Associated paper | [arXiv:2607.05011v4](https://arxiv.org/abs/2607.05011v4) |
| Current companion v2.2.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.2.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.2.0.tex) |
| Tagged companion v2.1.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex) |
| Historical supplement v0.1 | [ReactionBoundaryVolSurface-Supplement-v0.1.pdf](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v0.1.pdf) |
| Translating-front supplement v1.2.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.2.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.2.0.tex) |
| Causal reassessment supplement v1.3.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.3.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.3.0.tex) |
| Response-balance supplement v1.4.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.4.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.4.0.tex) |
| Moving-zero supplement v1.5.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.5.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.5.0.tex) |
| Covariance supplement v1.6.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.6.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.6.0.tex) |
| Final companion v2.0.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex) |
| Candidate companion v2.0.0-rc.1 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0-rc.1.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0-rc.1.tex) |
| Accepted companion v1.9.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.9.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.9.0.tex) |
| Accepted-checkpoint companion v1.8.1 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.8.1.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.8.1.tex) |
| Accepted checkpoint supplement v1.8.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.8.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.8.0.tex) |
| Accepted supplement v1.7.0 | [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.7.0.pdf) · [TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.7.0.tex) |
| GitHub repository | `https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility` |
| GitHub releases | [Published versions](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/releases) |
| ZivaHub/Figshare DOI | [`10.25375/uct.32936867`](https://doi.org/10.25375/uct.32936867) |
| ZivaHub/Figshare landing page | [`Code: Reaction-boundary volatility surface reproducibility code for arXiv:2607.05011`](https://zivahub.uct.ac.za/articles/software/Reaction-boundary_volatility_surface_reproducibility_code_for_arXiv_2607_05011/32936867) |
| Code license | MIT License |
| Supplement/text/figures license | `[CC BY 4.0]` |

## License

Code is released under the MIT License.

Supplementary text, captions, figures, tables, and documentation are released under CC BY 4.0 unless otherwise stated.

The associated paper retains the licence recorded on arXiv.

See also `CITATION.cff` and `DOI-CITATION-LICENSE.md`.

## Current decision and next gate

The frozen variance, neutral translation mode and causal response provide the successive comparisons for the regime map. [Frozen variance (§3)](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L159) · [Translating profile (§10)](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L706) · [Causal reassessment (§11)](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.1.0.tex#L780)

| Decision record | Current position |
|---|---|
| Current situation | The v2.2.0 tree adds quantitative accuracy bounds, a two-lag comparison and a nonlinear estimator audit to the immutable v2.1.0 baseline. |
| Future situation | The subsequent EFT project addresses nonlinear diffusion, price-only Markov closure and a state-conditioned surface. |
| Accepted evidence | Historical surface replay, independent frozen-variance comparison, translating spectrum and aligned-root residual, independent causal-response and shell-reduction checks, the matched and offset balance measurements, and the independent moving-zero variance. The signed phase–shape decomposition agrees with the cross-spectral comparison. See the version table. |
| Unresolved issues | Historical archive reconciliation and the derivation of effective liquidity feedback from physical kinetics. |
| Precision of controls | Three response and four primary offset variance classifications remain inconclusive. These classifications are retained in v2.0.0. |
| Next gate | G05 tests the exact release archive. The tagging decision uses the commit and checksum in the replay receipt. |
