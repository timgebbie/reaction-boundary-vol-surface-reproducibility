# v2.2.0 · Finite-resolution reaction-boundary variance

This edition extends the immutable v2.1.0 baseline at `deb1295` with three experiments evaluated against the authors’ v3.0.5 manuscript. Each measures a different aspect of finite-lag operational variance. The common input, conditional collective balance and subsequent pricing projection are distinguished in Appendix C of the [computational supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.2.0.pdf).

| Experiment | Result | Record |
|---|---|---|
| Frozen branch accuracy | At the high-resilience profile centre, the leading high-$z$ rate exceeds the full zero-cutoff rate by 42.78%, 8.61% and 0.98% at $\gamma=0.30,0.55,0.80$. Holding $z$ fixed and holding physical resilience fixed give different resolution responses. | [G01](docs/audits/frozen-accuracy-G01.md) |
| Effective variance on the same book | At the central state, the collective share is 11.19% at lag 1 and 91.31% at lag 100. The sign of the resilience sensitivity depends on which parameters remain fixed. The original common-axis comparison is retained. | [G02](docs/audits/effective-surface-G02.md) |
| Nonlinear centering | On the original four-path low-floor records, within-path centering removes 28.89–32.58% of the independently centered lag-320 variance. With 12 paths and the longer record, all six low-floor cases have point slopes inside 0.9–1.1, but their uncertainty leaves full-decade nonlinear scaling unresolved. | [G03](docs/audits/nonlinear-estimator-G03.md) |

The new numerical experiments and scientific outputs warrant a minor version. They form one extension of v2.1.0. The [provenance and packaging audit](docs/audits/reproducibility-G04.md) verifies the supplied manuscript panels, separates them from repository-rendered figures, and records the limits of Windows and historical square-panel replay. A pricing interpretation still requires a state-conditioned law, a pricing measure and a compatible clock.

## Replaying the release archive

Use the source ZIP for the exact Git commit identified in the G05 receipt. Extract it into an empty directory. The [release inventory](SHA256SUMS-v2.2.0.txt) covers every tracked file except the inventory itself. The receipt records the ZIP checksum separately. From the extracted root on Linux, with the graphics and TeX tools listed in the [installation instructions](README.md#installation), run

```bash
sha256sum -c SHA256SUMS-v2.2.0.txt
python -m pip install -r requirements-response.txt
python scripts/run_all_v2.py
```

The checksum check applies before regeneration. Scientific replay compares numerical outputs and checks rendered PDFs independently of container metadata. The runner generates the instrumented surfaces, estimator controls and nonlinear simulation results, and rebuilds the v2.2.0 supplement and G01 addendum. Windows execution of the current full suite remains unverified.
