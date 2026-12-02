# How the effective variance changes with observation lag

G02 computational supplement · 2 December 2026 · Manuscript Appendix F and computational supplement Eq. (37)

The common-input candidate was evaluated at two operational lags on exactly the same 121-state book and 96-maturity activity grid. The forcing spectrum is the zero-microscopic-cutoff power law used for Figure 3. The reassessment rate floor is positive. Both channels see the same input, with the signed cross rate included before projection and the square root. The resulting volatility is a prescribed structural comparison. Pricing requires a state-conditioned kernel, a pricing measure and a clock.

## From frozen to collective dominance

| Quantity | Released Figure 3, lag 1 | Same book, lag 100 |
|---|---:|---:|
| Dimensionless lag across states | 7.408–13.499 | 740.818–1,349.859 |
| Local full variance exponent across states | 0.18342–0.22943 | 0.93145–0.96976 |
| Local collective variance exponent across states | 1.07372–1.08223 | 1.03136–1.03460 |
| Frozen / collective / signed cross at m = 0 | 70.89% / 11.19% / 17.92% | 4.91% / 91.31% / 3.78% |
| Collective share across all states | 8.57–14.49% | 88.85–93.26% |
| Absolute projected volatility across all states and maturities | 0.57040–1.29786 | 0.25183–0.45768 |

Although the collective component already has a local slope close to one at lag 1, its weight is too small to impose that slope on the full variance. At lag 100 it dominates at all sampled states. For every starting state at lag 100 we checked the reference log-grid intervals overlapping the following decade in lag. The full slopes span 0.93240–1.02133 and the collective slopes span 1.02749–1.03454 across these intervals. This is a finite-window second-moment result for the candidate transfer. The nonlinear moving-root law remains open.

![Surface and contours at the two observation lags](../../figures/v2/structural/eft-lag-comparison.png)

Both rows of this comparison use one absolute height and colour scale, 0.2–1.6, the same camera, state and maturity ranges, and common contour levels. The lower limit of the original Figure 3 was 0.4. It would clip 7,942 of the 11,616 new values. The original Figure 3 is preserved. The dimensionless reference rate for the operational diagnostic remains 0.16.

## What is fixed when resilience changes?

Write the restored rate as $\Xi=C\nu^\gamma X(\nu\Delta,r,k,g)$ with $C=C_\gamma A_{\rm eff}/(4\pi\mathcal L^2)$, $r=\lambda_{\min}/\nu$, $k=\kappa_*/G_0$, $g=g_R/\nu^b$, and $G_0=\sqrt\nu/(\mathcal L\sqrt{4\pi D})$. For the structural profile, $\gamma=0.55$, $b=0.225$, $r=10^{-6}$, $k=1.2$ and $g=3$. In the lag comparison only the observation lag changes within each state. In the following partial derivatives, the observation lag, forcing amplitude, liquidity slope, diffusion scale, exponents and clock are held fixed.

| Partial log elasticity of the full variance rate to resilience | Lag 1, range (centre) | Lag 100, range (centre) |
|---|---|---|
| Hold $r,k,g$ fixed | −0.267 to −0.221 (−0.248) | +0.481 to +0.520 (+0.503) |
| Hold physical $\lambda_{\min},\kappa_*,g_R$ fixed | −0.383 to −0.374 (−0.382) | −0.053 to −0.032 (−0.041) |

At fixed dimensionless parameters the elasticity is $\gamma+p-1$, where $p=\partial\log V/\partial\log\Delta$ at the state. It changes sign as the candidate enters the collective window. At fixed physical parameters a change $\nu\mapsto c\nu$ instead sends $(z,r,k,g)$ to $(cz,r/c,k/\sqrt c,g/c^b)$. The physical collective transfer is invariant under this intervention. The remaining dependence comes from the frozen response and its covariance with the collective response. The sign reversal is therefore a conditional prediction of the released parameterisation. A moneyness slope also includes changes in forcing and liquidity. Elasticities of projected volatility at fixed activity are half the tabulated rate elasticities.

## Replay and independent checks

From the repository root run `python scripts/run_effective_surface_audit.py` after installing the response requirements. The command uses the tracked Figure 3 grid and lag–floor reference tables. The complete runner regenerates those prerequisites. The state table records absolute operational rates, signed fractions, local variance slopes and both resilience interventions. Maturity affects only the activity multiplier. [State table](../../outputs/v2/eft-structural-components.csv) · [Longer-lag volatility grid](../../outputs/v2/eft-in-window-volatility.csv) · [Vector comparison](../../figures/v2/structural/eft-lag-comparison.pdf)

- Direct full integration and the sum of the three component rates agree to relative tolerance 1e−10. The signed cross contribution satisfies the covariance bound at every state and lag.
- Adaptive oscillatory quadrature checks all four integrals at all 242 state–lag points against the panel quadrature. The maximum relative discrepancy is below 3e−7. Both quadrature schemes use the same rate-memory transfer, whose Stieltjes integral is checked by the preceding runner stage. Doubling the panel tail checks the four components to relative tolerance 1e−5.
- The fixed-state slopes use symmetric log steps of 0.005 and 0.01, with an absolute discrepancy below 1e−5. The physical elasticity also agrees to this tolerance with differentiation of the frozen transfer inside the frequency integral. At fixed physical frequency, $\partial_{\log\nu} G_f=-\nu G_f/[2(\nu+i\omega)]$ and the collective derivative vanishes.
- Reconstructing lag-1 projected volatility reproduces all 11,616 released values at relative tolerance 1e−12. G02 adds no assumption about a nonlinear diffusion limit.

### Clean-extraction replay

The [G02 scientific commit](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/commit/b61b33043f25a7bcfe0011c0e7104f4c1fdc89ee) has tree `4dfd5d1387e04c174c8968b8699ee81e32fc14cf`. The full runner completed with exit status zero from a fresh extraction of the 297-file tree. All 36 scientific tests, 42 historical diagnostics and 19 sensitivity checks passed. Both G02 tables and the comparison PNG reproduced byte for byte. All 35 compared PDFs matched in extracted text and 72-dpi rendered pixels. The previously documented historical floating-point and raster differences remained within their recorded magnitudes. The tagged v2.1.0 baseline is at `deb1295`.
