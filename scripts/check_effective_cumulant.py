"""Dimensionless common-input kernel audit with two-sided angular PSD S_m=|w|^(gamma-1)."""
from math import log, pi, sin, sqrt
from scipy.integrate import quad
if __package__:
    from .reproduce_kernel_figure import B, G, K, collective
else:
    from reproduce_kernel_figure import B, G, K, collective

GAMMA = 0.55


def rate(delta, component, memory=None):
    # Integrate in x=w*delta. Both signs of frequency are included.
    def power(x):
        w = x / delta
        s = 1j * w
        frozen = sqrt(pi) / (1 + s)**0.5
        moving = (K * s**(B-1) / (s**B + G) if memory is None
                  else K / (s * (1 + G*memory(w))))
        terms = (abs(frozen+moving)**2, abs(frozen)**2, abs(moving)**2,
                 2*(frozen*moving.conjugate()).real)
        return terms[component] * w**(GAMMA-1) / delta**2

    def low(x):
        return 2*sin(x/2)**2 * power(x)

    # Split the nonoscillatory mean from the cosine tail.
    split = 8.
    direct = quad(low, 0, split, epsabs=1e-11)[0]
    # Reciprocal variable avoids a very long algebraic high-frequency tail.
    mean = quad(lambda u: split*power(split/u)/u**2, 0, 1,
                epsabs=1e-11, limit=300)[0]
    osc = quad(power, split, float("inf"), weight="cos", wvar=1.,
               epsabs=1e-11, limlst=200)[0]
    return 2/pi*(direct+mean-osc)


def main():
    assert abs(2*B+GAMMA-1) < 1e-14
    for x, reference in ((1., 0.187035343), (10., 0.201117917)):
        slope = -log(collective(10*x)/collective(x))/log(10)
        assert abs(slope-reference) < 1e-8
        print(f"collective beta on [{x:g},{10*x:g}] = {slope:.9f}")
    print("lag,full,frozen,collective,cross")
    for delta in (1., 10., 100., 1000.):
        rates = [rate(delta,i) for i in range(4)]
        assert abs(sum(rates[1:])/rates[0]-1) < 1e-8
        assert abs(rates[3]) <= 2*sqrt(rates[1]*rates[2]) + 1e-10
        print(delta, *rates, sep=",")
    # The one-sided positive-x weight integrates to one for a flat velocity PSD.
    low = quad(lambda x: 2*sin(x/2)**2/x**2,0,1)[0]
    tail_cos = quad(lambda x: 1/x**2,1,float("inf"),weight="cos",wvar=1)[0]
    assert abs(2/pi*(low+1-tail_cos)-1)<1e-9
    print("Ideal balanced collective limit (unit input spectral amplitude):", (K/G)**2)


if __name__ == "__main__":
    main()
