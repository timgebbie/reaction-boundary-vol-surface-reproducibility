"""Replay the recorded v2 scientific route from the repository root."""
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
STAGES = (
    "run_all", "run_frozen_response", "run_frozen_accuracy", "run_translating_front",
    "run_liquidity_feedback", "run_response_balance", "run_root_variance",
    "run_phase_shape", "run_nonlinear_field", "check_nonlinear_speed",
    "run_scale_window", "run_matched_refinement",
    "check_increment_centering", "run_nonlinear_estimator_audit", "compose_readme_low_z",
    "reproduce_kernel_figure", "check_effective_cumulant", "render_eft_flow",
    "run_effective_cumulant_surface", "render_shared_structural_surfaces", "run_effective_surface_audit",
)
SUPPLEMENT = "ReactionBoundaryVolSurface-Supplement-v2.2.0-candidate"


def main():
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               MKL_NUM_THREADS="1", MPLBACKEND="Agg")

    def run(*args):
        print(">>>", *args, flush=True)
        subprocess.run(args, cwd=ROOT, env=env, check=True)

    run(sys.executable, "-W", "error", "-m", "unittest", "discover", "-s", "tests", "-v")
    for stage in STAGES:
        run(sys.executable, "-W", "error", f"scripts/{stage}.py")
    for svg in sorted((ROOT / "figures/v2").glob("*.svg")):
        run("inkscape", str(svg), f"--export-filename={svg.with_suffix('.pdf')}")
    run("latexmk", "-g", "-pdf", "-halt-on-error", "-outdir=supplementary-materials",
        f"supplementary-materials/{SUPPLEMENT}.tex",
        "supplementary-materials/Frozen-response-accuracy-G01.tex")


if __name__ == "__main__":
    main()
