# Figure-Table Manifest

## Current figures and replay sources

All paths are relative to the repository root. The full computational route is `python scripts/run_all_v2.py`. The table below supplements the original structural-figure register.

| Display | Numerical input | Production route |
|---|---|---|
| README Figures 1–2 and supplement structural panels | `config/profile-definitions-v1.json`, `functions/structural_profiles.py`, `functions/vol_surface_kernel.py` | `scripts/05_generate_matplotlib_figures_v3.py` draws the historical contours. `scripts/render_shared_structural_surfaces.py` draws the common-axis surfaces and composes the README pairs with `scripts/compose_readme_low_z.py` and its tracked panel-label template. |
| README Figure 3 and supplement candidate surface | The common-input spectral integral on the high-\(z\) profile, with exported heights in `outputs/v2/eft-projected-volatility.csv` | `scripts/render_shared_structural_surfaces.py` evaluates the lag grid and writes the surface, contours and paired image in `figures/v2/structural/`. |
| README Figure 4 and supplement lag–floor diagnostics | `outputs/v2/effective-cumulant-{surface,ideal,windows}.csv` | `scripts/run_effective_cumulant_surface.py` evaluates the components, tests the lag intervals and renders the heatmap, contours and three-dimensional diagnostic. |
| Operational regime map | `outputs/v2/response-surface.csv`, aligned-root and conditional-history calculations | `scripts/run_scale_window.py` |
| Supplement crossover, translation, feedback, balance, root variance, phase–shape and nonlinear panels | Per-experiment tables under `outputs/v2/` | Respectively `run_frozen_response.py`, `run_translating_front.py`, `run_liquidity_feedback.py`, `run_response_balance.py`, `run_root_variance.py`, `run_phase_shape.py`, `run_nonlinear_field.py` under `scripts/`. The full runner converts their SVGs to PDF. |
| Two-lag structural comparison (G02) | `outputs/v2/eft-structural-components.csv` and `outputs/v2/eft-in-window-volatility.csv` | `scripts/run_effective_surface_audit.py` reproduces the released lag-1 grid and renders both lags on shared absolute axes. |
| State-flow and kernel diagrams | `figures/operational-eft-flow.tex` and the two effective-kernel TikZ sources | `scripts/reproduce_kernel_figure.py` verifies kernel coordinates. `scripts/render_eft_flow.py` builds the diagram assets. |

The v2.2.0 candidate companion uses the G02 comparison as Figure 19. Its Appendix C tables and numerical statements draw on the [G01–G03 calculation records](reproducibility-manifest.md#post-v210-scientific-audit). The G03 estimator audit produces tables.

## Manuscript provenance

The post-v2.1.0 audit uses the supplied `arXiv-v3.0.5.zip`. Its SHA-256 is `258811109e94629bb6b4459550c3363dbcdefd42a12d2fb9255e3811d9e5f20c`. The historical arXiv identifier for the tagged calculations is [2607.05011v4](https://arxiv.org/abs/2607.05011v4). The bundle edition and arXiv version are recorded independently.

These twelve supplied exports are in the manuscript bundle’s `figures/paper-square/` directory. The main TeX file has SHA-256 `d36ba263ed5aedea3ef3c23e1980ff38641abd4d9a92fe5c852f78c59e98af36` and the bibliography `69e1f17288ee02cf88b00103e1cf22b3f5aeb3f0a7f06dfcfa0afedf8eb32832`. Its twelve graphics inclusions resolve to the twelve files below. The flow diagram, monochrome and colour kernel plots, and the longer-lag comparison are companion figures. The repository documents the corresponding structural profiles. The exact rendering recipe for these square PDFs remains unverified.

| Manuscript asset | SHA-256 of supplied bytes |
|---|---|
| `mpl-contour-lines-combined-structural-high-z-square-v4.pdf` | `8a9be35b0aaabf4403e3dffaa08f5b44abe6e44972cb8da169f68f7f907a55d3` |
| `mpl-contour-lines-combined-structural-low-z-square-v4.pdf` | `9e7480ad25fd428d2d834fba1ca011b5df8de8961de3e64de085b68a3a4dd24b` |
| `mpl-contour-lines-liquidity-only-high-z-square-v4.pdf` | `2c52986f1f6a5b5233f4785f3690dca29e8b1aba636be2d5f602d2c7e7c3900c` |
| `mpl-contour-lines-liquidity-only-low-z-square-v4.pdf` | `0e582d8c2270acd84d5a505e7e44d6cafaef8e8d9903be89d28f418c5f272c57` |
| `mpl-contour-lines-resilience-response-only-high-z-square-v4.pdf` | `a46b0182fd7347b301f15acc0bd240215c631e4fd871c7ca30045c0880382d79` |
| `mpl-contour-lines-resilience-response-only-low-z-square-v4.pdf` | `67bab2aaaec832d06abf100955edcf9ae66b839fafd8965f7da127e80e4d43a3` |
| `mpl-surface3d-combined-structural-high-z-square-v4.pdf` | `6eac2793c0133c3cade80ad9822837fa1a36d414e1d12bca9704609e33d12545` |
| `mpl-surface3d-combined-structural-low-z-square-v4.pdf` | `7da56121cb08320a7bdc2da55675f31c598f461fa556ad20adf35b806b90d661` |
| `mpl-surface3d-liquidity-only-high-z-square-v4.pdf` | `00fe03a091e1fbe09feccf4c1e32c878b0ccd340788e92ec073df64fc7bd24cf` |
| `mpl-surface3d-liquidity-only-low-z-square-v4.pdf` | `8b1f30fc6a0502da600cb1f2ffce1629edebbb357647855f43859198a15cbdc2` |
| `mpl-surface3d-resilience-response-only-high-z-square-v4.pdf` | `074b068142ca72eb63543e230d94941295a13585e59de554561e8cc6161ec254` |
| `mpl-surface3d-resilience-response-only-low-z-square-v4.pdf` | `522bc9e35323914c5a02b5c2af054fb8c42f4928e42a7e110ab01e626f51cb4f` |

## Historical structural-surface register


| Output ID | Type | Filename | Script | Config | Run Command | Status |
|---|---|---|---|---|---|---|
| parameter-ranges-v1 | table | tables/parameter-ranges-v1.tex | scripts/01_make_tables.py | config/parameter-ranges-v1.csv | `python scripts/01_make_tables.py` | table draft |
| response-regimes-v1 | table | tables/response-regimes-v1.tex | scripts/01_make_tables.py | functions/response_regimes.py | `python scripts/01_make_tables.py` | table draft |
| profile-definitions-v1 | table | tables/profile-definitions-v1.tex | scripts/01_make_tables.py | config/profile-definitions-v1.json | `python scripts/01_make_tables.py` | table draft |

## Preferred Figures

| Output ID | Type | Filename | Script | Config | Caption | Status |
|---|---|---|---|---|---|---|
| surface-liquidity-only-low-z-v3-pdf | figure | figures/mpl-surface3d-liquidity-only-low-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-liquidity-only-low-z-v3.md | preferred figure draft |
| surface-liquidity-only-low-z-v3-png | figure | figures/mpl-surface3d-liquidity-only-low-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-liquidity-only-low-z-v3.md | fallback PNG |
| contour-liquidity-only-low-z-v3-pdf | figure | figures/mpl-contour-lines-liquidity-only-low-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-liquidity-only-low-z-v3.md | preferred figure draft |
| contour-liquidity-only-low-z-v3-png | figure | figures/mpl-contour-lines-liquidity-only-low-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-liquidity-only-low-z-v3.md | fallback PNG |
| surface-liquidity-only-high-z-v3-pdf | figure | figures/mpl-surface3d-liquidity-only-high-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-liquidity-only-high-z-v3.md | preferred figure draft |
| surface-liquidity-only-high-z-v3-png | figure | figures/mpl-surface3d-liquidity-only-high-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-liquidity-only-high-z-v3.md | fallback PNG |
| contour-liquidity-only-high-z-v3-pdf | figure | figures/mpl-contour-lines-liquidity-only-high-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-liquidity-only-high-z-v3.md | preferred figure draft |
| contour-liquidity-only-high-z-v3-png | figure | figures/mpl-contour-lines-liquidity-only-high-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-liquidity-only-high-z-v3.md | fallback PNG |
| surface-resilience-response-only-low-z-v3-pdf | figure | figures/mpl-surface3d-resilience-response-only-low-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-resilience-response-only-low-z-v3.md | preferred figure draft |
| surface-resilience-response-only-low-z-v3-png | figure | figures/mpl-surface3d-resilience-response-only-low-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-resilience-response-only-low-z-v3.md | fallback PNG |
| contour-resilience-response-only-low-z-v3-pdf | figure | figures/mpl-contour-lines-resilience-response-only-low-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-resilience-response-only-low-z-v3.md | preferred figure draft |
| contour-resilience-response-only-low-z-v3-png | figure | figures/mpl-contour-lines-resilience-response-only-low-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-resilience-response-only-low-z-v3.md | fallback PNG |
| surface-resilience-response-only-high-z-v3-pdf | figure | figures/mpl-surface3d-resilience-response-only-high-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-resilience-response-only-high-z-v3.md | preferred figure draft |
| surface-resilience-response-only-high-z-v3-png | figure | figures/mpl-surface3d-resilience-response-only-high-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-resilience-response-only-high-z-v3.md | fallback PNG |
| contour-resilience-response-only-high-z-v3-pdf | figure | figures/mpl-contour-lines-resilience-response-only-high-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-resilience-response-only-high-z-v3.md | preferred figure draft |
| contour-resilience-response-only-high-z-v3-png | figure | figures/mpl-contour-lines-resilience-response-only-high-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-resilience-response-only-high-z-v3.md | fallback PNG |
| surface-combined-structural-low-z-v3-pdf | figure | figures/mpl-surface3d-combined-structural-low-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-combined-structural-low-z-v3.md | preferred figure draft |
| surface-combined-structural-low-z-v3-png | figure | figures/mpl-surface3d-combined-structural-low-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-combined-structural-low-z-v3.md | fallback PNG |
| contour-combined-structural-low-z-v3-pdf | figure | figures/mpl-contour-lines-combined-structural-low-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-combined-structural-low-z-v3.md | preferred figure draft |
| contour-combined-structural-low-z-v3-png | figure | figures/mpl-contour-lines-combined-structural-low-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-combined-structural-low-z-v3.md | fallback PNG |
| surface-combined-structural-high-z-v3-pdf | figure | figures/mpl-surface3d-combined-structural-high-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-combined-structural-high-z-v3.md | preferred figure draft |
| surface-combined-structural-high-z-v3-png | figure | figures/mpl-surface3d-combined-structural-high-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-combined-structural-high-z-v3.md | fallback PNG |
| contour-combined-structural-high-z-v3-pdf | figure | figures/mpl-contour-lines-combined-structural-high-z-v3.pdf | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-combined-structural-high-z-v3.md | preferred figure draft |
| contour-combined-structural-high-z-v3-png | figure | figures/mpl-contour-lines-combined-structural-high-z-v3.png | scripts/05_generate_matplotlib_figures_v3.py | config/profile-definitions-v1.json | captions/caption-mpl-combined-structural-high-z-v3.md | fallback PNG |

