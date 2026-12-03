# Reproducibility Manifest

From the repository root, install the [pinned response requirements](requirements-response.txt) and run `python scripts/run_all_v2.py` to replay the current supplement. The [runner](scripts/run_all_v2.py) includes the historical workflow, extension tests, figures and TeX build. The first tables below describe v1.0.0. The [baseline audit](docs/audits/baseline-v1.0.0.md) explains the relationship between the staged checksum inventory and the tagged Git files.

## Paper and software provenance

The tagged baseline used [Angstmann and Gebbie, arXiv:2607.05011v4](https://arxiv.org/abs/2607.05011v4). The current audit uses the authors’ [v3.0.5 source archive and manuscript asset hashes](figure-table-manifest.md#manuscript-provenance). The [baseline audit](docs/audits/baseline-v1.0.0.md) records integrity checks for the archived software inputs and the historical figure workflow.

## Baseline configuration

| Item | Path |
|---|---|
| Parameter ranges | `config/parameter-ranges-v1.csv` |
| Profile definitions | `config/profile-definitions-v1.json` |
| Requirements | `requirements.txt` |
| Figure requirements note | `config/requirements-figures-v3.txt` |

## Baseline scripts

| Stage | Command | Purpose |
|---|---|---|
| 7 | `python scripts/03_run_diagnostics.py` | code diagnostics |
| 8 | `python scripts/01_make_tables.py` | table generation |
| 8 | `python scripts/05_generate_matplotlib_figures_v3.py` | preferred figure generation |
| 9 | `python scripts/06_run_sensitivity_checks.py` | sensitivity checks |

## Baseline outputs

| Output class | Path pattern |
|---|---|
| Tables | `tables/*.csv`, `tables/*.tex` |
| Surface figures | `figures/mpl-surface3d-*-v3.pdf`, `figures/mpl-surface3d-*-v3.png` |
| Contour figures | `figures/mpl-contour-lines-*-v3.pdf`, `figures/mpl-contour-lines-*-v3.png` |
| Captions | `captions/caption-mpl-*-v3.md` |
| Diagnostics | `diagnostics/stage07-diagnostics-v1.*`, `diagnostics/stage09-sensitivity-checks-v1.*` |
| Sensitivity summary | `outputs/stage09-sensitivity-summary-v1.csv` |

## Baseline status

- Stage 7 diagnostics: 42 checks, 0 failures.
- Stage 9 sensitivity checks: 19 checks, 0 failures.
- Preferred figure family: Matplotlib v3.
- Superseded v1/v2 generated artefacts: pruned from active workspace;
  preserved in earlier checkpoint bundles.


## Extension calculations on the operational clock

| Checkpoint | Source or reproduction command | Evidence and scope |
|---|---|---|
| W00, v1.0.1 | `python scripts/run_all.py` | [Historical replay, staged checksums and tagged source](docs/audits/baseline-v1.0.0.md) |
| W01, v1.1.0 | `python -W error scripts/run_frozen_response.py` | [48 finite-cutoff comparisons](outputs/v2/frozen-variance-checks.csv), [crossover data](outputs/v2/response-crossover.csv), [figure](figures/v2/response-crossover.svg) and [accepted audit](docs/audits/frozen-response-v1.1.0.md) |
| W02, v1.2.0 | `python -W error scripts/run_translating_front.py` | [Lattice pole and smooth residual](outputs/v2/translation-spectrum-checks.csv), [pinned and moving box spectra](outputs/v2/translation-spectrum.csv), [weak residual and displaced-forcing control](outputs/v2/aligned-root-checks.csv), [figure](figures/v2/translation-modes.svg) and [accepted audit](docs/audits/translating-front-v1.2.0.md) |
| W03–W04, v1.3.0 | `python -W error scripts/run_liquidity_feedback.py` | [Complex frequency response](outputs/v2/feedback-frequency.csv), [step response](outputs/v2/feedback-time.csv), [shell errors](outputs/v2/feedback-shell.csv) and [audit](docs/audits/liquidity-feedback-v1.3.0.md) |
| W05, v1.4.0 | `python -W error scripts/run_response_balance.py` | [Forcing estimates](outputs/v2/balance-forcing-estimates.csv), [all balance measurements](outputs/v2/balance-window.csv), [figure](figures/v2/response-balance.svg) and [independent-estimator audit](docs/audits/response-balance-v1.4.0.md) |
| W06, v1.5.0 | `python -W error scripts/run_root_variance.py` | [Joint lag table](outputs/v2/root-variance-window.csv), [root checks](outputs/v2/root-variance-roots.csv), [figure](figures/v2/root-variance.svg) and [computational audit](docs/audits/actual-root-variance-v1.5.0.md) |
| W07, v1.6.0 | `python -W error scripts/run_phase_shape.py` | [Full window](outputs/v2/phase-shape-window.csv), [design and spectrum](outputs/v2/phase-shape-designs.csv) and [audit](docs/audits/phase-shape-v1.6.0.md) |

Install `requirements-response.txt`. Run the scientific tests with `python -W error -m unittest discover -s tests -v`. See the [v2.0.0 replay audit](docs/audits/release-candidate-v2.0.0-rc.1.md) for the completed stages and the [version policy](VERSION_POLICY.md) for acceptance.

The [v1.2.0 mathematical supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.2.0.tex) accompanies the accepted W01/W02 software. From the repository root run `latexmk -pdf -outdir=supplementary-materials supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.2.0.tex`. The two vector figure PDFs in `figures/v2/` render the W01 and W02 SVG outputs for pdfLaTeX. The historical v0.1 source and figures retain their original identities.

The [consolidated v1.3.0 source](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.3.0.tex) and [PDF](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.3.0.pdf) include the feedback derivation and the vector figure in `figures/v2/liquidity-feedback.pdf`. Build with the same command, substituting `v1.3.0` in the filename.

The [v1.4.0 consolidated supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.4.0.tex) includes the new response measurement. Substitute `v1.4.0` in the build command above.

The [v1.5.0 consolidated supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.5.0.tex) adds independent moving-root variance and the finite-rate-floor bound. Use `v1.5.0` in the build command above.

The [v1.6.0 consolidated supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.6.0.tex) derives the signed phase–shape covariance. Substitute `v1.6.0` in the build command.

The [v1.7.0 consolidated supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.7.0.tex) adds the evolving-field equations, measured-zero algorithm, independent speed benchmark and pathwise refinement results. Substitute `v1.7.0` in the build command above. The [field calculation](docs/audits/nonlinear-field-v1.7.0.md) links the complete numerical evidence.

The [v1.8.0 consolidated supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.8.0.tex) adds the response surface, conditional increments and matched nonlinear refinement. Build with the preceding command using v1.8.0. The [scale-window audit](docs/audits/scale-window-v1.8.0.md) maps the two executable scripts to the figure and six data tables.

The [v1.8.1 companion](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.8.1.tex) adds the log-price density, boundary term and spot-coordinate form of the pricing operator to the accepted v1.8.0 calculation. Use the same build command with v1.8.1.

## Figure sources for the accepted v1.9.0 companion

The twelve structural panels in §8 use the three named profiles, each evaluated on both response branches. The [figure register](figure-table-provenance-register.csv) identifies each PDF individually. The grid, profile functions and two multipliers are evaluated by [the v3 figure script](scripts/05_generate_matplotlib_figures_v3.py) from [the baseline configuration](config/profile-definitions-v1.json). Both views of each surface use the same volatility array. The historical high-<i>z</i> README pair supplies the layout. Run `python scripts/compose_readme_low_z.py` to assemble the low-<i>z</i> pair from its released PNG panels.

| Companion figure | Calculation | Numerical evidence |
|---|---|---|
| [response-crossover](figures/v2/response-crossover.pdf) | [run_frozen_response.py](scripts/run_frozen_response.py) | [response-crossover](outputs/v2/response-crossover.csv) |
| [translation-modes](figures/v2/translation-modes.pdf) | [run_translating_front.py](scripts/run_translating_front.py) | [translation-spectrum](outputs/v2/translation-spectrum.csv) · [aligned-root-checks](outputs/v2/aligned-root-checks.csv) |
| [liquidity-feedback](figures/v2/liquidity-feedback.pdf) | [run_liquidity_feedback.py](scripts/run_liquidity_feedback.py) | [feedback-time](outputs/v2/feedback-time.csv) · [feedback-shell](outputs/v2/feedback-shell.csv) |
| [response-balance](figures/v2/response-balance.pdf) | [run_response_balance.py](scripts/run_response_balance.py) | [balance-window](outputs/v2/balance-window.csv) |
| [root-variance](figures/v2/root-variance.pdf) | [run_root_variance.py](scripts/run_root_variance.py) | [root-variance-window](outputs/v2/root-variance-window.csv) |
| [phase-shape](figures/v2/phase-shape.pdf) | [run_phase_shape.py](scripts/run_phase_shape.py) | [phase-shape-window](outputs/v2/phase-shape-window.csv) |
| [nonlinear-field](figures/v2/nonlinear-field.pdf) | [run_nonlinear_field.py](scripts/run_nonlinear_field.py) | [nonlinear-field-variance](outputs/v2/nonlinear-field-variance.csv) · [nonlinear-field-audit](outputs/v2/nonlinear-field-audit.csv) |
| [scale-window](figures/v2/scale-window.pdf) | [run_scale_window.py](scripts/run_scale_window.py) | [response-surface](outputs/v2/response-surface.csv) · [root-variance-window](outputs/v2/root-variance-window.csv) · [conditional-history](outputs/v2/conditional-history.csv) |

The first seven extension scripts emit SVG. Their corresponding PDFs are the vector inputs for pdfLaTeX. The regime-map script writes PDF and PNG directly. From the repository root, build the [accepted companion](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.9.0.tex) with `latexmk -pdf -outdir=supplementary-materials supplementary-materials/ReactionBoundaryVolSurface-Supplement-v1.9.0.tex`.

## Release candidate v2.0.0-rc.1

The [end-to-end replay](docs/audits/release-candidate-v2.0.0-rc.1.md) records the exact scientific source, environment, execution order and measured discrepancies. Build the [candidate supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0-rc.1.tex) using the regenerated structural PDFs, the seven vector conversions and the directly generated regime-map PDF. The numerical configuration is that of the accepted v1.9.0 checkpoint.

The [v2.0.0 source](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.tex) and [compiled supplement](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.0.0.pdf) promote the replayed equations, figures and algorithms to the accepted milestone. Use the preceding build command with the v2.0.0 filename. [Release notes](RELEASE-NOTES-v2.0.0.md)


## Effective-kernel extension on main

| Output | Generator | Evidence |
|---|---|---|
| Matched kernel and its colour and monochrome figures | [Coordinate check](scripts/reproduce_kernel_figure.py) · [TikZ rendering](scripts/render_eft_flow.py) | [Cumulant and response audit](docs/audits/effective-kernel-v2.1.0.md) |
| Operational-lag and rate-floor diagnostic | [Surface and README panels](scripts/run_effective_cumulant_surface.py) · [Independent ideal calculation](scripts/check_effective_cumulant.py) | [Positive floors](outputs/v2/effective-cumulant-surface.csv) · [Zero floor](outputs/v2/effective-cumulant-ideal.csv) · [Windows](outputs/v2/effective-cumulant-windows.csv) |
| Comparable projected volatility | [Shared-axis renderer](scripts/render_shared_structural_surfaces.py) | [Projected grid](outputs/v2/eft-projected-volatility.csv) · [Surface figures](figures/v2/structural) |

## Post-v2.1.0 scientific audit

| Experiment | Entry point | Numerical record |
|---|---|---|
| G01 frozen crossover, finite cutoff and resolution controls | [run_frozen_accuracy.py](scripts/run_frozen_accuracy.py) | [Accuracy, resolution and independent checks](docs/audits/frozen-accuracy-G01.md) |
| G02 common-input rate at two lags and resilience interventions | [run_effective_surface_audit.py](scripts/run_effective_surface_audit.py) | [Components, projected grid, controls and figure](docs/audits/effective-surface-G02.md) |
| G03 linear centering controls and nonlinear moving-zero estimates | [check_increment_centering.py](scripts/check_increment_centering.py) · [run_nonlinear_estimator_audit.py](scripts/run_nonlinear_estimator_audit.py) | [Variance, slopes and paired estimates](docs/audits/nonlinear-estimator-G03.md) |
| G04 current companion and replay | [Full runner](scripts/run_all_v2.py) · [Candidate TeX](supplementary-materials/ReactionBoundaryVolSurface-Supplement-v2.2.0-candidate.tex) | [Reproducibility and provenance checks](docs/audits/reproducibility-G04.md) |
