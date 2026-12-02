"""Fixed-coefficient increment variance rate of the common-input candidate."""
import csv
from importlib import import_module
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad
from matplotlib.colors import LogNorm
from scipy.special import hyp2f1, roots_legendre

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.check_effective_cumulant import B, G, GAMMA, K, rate

STYLE = import_module("scripts.05_generate_matplotlib_figures_v3")
UNIT = (K / G)**2
C = np.sin(np.pi * B) / np.pi
Z = np.logspace(1, 8, 141)
FLOORS = np.logspace(-9, -2, 29)


def memory(w, r):
    """Stieltjes integral over [r,infinity); expand the shorter of the two tails."""
    s = 1j*w
    if r == 0:
        return s**(-B)
    out = np.empty_like(s)
    low = w < r
    out[low] = C*r**(-B)/B * hyp2f1(1, B, 1+B, -s[low]/r)
    t = s[~low]
    removed = C*r**(1-B)/((1-B)*t) * hyp2f1(1, 1-B, 2-B, -r/t)
    out[~low] = t**(-B) - removed
    return out


def rule(periods):
    """Integrate x=w*Delta on log panels and resolved cosine periods.

    Beyond a complete period endpoint replace the oscillating weight by its
    mean. Doubling the resolved tail tests this approximation on the full grid.
    """
    nodes, weights = roots_legendre(12)
    end = 2*np.pi*periods
    edges = np.unique(np.r_[np.geomspace(1e-28, 1, 113),
                            np.linspace(1, end, 2*periods+1),
                            np.geomspace(end, 1e23, 190)])
    half = np.diff(edges)[:, None]/2
    x = ((edges[1:,None]+edges[:-1,None])/2 + half*nodes).ravel()
    inc = np.where(x < end, 2*np.sin(x/2)**2, 1.)
    return x, (half*weights).ravel()*inc*(2/np.pi)


def row(r, periods, lags=Z, *, mobility=K, feedback=G):
    x, weights = rule(periods)
    result = []
    for z in lags:
        w = x/z
        frozen = np.sqrt(np.pi)/np.sqrt(1+1j*w)
        moving = mobility/(1j*w*(1+feedback*memory(w,r)))
        scale = weights*w**(GAMMA-1)/z**2
        components = [abs(frozen+moving)**2, abs(frozen)**2, abs(moving)**2,
                      2*(frozen*moving.conj()).real]
        result.append([np.dot(scale, value) for value in components])
    return np.asarray(result)


def intervals(slopes):
    good = (slopes >= .9) & (slopes <= 1.1)
    edges = np.flatnonzero(np.diff(np.r_[False,good,False]))
    return [(Z[a], Z[b]) for a,b in edges.reshape(-1,2) if Z[b]/Z[a] >= 10*(1-1e-12)]


def save_table(name, header, rows):
    with (ROOT/'outputs/v2'/name).open('w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    rows, windows, heights = [], [], []
    ref_error = 0.
    for r in np.r_[0., FLOORS]:
        fine = row(r,128)
        coarse = row(r,64)
        error = np.max(abs(coarse[:,0]/fine[:,0]-1))
        ref_error = max(ref_error, error)
        assert error < 1e-5 and np.all(fine[:,:3]>0)
        assert np.max(abs(fine[:,1:].sum(axis=1)/fine[:,0]-1)) < 1e-10
        assert np.all(abs(fine[:,3]) <= 2*np.sqrt(fine[:,1]*fine[:,2])*(1+1e-12))
        if r in (FLOORS[0], FLOORS[12], FLOORS[-1]):
            # Independent positive-rate integral after scaling lambda by r.
            for ratio in (.1, 1., 10.):
                def stieltjes(t):
                    return C*r**(-B)*np.exp(-B*t)/(1+1j*ratio*np.exp(-t))
                ref = quad(lambda t: stieltjes(t).real, 0, np.inf, epsabs=1e-12)[0]
                ref += 1j*quad(lambda t: stieltjes(t).imag, 0, np.inf, epsabs=1e-12)[0]
                assert abs(memory(np.array([ratio*r]), r)[0]/ref-1) < 1e-9
            for z in (10., 1000.):
                direct = rate(z, 0, lambda w: memory(np.array([w]), r)[0])
                assert abs(fine[np.argmin(abs(Z-z)),0]/direct-1) < 1e-5
        if r == 0:
            for z in (10.,100.,1000.):
                assert np.isclose(fine[np.argmin(abs(Z-z)),0], rate(z,0),rtol=1e-5)
        slope = 1+np.diff(np.log(fine[:,0]))/np.diff(np.log(Z))
        coarse_slope = 1+np.diff(np.log(coarse[:,0]))/np.diff(np.log(Z))
        assert intervals(slope) == intervals(coarse_slope)
        for z, values, right in zip(Z,fine,np.r_[slope,np.nan]):
            target = (r,z,*values,values[0]/UNIT,right if np.isfinite(right) else '')
            rows.append(target)
        spans = intervals(slope)
        windows.extend((r,*span) for span in spans or [('', '')])
        if r > 0:
            heights.append(fine[:,0]/UNIT)
    header = ('r','z','Xi_full','Xi_frozen','Xi_collective','Xi_cross','Xi_over_ideal','slope_to_next_z')
    save_table('effective-cumulant-surface.csv', header, (a for a in rows if a[0]>0))
    save_table('effective-cumulant-ideal.csv', header, (a for a in rows if a[0]==0))
    save_table('effective-cumulant-windows.csv', ('r','z_start','z_end'), windows)
    print('Maximum relative full-rate change on tail refinement:',ref_error)
    plot(np.asarray(heights))
    plot_heatmap(np.asarray(heights), windows)


def plot(height):
    plt = STYLE.plt
    fig = plt.figure(figsize=(12,5.2))
    ax = fig.add_subplot(121, projection='3d')
    x,y = np.meshgrid(np.log10(Z),np.log10(FLOORS))
    # Plot equally spaced logarithmic heights and label in units of Xi_*.
    surface = ax.plot_surface(x,y,np.log10(height),cmap='viridis',linewidth=.18,
                             edgecolor=(.93,.93,.93,.55),antialiased=True,rcount=70,ccount=70)
    STYLE.style_3d_axes(ax)
    ax.set_title('A   Effective Second-Cumulant Surface',fontsize=11,pad=12)
    ax.set_xticks([1,3,5,7], [r'$10^{%d}$'%i for i in (1,3,5,7)])
    ax.set_yticks([-9,-7,-5,-3], [r'$10^{%d}$'%i for i in (-9,-7,-5,-3)])
    ax.set_xlabel(r'Operational lag $z=\nu_u\Delta$',labelpad=8)
    ax.set_ylabel(r'Rate floor $r=\lambda_{\min}/\nu_u$',labelpad=8)
    ax.set_zlabel(r'$\Xi_{\rm EFT}/\Xi_*$' ,labelpad=9)
    ax.set_zticks([0,1,2], ['1','10','100'])
    colour = plt.cm.ScalarMappable(norm=LogNorm(height.min(), height.max()), cmap='viridis')
    surface.set_clim(np.log10(height.min()),np.log10(height.max()))
    colour_axis = fig.add_axes([.451,.29,.012,.43])
    fig.colorbar(colour,cax=colour_axis).set_label(r'$\Xi_{\rm EFT}/\Xi_*$',fontsize=9)
    contour = fig.add_subplot(122)
    levels = [.95,1.,1.1,1.25,1.5,2.,3.,5.,10.,20.,50.,100.,200.,400.]
    lines = contour.contour(Z,FLOORS,height,levels=levels,colors='black',linewidths=.8)
    contour.set_xscale('log')
    contour.set_yscale('log')
    contour.clabel(lines,fmt='%g',fontsize=8)
    contour.set_title('B   Contours of the normalized rate',fontsize=11,pad=12)
    contour.set_xlabel(r'Operational lag $z=\nu_u\Delta$')
    contour.set_ylabel(r'Rate floor $r=\lambda_{\min}/\nu_u$')
    contour.tick_params(labelsize=8)
    ax.set_position([.005,.12,.385,.76])
    contour.set_position([.595,.15,.38,.74])
    for ext in ('pdf','png'):
        fig.savefig(ROOT/'figures/v2'/f'effective-second-cumulant.{ext}',dpi=220,bbox_inches='tight')
    plt.close(fig)


def plot_heatmap(height, windows):
    """Plot the full rate and the sustained slope intervals at each sampled floor."""
    plt = STYLE.plt
    fig, (heat, contour) = plt.subplots(1, 2, figsize=(9.4, 5.25), sharex=True, sharey=True)
    fig.subplots_adjust(left=.085, right=.98, bottom=.21, top=.91, wspace=.16)

    def log_edges(axis):
        step = np.sqrt(axis[1]/axis[0])
        return np.r_[axis/step, axis[-1]*step]

    for ax in (heat, contour):
        ax.set(xscale="log", yscale="log", xlim=(Z[0], Z[-1]), ylim=(FLOORS[0], FLOORS[-1]),
               xlabel=r"Operational lag $z=\nu_u\Delta$")
        ax.set_box_aspect(1)
        ax.tick_params(labelsize=9)
    heat.set_ylabel(r"Rate floor $r=\lambda_{\min}/\nu_u$")
    heat.set_title("(a)  Heat map", loc="left", fontsize=11)
    contour.set_title("(b)  Contours of the same rate", loc="left", fontsize=11)
    image = heat.pcolormesh(log_edges(Z), log_edges(FLOORS), height, shading="flat",
                            cmap="viridis", norm=LogNorm(height.min(), height.max()), rasterized=True)
    for r, start, end in windows:
        if r > 0 and start != "":
            heat.plot([start, end], [r, r], color="white", lw=1.1, solid_capstyle="butt")
    levels = [.95, 1, 1.25, 2, 5, 10, 25, 50, 100, 250]
    lines = contour.contour(Z, FLOORS, height, levels=levels, colors="0.25", linewidths=.8)
    contour.clabel(lines, fmt="%g", fontsize=8)
    cax = fig.add_axes([.24, .072, .60, .022])
    fig.colorbar(image, cax=cax, orientation="horizontal").set_label(
        r"Normalized variance rate $\Xi_{\rm EFT}/\Xi_*$", fontsize=9)
    for ext in ("png","pdf"):
        fig.savefig(ROOT/"figures/v2"/f"effective-cumulant-heatmap.{ext}",dpi=220,bbox_inches="tight",pad_inches=.1)
    plt.close(fig)


if __name__ == '__main__':
    main()
