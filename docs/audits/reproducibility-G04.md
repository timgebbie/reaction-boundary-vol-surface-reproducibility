# G04 · Reproducibility and manuscript provenance

The v2.2.0 candidate companion brings the accepted G01–G03 results into Appendix C. Figure 19 compares two observation lags on the same common-input book. The original short-path results in §16 now identify their within-path estimator. The abstract and appendix give the longer-path result and its uncertainty. [Candidate PDF](../../supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.2.0-candidate.pdf) · [TeX source](../../supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.2.0-candidate.tex)

## Provenance and scientific interpretation

| Question | Check and conclusion |
|---|---|
| Which paper and which figures? | The supplied v3.0.5 archive, main TeX file, bibliography and all twelve square PDF panels match the recorded SHA-256 values. Each panel is referenced once by the manuscript. Its exact square-panel rendering recipe remains unresolved. Repository surface renderers reproduce the companion figures. [Figure and source inventory](../../figure-table-manifest.md#manuscript-provenance) |
| What is the structural surface? | The manuscript’s TeX labels `eq:spectral-cumulant` and `eq:Xi` define a finite-lag operational observable. For the frozen structural profiles, squared height is prescribed activity times the frozen variance rate. The conditional increment variance in `eq:conditional-increment-variance` is a distinct quantity. The generator and its six captions now state the conditioning and pricing-measure requirement. [G01 accuracy and resolution controls](frozen-accuracy-G01.md) |
| Where is there collective scaling? | The manuscript’s `eq:eft-balance`, `eq:eft-window` and `eq:eft-matched-cumulant` distinguish the ideal balance, finite spectral window and common-input rate. At the centre of the book the collective share rises from 11.19% at lag 1 to 91.31% at lag 100. The independently centered nonlinear root is a separate test with finite-path uncertainty. [G02 two-lag evidence](effective-surface-G02.md) · [G03 estimators](nonlinear-estimator-G03.md) |
| What does the pricing construction establish? | The manuscript’s `eq:forward-adjoint` and `eq:adjoint-real-condition` state the forward/backward consistency requirement. The computational evidence covers specified operational responses and a prescribed activity projection. A pricing application must supply a suitable state-conditioned law under the pricing measure. |

## Execution and packaging

The README now checks out `main` for the audit. Selecting tag `v2.1.0` recovers the historical environment instructions and companion. The full command is `python scripts/run_all_v2.py`. It sets single-threaded BLAS, runs the numerical suites and builds the candidate and G01 addendum. The four individual G01–G03 commands use the tracked prerequisite tables. [Replay map](../../reproducibility-manifest.md#post-v210-scientific-audit) · [Version policy](../../VERSION_POLICY.md)

The response requirements include the pinned baseline file and SciPy. The verification environment used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.11.0, Pillow 13.0.0 and ReportLab 4.4.9. The document build uses Inkscape, Poppler, pdfLaTeX and latexmk. The active Matplotlib renderer now uses the installed packages without prepending a checkout-local `.deps` directory.

The earlier ReportLab renderers used the parent of their former script directory as the project root and absolute Linux font paths. In a clean extraction, the first script failed at its import of `functions`. The relocated scripts now resolve the released configuration relative to their source, use the DejaVu fonts supplied with Matplotlib and place regenerated historical inventories under `local-output/legacy-figures/`. Running both scripts by absolute path from outside a checkout whose name contained spaces produced 18 PDFs and 12 PNGs. All 12 numerical archives exactly matched the released variance and volatility evaluations over their 96 × 121 grids. Both active provenance registers retained their input bytes. [Legacy replay instructions](../../provenance/legacy-scripts/README.md)

G05 covers final version metadata, release materials and a full run from the final extracted release archive. The latest tagged baseline at this gate is v2.1.0.
