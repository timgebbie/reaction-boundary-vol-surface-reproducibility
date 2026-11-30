# Effective response and increment variance

The response figure uses the normalized frozen kernel exp(−x)/√x and a collective Mittag–Leffler response with amplitude 1.2, feedback strength 3 and b=0.225. The Python checker integrates the positive relaxation-rate representation and compares three series of 161 points with the TikZ source. The maximum relative rounding difference is 4.63e−8.

For γ=0.55 the ideal continuum satisfies 2b+γ=1. Collective decade slopes over 1–10 and 10–100 are 0.187035 and 0.201118. The two appendices distinguish this prescribed spectrum from the measured aligned-root variance of the earlier release.

With unit input spectral amplitude, the full common-input transfer gives variance rates 5.712505, 0.973723, 0.230969 and 0.151458 for lags 1, 10, 100 and 1000. Separate quadratures of the frozen, collective and signed cross contributions reproduce the full result to relative tolerance 1e−8. The flat-velocity increment filter integrates to one. The dimensionless balanced collective limit is 0.16. A positive slow-rate floor gives finite K(0) and positive H(0), restoring long-lag superlinear variance under persistent scalar input. These measurements concern the ideal candidate in operational time. Matching it to an off-alignment moving root and establishing a pricing projection require additional assumptions.

Run the coordinate checker and the effective-cumulant script via scripts/run_all_v2.py. Appendix B gives the individual contributions.

## Positive rate floors

The [operational diagnostic](../../figures/v2/effective-second-cumulant.pdf) follows the three comparable volatility figures in supplement §8. The [positive-floor table](../../outputs/v2/effective-cumulant-surface.csv) contains 29 floors × 141 lags, direct and component rates, a common normalization of 0.16 and the slope on the interval to the next lag. The [zero-floor reference](../../outputs/v2/effective-cumulant-ideal.csv) is computed separately. The [window table](../../outputs/v2/effective-cumulant-windows.csv) gives the first and last grid points of each sustained interval, with empty endpoints for floors without a qualifying decade. The largest sampled floor with a qualifying decade was 3.16e−5. The next tested floor was 5.62e−5. The independent full/component discrepancy was at most 1.12e−15 relatively; doubling the resolved oscillatory tail changed full rates by at most 4.18e−7 and preserved every window. Adaptive checks verify the transfer against the real rate integral and selected rates against oscillatory quadrature.

## Final README, supplement and bundle audit, 30 November 2026

The [audited source](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/tree/3629ec6b2cb4f12de8ae916ca0188a8d429617be) has tree `4368c75f661ffae19a9cb0bfa006f9d9448d1ee8`. The Figure 4 notation now follows the two-panel figure directly. The README introduction links the current PDF, and the archive table retains earlier editions. The GitHub release listing and peeled tags agree on two published milestones, v1.0.0 at `ee37d99` and v2.0.0 at `a6ea1f7`. The portability patch and the current supplement are untagged mainline checkpoints.

All 282 tracked files were inventoried. The superseded, unreferenced v1.9.0 development TeX/PDF pair is available from its [development commit](https://github.com/timgebbie/reaction-boundary-vol-surface-reproducibility/tree/a3c4eab3290c4de4ea36e0eb7476bc0aa8d6ce4e/supplementary-materials). The accepted editions, the release candidate used for the v2.0.0 replay, and the staged historical checksum record remain available. All internal Markdown link and image targets, README heading and line anchors, and linked repository commits were checked. The 45 PDFs and 29 PNGs opened, and the tracked Python, CSV and JSON files parsed.

The full runner exited successfully after extraction of the audited source and SHA-256 verification of every payload file. The Linux replay used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.11.0. All 34 scientific tests, 42 historical diagnostics and 19 sensitivity checks passed.

| Replay comparison | Result |
|---|---|
| Effective cumulant and projected volatility | All four CSVs matched byte for byte, including 4,089 positive-floor samples and 11,616 projected volatility values. |
| Supplement and figures | All 40 supplement pages and the other 20 checked vector PDFs matched in extracted text and 72-dpi pixels. The two-panel Figure 4 and the three paired volatility PNGs reproduced exactly in decoded pixels. Equation (37) appears on page 39. |
| Earlier numerical outputs | 32 of 33 extension CSVs matched byte for byte. The largest difference among the 15 affected cells of `feedback-time.csv` was 1.11 × 10⁻¹⁶ (rounded). Parsed baseline tables and diagnostics agreed. |
| Historical raster exception | On the low-<i>z</i> resilience-only surface, 428 of 1,618,408 pixels differed by at most 2/255 per channel. The other 28 checked PNGs matched in decoded pixels. |
