#!/usr/bin/env python3
"""Verify or regenerate the coordinate tables in the Appendix F TikZ figure.

Run from any directory: python scripts/reproduce_kernel_figure.py
Add --write to replace only the three coordinate tables, leaving styling intact.
Requires Python 3 and SciPy (tested with SciPy 1.17.0). No random inputs.
"""
import argparse
import math
from pathlib import Path
import re
from scipy.integrate import quad

B, G, K = 0.225, 3.0, 1.2
FIGURE = Path(__file__).resolve().parents[1] / 'figures' / 'effective-kernel-comparison.tex'


def collective(x):
    # Mittag-Leffler positive relaxation-rate representation, transformed
    # by z=r**B/G to remove the integrable endpoint singularity.
    c = math.cos(math.pi * B)
    def integrand(z):
        return math.exp(-x * (G * z)**(1/B)) / (z*z + 2*c*z + 1)
    val, err = quad(integrand, 0, math.inf, epsabs=1e-12, epsrel=1e-12)
    if err > 1e-9:
        raise ArithmeticError(f'Quadrature error at x={x}: {err}')
    return K * math.sin(math.pi * B) / (math.pi * B) * val


def coordinates():
    xs = [10**(-2 + i/40) for i in range(161)]
    frozen = [math.exp(-x) / math.sqrt(x) for x in xs]
    coll = [collective(x) for x in xs]
    # Clip only frozen plotting values outside the displayed ordinate range.
    return [list(zip(xs, ys)) for ys in (
        [max(f, 1e-12) for f in frozen], coll,
        [f+c for f,c in zip(frozen, coll)])]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write', action='store_true')
    args = p.parse_args()
    src = FIGURE.read_text()
    pattern = r'(coordinates\s*\{)(.*?)(\};)'
    matches = list(re.finditer(pattern, src, re.S))
    tables = coordinates()
    assert len(matches) == len(tables) == 3
    max_rel = 0.0
    for m, table in zip(matches, tables):
        old = [(float(x),float(y)) for x,y in re.findall(r'\(([^,]+),([^)]+)\)',m[2])]
        assert len(old) == len(table)
        for a,b in zip(old,table):
            for u,v in zip(a,b):
                max_rel = max(max_rel, abs(u-v)/max(abs(v),1e-300))
    if args.write:
        for m, table in reversed(list(zip(matches,tables))):
            pairs = [f'({x:.8g},{y:.8g})' for x,y in table]
            body = '\n' + '\n'.join('  ' + ' '.join(pairs[i:i+5]) for i in range(0,len(pairs),5)) + '\n '
            src = src[:m.start(2)] + body + src[m.end(2):]
        FIGURE.write_text(src)
        print(f'Regenerated 3 x 161 coordinates: {FIGURE}')
    else:
        assert max_rel < 6e-8, f'Coordinate mismatch: {max_rel:.3g}'
        print(f'PASS: 3 x 161 coordinates; maximum relative rounding difference {max_rel:.3g}')

if __name__ == '__main__':
    main()
