"""Render the flow diagram and both kernel figure editions from their TikZ sources."""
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

        for stem in ("effective-kernel-comparison", "effective-kernel-comparison-colour"):
            wrapper = (r"\documentclass[border=3pt]{standalone}"
                       r"\usepackage{amsmath,amssymb,pgfplots}"
                       r"\pgfplotsset{compat=1.18}"
                       r"\begin{document}\input{figures/" + stem + r".tex}\end{document}")
            source = Path(tmp) / (stem + ".tex")
            source.write_text(wrapper)
            subprocess.run(["pdflatex", "-halt-on-error", "-interaction=batchmode",
                            f"-output-directory={tmp}", str(source)], cwd=ROOT, check=True)
            (ROOT/"figures"/(stem+".pdf")).write_bytes(source.with_suffix(".pdf").read_bytes())
