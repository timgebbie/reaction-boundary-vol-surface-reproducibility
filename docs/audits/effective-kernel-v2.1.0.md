# Effective response and increment variance

The response figure uses the normalized frozen kernel exp(−x)/√x and a collective Mittag–Leffler response with amplitude 1.2, feedback strength 3 and b=0.225. The Python checker integrates the positive relaxation-rate representation and compares three series of 161 points with the TikZ source. The maximum relative rounding difference is 4.63e−8.

For γ=0.55 the ideal continuum satisfies 2b+γ=1. Collective decade slopes over 1–10 and 10–100 are 0.187035 and 0.201118. The two appendices distinguish this prescribed spectrum from the measured aligned-root variance of the earlier release.

With unit input spectral amplitude, the full common-input transfer gives variance rates 5.712505, 0.973723, 0.230969 and 0.151458 for lags 1, 10, 100 and 1000. Separate quadratures of the frozen, collective and signed cross contributions reproduce the full result to relative tolerance 1e−8. The flat-velocity increment filter integrates to one. The dimensionless balanced collective limit is 0.16. A positive slow-rate floor gives finite K(0) and positive H(0), restoring long-lag superlinear variance under persistent scalar input. These measurements concern the ideal candidate in operational time. Matching it to an off-alignment moving root and establishing a pricing projection require additional assumptions.

Run the coordinate checker and the effective-cumulant script via scripts/run_all_v2.py. Appendix B gives the individual contributions.

## Positive rate floors

The [operational diagnostic](../../figures/v2/effective-second-cumulant.pdf) follows the three comparable volatility figures in supplement §8. The [positive-floor table](../../outputs/v2/effective-cumulant-surface.csv) contains 29 floors × 141 lags, direct and component rates, a common normalization of 0.16 and the slope on the interval to the next lag. The [zero-floor reference](../../outputs/v2/effective-cumulant-ideal.csv) is computed separately. The [window table](../../outputs/v2/effective-cumulant-windows.csv) gives the first and last grid points of each sustained interval, with empty endpoints for floors without a qualifying decade. The largest sampled floor with a qualifying decade was 3.16e−5. The next tested floor was 5.62e−5. The independent full/component discrepancy was at most 1.12e−15 relatively; doubling the resolved oscillatory tail changed full rates by at most 4.18e−7 and preserved every window. Adaptive checks verify the transfer against the real rate integral and selected rates against oscillatory quadrature.
