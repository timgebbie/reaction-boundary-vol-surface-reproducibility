"""Render the six structural panels on common spatial, maturity and volatility axes."""
from importlib import import_module

from compose_readme_low_z import FIGURES, compose

stage = import_module("05_generate_matplotlib_figures_v3")


def main():
    directory = FIGURES / "v2" / "structural"
    directory.mkdir(exist_ok=True)
    config = stage.load_config()
    m, maturity = stage.planned_grid(config)
    for profile in stage.PROFILE_NAMES:
        for regime in stage.REGIME_LABELS:
            vol = stage.projected_volatility_surface(m, maturity, config["baseline"], profile, regime)
            stage.save_surface(profile, regime, m, maturity, vol, limits=(0.4, 1.6), directory=directory)
    for regime in ("high-z", "low-z"):
        compose(regime, directory, directory)


if __name__ == "__main__":
    main()
