"""Render the README diagram from the supplement's TikZ source."""
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
WRAPPER = r"""\documentclass[border=3pt]{standalone}
\usepackage{amsmath,amssymb,tikz,graphicx}
\usetikzlibrary{arrows.meta,calc}
\begin{document}
\begin{minipage}{160mm}\centering
\input{figures/operational-eft-flow.tex}
\end{minipage}
\end{document}
"""

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "flow.tex"
        source.write_text(WRAPPER)
        subprocess.run(["pdflatex", "-halt-on-error", "-interaction=batchmode",
                        f"-output-directory={tmp}", str(source)], cwd=ROOT, check=True)
        subprocess.run(["pdftoppm", "-r", "200", "-png", "-singlefile",
                        str(source.with_suffix(".pdf")), "figures/operational-eft-flow"],
                       cwd=ROOT, check=True)
