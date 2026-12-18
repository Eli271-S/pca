"""Generate the schematic illustrations used by PCA.

IMPORTANT: every figure produced here is an ORIGINAL, IDEALIZED SCHEMATIC drawn with
matplotlib/numpy. None of them is experimental data or a real micrograph/spectrum.
They are labelled as such on the figure itself. Replace them with openly licensed,
real images by editing the "image" block of an entry in data/techniques.json.

Usage (from the project root):  python tools/generate_figures.py
Requires: numpy, matplotlib
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, Rectangle

ROOT = Path(__file__).resolve().parent.parent
TECH = ROOT / "assets" / "images" / "techniques"
TUT = ROOT / "assets" / "images" / "tutorials"
TECH.mkdir(parents=True, exist_ok=True)
TUT.mkdir(parents=True, exist_ok=True)

TEAL, DEEP, GREEN, SOFT, TEXT, MUTED, ACCENT = "#356AE6", "#14213D", "#2A9D8F", "#DCE7FA", "#14213D", "#4A5877", "#8B78D1"   # blue, navy, teal, light blue, navy, muted navy, violet
BG = "#F3F7FC"
LABEL = "Schematic illustration - not experimental data"
rng = np.random.default_rng(7)

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": MUTED, "axes.labelcolor": TEXT,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.facecolor": "white", "figure.facecolor": BG,
    "axes.spines.top": False, "axes.spines.right": False,
})


def fig(w=9, h=5.06):
    f, ax = plt.subplots(figsize=(w, h))
    return f, ax


def finish(f, path, label=True):
    if label:
        f.text(0.99, 0.012, LABEL, ha="right", va="bottom", fontsize=7.5, color=MUTED, style="italic")
    f.tight_layout(rect=(0, 0.03, 1, 1))
    f.savefig(path, dpi=110, facecolor=BG)
    plt.close(f)


def lor(x, x0, w, a=1.0):
    return a * w**2 / ((x - x0) ** 2 + w**2)


def gau(x, x0, s, a=1.0):
    return a * np.exp(-0.5 * ((x - x0) / s) ** 2)


def blur(img, sigma):
    n0, n1 = img.shape
    fy = np.fft.fftfreq(n0)[:, None]
    fx = np.fft.fftfreq(n1)[None, :]
    k = np.exp(-2 * (np.pi * sigma) ** 2 * (fx**2 + fy**2))
    return np.real(np.fft.ifft2(np.fft.fft2(img) * k))


def gray_axes(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


# ---------- image-like schematics ----------
def porous_surface(n=420):
    yy, xx = np.mgrid[0:n, 0:n]
    img = 0.55 + 0.05 * blur(rng.standard_normal((n, n)), 3)
    for _ in range(70):
        cx, cy, r = rng.uniform(0, n), rng.uniform(0, n), rng.uniform(14, 34)
        d = np.hypot(xx - cx, yy - cy)
        img -= 0.45 * np.exp(-(d / r) ** 6)            # dark pore
        img += 0.25 * np.exp(-((d - r * 1.12) / (r * 0.15)) ** 2)  # bright rim (edge effect)
    return np.clip(img, 0, 1)


def fig_sem():
    f, ax = fig(); img = porous_surface()
    ax.imshow(img, cmap="gray"); gray_axes(ax)
    ax.set_title("Stylized porous polymer surface (secondary-electron-like contrast)", fontsize=10, color=TEXT)
    finish(f, TECH / "sem.png")


def fig_tem():
    f, ax = fig(); n = 420
    yy, xx = np.mgrid[0:n, 0:n]
    img = 0.8 + 0.03 * blur(rng.standard_normal((n, n)), 2)
    centers = [(rng.uniform(20, n - 20), rng.uniform(20, n - 20)) for _ in range(35)]
    for cx, cy in centers:
        for _ in range(rng.integers(1, 4)):
            ox, oy, r = cx + rng.normal(0, 9), cy + rng.normal(0, 9), rng.uniform(5, 9)
            img -= 0.55 * np.exp(-(np.hypot(xx - ox, yy - oy) / r) ** 6)
    ax.imshow(np.clip(img, 0, 1), cmap="gray"); gray_axes(ax)
    ax.set_title("Stylized nanoparticles dispersed in a polymer matrix (transmission contrast)", fontsize=10, color=TEXT)
    finish(f, TECH / "tem.png")


def fig_afm():
    f, ax = fig(); n = 200
    yy, xx = np.mgrid[0:n, 0:n]
    h = blur(rng.standard_normal((n, n)), 4)
    for _ in range(25):
        h += 2.5 * np.exp(-((xx - rng.uniform(0, n)) ** 2 + (yy - rng.uniform(0, n)) ** 2) / (2 * rng.uniform(5, 12) ** 2))
    im = ax.imshow(h, cmap="PuBu"); gray_axes(ax)
    cb = f.colorbar(im, ax=ax, fraction=0.04); cb.set_label("height (arbitrary units)"); cb.set_ticks([])
    ax.set_title("Stylized surface topography map", fontsize=10, color=TEXT)
    finish(f, TECH / "afm.png")


def fig_optical():
    f, ax = fig(); n = 420
    yy, xx = np.mgrid[0:n, 0:n]
    cs = np.array([(rng.uniform(0, n), rng.uniform(0, n)) for _ in range(9)])
    d = np.stack([np.hypot(xx - cx, yy - cy) for cx, cy in cs])
    idx = d.argmin(0)
    img = np.zeros((n, n))
    for i, (cx, cy) in enumerate(cs):
        m = idx == i
        ang = np.arctan2(yy - cy, xx - cx)
        img[m] = (np.sin(2 * ang) ** 2 * (1 - 0.5 * np.clip(d[i] / 140, 0, 1)))[m]
    ax.imshow(img, cmap="bone"); gray_axes(ax)
    ax.set_title("Stylized spherulites between crossed polarizers (Maltese-cross extinction)", fontsize=10, color=TEXT)
    finish(f, TECH / "optical.png")


# ---------- curve schematics ----------
def fig_ftir():
    f, ax = fig(); x = np.linspace(4000, 600, 2000)
    y = lor(x, 2940, 35, 0.5) + lor(x, 2860, 25, 0.3) + lor(x, 1735, 18, 1.0) + lor(x, 1450, 20, 0.25) + lor(x, 1240, 30, 0.55) + lor(x, 1150, 30, 0.65) + 0.03
    ax.plot(x, y, color=TEAL, lw=1.6); ax.set_xlim(4000, 600)
    for xp, t, yy in [(2940, "C-H stretch region", 0.62), (1735, "C=O stretch region\n(carbonyl-containing polymer)", 1.08), (1190, "C-O stretch region", 0.8)]:
        ax.annotate(t, (xp, yy), ha="center", fontsize=8.5, color=DEEP)
    ax.set_xlabel("Wavenumber (cm$^{-1}$)"); ax.set_ylabel("Absorbance (arb.)"); ax.set_ylim(0, 1.3)
    ax.set_title("Idealized FTIR absorbance spectrum of a generic carbonyl-containing polymer", fontsize=10)
    finish(f, TECH / "ftir.png")


def fig_raman():
    f, ax = fig(); x = np.linspace(200, 3300, 3000)
    y = lor(x, 1001, 6, 1.0) + lor(x, 1602, 9, 0.45) + lor(x, 3055, 14, 0.6) + lor(x, 2905, 14, 0.35) + lor(x, 620, 6, 0.1) + 0.02
    ax.plot(x, y, color=TEAL, lw=1.4)
    for xp, t, yy in [(1001, "ring-breathing-type band", 1.05), (1602, "C=C stretch region", 0.5), (3055, "aromatic C-H", 0.65), (2905, "aliphatic C-H", 0.4)]:
        ax.annotate(t, (xp, yy), ha="center", fontsize=8.5, color=DEEP)
    ax.set_xlabel("Raman shift (cm$^{-1}$)"); ax.set_ylabel("Intensity (arb.)"); ax.set_ylim(0, 1.25)
    ax.set_title("Idealized Raman spectrum of a generic aromatic-containing polymer", fontsize=10)
    finish(f, TECH / "raman.png")


def fig_uvvis():
    f, ax = fig(); x = np.linspace(200, 450, 800)
    y = gau(x, 258, 9, 1.0) + gau(x, 225, 14, 0.7) + 0.02 + 0.00002 * (450 - x) ** 1.5
    ax.plot(x, y, color=TEAL, lw=1.8); ax.fill_between(x, 0, y, color=SOFT, alpha=0.8)
    ax.annotate("absorption band of an aromatic chromophore\n(electronic transition)", (258, 1.0), (300, 0.8), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_xlabel("Wavelength (nm)"); ax.set_ylabel("Absorbance (arb.)"); ax.set_ylim(0, 1.2)
    ax.set_title("Idealized UV-Vis absorption spectrum", fontsize=10)
    finish(f, TECH / "uvvis.png")


def fig_nmr():
    f, ax = fig(); x = np.linspace(-0.5, 9, 6000)
    y = gau(x, 6.55, 0.18, 0.6) + gau(x, 7.05, 0.18, 0.9) + gau(x, 1.85, 0.2, 1.0) + gau(x, 1.42, 0.16, 0.8) + 0.01
    ax.plot(x, y, color=TEAL, lw=1.4); ax.set_xlim(9, -0.5)
    ax.annotate("aromatic protons\n(broad polymer signals)", (6.8, 1.0), ha="center", fontsize=8.5, color=DEEP)
    ax.annotate("backbone protons", (1.65, 1.08), ha="center", fontsize=8.5, color=DEEP)
    ax.set_xlabel("Chemical shift (ppm)"); ax.set_ylabel("Intensity (arb.)"); ax.set_ylim(0, 1.3)
    ax.set_title("Idealized $^1$H NMR spectrum of a generic aromatic vinyl polymer (solution)", fontsize=10)
    finish(f, TECH / "nmr.png")


def fig_xps():
    f, ax = fig(); x = np.linspace(1000, 0, 3000)
    bg = 0.15 + 0.1 * (1 / (1 + np.exp((x - 280) / 120))) + 0.05 * np.exp(-x / 600)
    y = bg + gau(x, 532, 3.5, 0.6) + gau(x, 285, 3.2, 1.0) + gau(x, 399, 3.2, 0.12)
    ax.plot(x, y, color=TEAL, lw=1.3); ax.set_xlim(1000, 0)
    for xp, t, yy in [(532, "O 1s", 0.8), (285, "C 1s", 1.2), (399, "N 1s", 0.35)]:
        ax.annotate(t, (xp, yy), ha="center", fontsize=9, color=DEEP)
    ax.set_xlabel("Binding energy (eV)"); ax.set_ylabel("Counts (arb.)"); ax.set_ylim(0, 1.5)
    ax.set_title("Idealized XPS survey spectrum of an organic surface", fontsize=10)
    finish(f, TECH / "xps.png")


def fig_eds():
    f, ax = fig(); x = np.linspace(0, 5, 2000)
    bg = 0.12 * np.exp(-x / 1.6) * (1 - np.exp(-x / 0.12))
    y = bg + gau(x, 0.277, 0.03, 1.0) + gau(x, 0.525, 0.035, 0.45) + gau(x, 2.12, 0.05, 0.2)
    ax.plot(x, y, color=TEAL, lw=1.4)
    for xp, t, yy in [(0.277, "C K$\\alpha$", 1.04), (0.525, "O K$\\alpha$", 0.5), (2.12, "Au M\n(conductive coating)", 0.27)]:
        ax.annotate(t, (xp, yy), ha="left" if xp < 1 else "center", fontsize=8.5, color=DEEP, xytext=(xp + (0.06 if xp < 1 else 0), yy))
    ax.set_xlabel("X-ray energy (keV)"); ax.set_ylabel("Counts (arb.)"); ax.set_ylim(0, 1.25)
    ax.set_title("Idealized EDS spectrum of a sputter-coated polymer", fontsize=10)
    finish(f, TECH / "eds.png")


def fig_dsc():
    f, ax = fig(); T = np.linspace(20, 260, 1500)
    y = -0.5 + 0.0 * T
    y = y - 0.35 / (1 + np.exp(-(T - 70) / 2.5))                 # Tg step (endothermic shift)
    y = y + 0.9 * gau(T, 120, 9)                                  # cold crystallization (exotherm, up)
    y = y - 1.4 * gau(T, 220, 7)                                  # melting (endotherm, down)
    ax.plot(T, y, color=TEAL, lw=1.8)
    ax.annotate("T$_g$ (step in heat capacity)", (70, -0.67), (28, -0.1), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.annotate("cold crystallization\n(exotherm)", (120, 0.4), (125, 0.65), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.annotate("melting (endotherm)", (220, -1.5), (150, -1.55), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_ylim(-2.0, 1.3); ax.set_xlabel("Temperature (arb. scale)"); ax.set_ylabel("Heat flow (exo up, arb.)"); ax.set_yticks([]); ax.set_xticks([])
    ax.set_title("Idealized DSC thermogram of a semicrystalline polymer (heating scan)", fontsize=10)
    finish(f, TECH / "dsc.png")


def fig_tga():
    f, ax = fig(); T = np.linspace(30, 700, 1500)
    m = 100 - 3 * (1 / (1 + np.exp(-(T - 110) / 12))) - 82 * (1 / (1 + np.exp(-(T - 420) / 18)))
    ax.plot(T, m, color=TEAL, lw=1.8)
    ax.annotate("small early mass loss\n(e.g. moisture/volatiles)", (130, 97), (180, 88), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.annotate("main decomposition step", (420, 56), (470, 66), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.annotate("residue (e.g. filler / char)", (620, 15), (440, 28), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_xlabel("Temperature (arb. scale)"); ax.set_ylabel("Mass (%)"); ax.set_ylim(0, 105); ax.set_xticks([])
    ax.set_title("Idealized TGA curve", fontsize=10)
    finish(f, TECH / "tga.png")


def fig_dma():
    f, ax = fig(); T = np.linspace(-50, 200, 1200)
    logE = 9.3 - 3.0 / (1 + np.exp(-(T - 90) / 8)) - 0.5 * (T > 0) * 0
    td = 0.02 + 1.2 * gau(T, 100, 10) + 0.05 * gau(T, -20, 15)
    ax.plot(T, logE, color=TEAL, lw=2, label="log storage modulus E'")
    ax.set_ylabel("log E' (Pa)"); ax.set_xlabel("Temperature (arb. scale)"); ax.set_xticks([])
    ax2 = ax.twinx(); ax2.spines["right"].set_visible(True)
    ax2.plot(T, td, color=ACCENT, lw=1.8, label="tan $\\delta$"); ax2.set_ylabel("tan $\\delta$")
    ax.annotate("glassy plateau", (-20, 9.25), fontsize=8.5, color=DEEP)
    ax.annotate("rubbery plateau", (140, 6.5), fontsize=8.5, color=DEEP)
    ax.annotate("glass-transition region", (60, 7.8), fontsize=8.5, color=DEEP)
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=False, loc="upper right", fontsize=8.5)
    ax.set_title("Idealized DMA temperature sweep of an amorphous polymer", fontsize=10)
    finish(f, TECH / "dma.png")


def fig_tma():
    f, ax = fig(); T = np.linspace(20, 200, 400)
    L = np.where(T < 100, 0.002 * (T - 20), 0.002 * 80 + 0.006 * (T - 100))
    ax.plot(T, L, color=TEAL, lw=2)
    ax.annotate("lower slope\n(glassy expansion)", (55, 0.07), (28, 0.28), fontsize=8.5, color=DEEP)
    ax.annotate("higher slope\n(above T$_g$)", (150, 0.46), (110, 0.22), fontsize=8.5, color=DEEP)
    ax.axvline(100, color=MUTED, ls=":", lw=1); ax.text(101, 0.02, "slope change (T$_g$ region)", fontsize=8.5, color=MUTED)
    ax.set_xlabel("Temperature (arb. scale)"); ax.set_ylabel("Dimension change (arb.)"); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("Idealized TMA expansion curve", fontsize=10)
    finish(f, TECH / "tma.png")


def fig_xrd():
    f, ax = fig(); x = np.linspace(5, 45, 2000)
    amorph = gau(x, 20, 5.5, 0.35)
    cryst = sum(gau(x, p, 0.35, a) for p, a in [(14.5, 0.5), (17.2, 1.0), (19.0, 0.7), (22.0, 0.55), (25.8, 0.3)])
    ax.plot(x, amorph + cryst + 0.03, color=TEAL, lw=1.4); ax.plot(x, amorph, color=MUTED, lw=1, ls="--")
    ax.annotate("sharp reflections from ordered (crystalline) regions", (17.2, 1.05), (22, 1.05), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.annotate("broad amorphous halo", (31, 0.1), fontsize=8.5, color=MUTED)
    ax.set_xlabel("2$\\theta$ (degrees)"); ax.set_ylabel("Intensity (arb.)"); ax.set_ylim(0, 1.3)
    ax.set_title("Idealized diffractogram of a semicrystalline polymer", fontsize=10)
    finish(f, TECH / "xrd.png")


def fig_bet():
    f, ax = fig(); p = np.linspace(0.005, 0.99, 400)
    ads = 40 * p**0.25 / (1 + 0) * 0.55 + 90 / (1 + np.exp(-(p - 0.72) / 0.05)) + 15 * p
    des = 40 * p**0.25 * 0.55 + 90 / (1 + np.exp(-(p - 0.58) / 0.04)) + 15 * p
    des = np.maximum(des, ads * 0 + 0)
    ax.plot(p, ads, color=TEAL, lw=2, label="adsorption"); ax.plot(p, np.where(p > 0.4, des, np.nan), color=ACCENT, lw=2, ls="--", label="desorption")
    ax.annotate("hysteresis loop\n(capillary condensation in mesopores)", (0.65, 70), (0.2, 100), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_xlabel("Relative pressure, p/p$_0$"); ax.set_ylabel("Quantity adsorbed (arb.)"); ax.set_yticks([]); ax.legend(frameon=False, loc="upper left")
    ax.set_title("Idealized gas-physisorption isotherm with hysteresis (IUPAC type IV-like)", fontsize=10)
    finish(f, TECH / "bet.png")


def fig_dls():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(9, 5.06))
    t = np.logspace(-6, -1, 300)
    for tau, c in [(2e-4, TEAL), (2e-3, ACCENT)]:
        a1.semilogx(t, np.exp(-2 * t / tau), color=c, lw=2, label="faster decay: smaller particles" if tau < 1e-3 else "slower decay: larger particles")
    a1.set_xlabel("Lag time (arb.)"); a1.set_ylabel("Autocorrelation (normalized)"); a1.legend(frameon=False, fontsize=8, loc="upper right"); a1.set_xticks([])
    a1.set_title("Correlation function", fontsize=10)
    d = np.logspace(0, 3, 300)
    a2.semilogx(d, gau(np.log10(d), 1.6, 0.18), color=TEAL, lw=2)
    a2.set_xlabel("Hydrodynamic diameter (arb. scale)"); a2.set_ylabel("Intensity-weighted fraction (arb.)"); a2.set_xticks([]); a2.set_yticks([])
    a2.set_title("Intensity-weighted size distribution", fontsize=10)
    finish(f, TECH / "dls.png")


def fig_poro():
    f, ax = fig(); d = np.logspace(-2, 2, 400); ld = np.log10(d)
    intr = 1 / (1 + np.exp((ld - 0.2) * 3.5))                    # rises as the diameter decreases
    extr = 0.6 + 0.4 / (1 + np.exp((ld - 0.9) * 3.5))            # lags behind; some mercury stays entrapped
    ax.semilogx(d, intr, color=TEAL, lw=2, label="intrusion")
    ax.semilogx(d, extr, color=ACCENT, lw=2, ls="--", label="extrusion (incomplete)")
    ax.invert_xaxis(); ax.set_xlabel("Pore diameter (arb. scale; pressure increases to the right)"); ax.set_ylabel("Cumulative intruded volume (arb.)")
    ax.set_xticks([]); ax.set_yticks([]); ax.legend(frameon=False, loc="upper left")
    ax.set_title("Idealized mercury-intrusion curve (hysteresis between intrusion and extrusion)", fontsize=10)
    finish(f, TECH / "porosimetry.png")


def fig_gpc():
    f, ax = fig(); v = np.linspace(8, 24, 800)
    y = gau(v, 15.5, 1.15, 1.0) * (1 + 0.15 * np.tanh((v - 15.5) / 3)) + 0.01
    ax.plot(v, y, color=TEAL, lw=2); ax.fill_between(v, 0, y, color=SOFT)
    ax.annotate("", (9, -0.12), (22.5, -0.12), arrowprops=dict(arrowstyle="<->", color=MUTED), annotation_clip=False)
    ax.text(9, -0.2, "larger molecules elute first", fontsize=8.5, color=DEEP); ax.text(22.5, -0.2, "smaller molecules later", fontsize=8.5, color=DEEP, ha="right")
    ax.set_xlabel("Elution volume (arb.)", labelpad=24); ax.set_ylabel("Detector response (arb.)"); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(0, 1.25)
    ax.set_title("Idealized SEC/GPC chromatogram of a polymer with a broad distribution", fontsize=10)
    finish(f, TECH / "gpc.png")


def fig_rheology():
    f, ax = fig(); w = np.logspace(-3, 3, 300); tau = 1.0
    Gp = (w * tau) ** 2 / (1 + (w * tau) ** 2); Gpp = (w * tau) / (1 + (w * tau) ** 2)
    ax.loglog(w, Gp, color=TEAL, lw=2, label="storage modulus G'"); ax.loglog(w, Gpp, color=ACCENT, lw=2, label="loss modulus G''")
    ax.legend(frameon=False, loc="lower right"); ax.set_xticks([]); ax.set_yticks([])
    ax.annotate("crossover", (1, 0.5), (0.04, 0.4), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_xlabel("Angular frequency (log, arb.)"); ax.set_ylabel("Modulus (log, arb.)")
    ax.set_title("Idealized frequency sweep of a viscoelastic liquid (single-relaxation-time Maxwell model)", fontsize=10)
    finish(f, TECH / "rheology.png")


def fig_tensile():
    f, ax = fig(); e = np.linspace(0, 1, 500)
    s = np.where(e < 0.04, 50 * e / 0.04 * 1.0, 0)
    s = np.interp(e, [0, 0.04, 0.07, 0.12, 0.45, 0.75, 0.9], [0, 50, 56, 40, 42, 55, 70])
    ax.plot(e, s, color=TEAL, lw=2.2); ax.plot(0.9, 70, "o", color=ACCENT)
    ax.annotate("initial slope relates to\nmodulus (stiffness)", (0.02, 25), (0.18, 12), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.annotate("yield point", (0.07, 56), (0.14, 63), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.annotate("break\n(elongation at break)", (0.9, 70), (0.55, 62), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_xlabel("Strain (arb.)"); ax.set_ylabel("Stress (arb.)"); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(0, 80)
    ax.set_title("Idealized engineering stress-strain curve of a ductile polymer", fontsize=10)
    finish(f, TECH / "tensile.png")


def fig_contact():
    f, axs = plt.subplots(1, 2, figsize=(9, 5.06))
    for ax, th, name in [(axs[0], 50, "smaller contact angle\n(more wettable surface)"), (axs[1], 110, "larger contact angle\n(less wettable surface)")]:
        a = np.deg2rad(th); R = 1.0 / np.sin(a); cy = -R * np.cos(a)
        t = np.linspace(np.pi / 2 - a, np.pi / 2 + a, 200)
        ax.fill_between(R * np.cos(t), 0, R * np.sin(t) + cy, color="#BFE3F0", ec=TEAL, lw=2)
        ax.axhline(0, color=TEXT, lw=2.5)
        xc = R * np.sin(a)
        ax.add_patch(Arc((xc, 0), 0.9, 0.9, theta1=180 - th, theta2=180, color=ACCENT, lw=2))
        ax.text(xc - 0.62, 0.1, "$\\theta$", color=ACCENT, fontsize=13)
        ax.set_xlim(-2, 2.4); ax.set_ylim(-0.3, 1.9 if th > 90 else 1.0); ax.set_aspect("equal"); gray_axes(ax)
        ax.set_title(name, fontsize=9.5, color=TEXT)
    f.suptitle("Sessile-drop profiles (liquid on a solid surface)", fontsize=10)
    finish(f, TECH / "contact_angle.png")


# ---------- tutorial illustrations ----------
def fig_t_scale():
    f, ax = fig(); img = porous_surface(); ax.imshow(img, cmap="gray"); gray_axes(ax)
    ax.plot([60, 200], [380, 380], color="#FACC15", lw=3)
    ax.add_patch(Rectangle((60, 392), 140, 8, color="white")); ax.text(130, 412, "image scale bar", ha="center", color="white", fontsize=8.5)
    ax.text(130, 366, "line drawn along the scale bar", ha="center", color="#FACC15", fontsize=8.5)
    box = dict(boxstyle="round,pad=0.5", fc="white", ec=TEAL)
    ax.text(250, 80, "Set Scale (schematic of the dialog contents)\nDistance in pixels:  measured from the line\nKnown distance:  value printed on the scale bar\nUnit of length:  as printed on the scale bar", fontsize=8.5, bbox=box, va="top", color=TEXT)
    ax.set_title("Calibrating an image: draw a line on the scale bar, then enter its known length", fontsize=10)
    finish(f, TUT / "imagej_scale.png")


def fig_t_threshold():
    f, axs = plt.subplots(1, 3, figsize=(9, 3.4)); img = porous_surface(300)
    axs[0].imshow(img, cmap="gray"); axs[0].set_title("1. 8-bit grayscale", fontsize=9); gray_axes(axs[0])
    axs[1].hist(img.ravel(), bins=60, color=GREEN); axs[1].axvline(0.42, color=ACCENT, lw=2)
    axs[1].set_title("2. choose a threshold", fontsize=9); axs[1].set_xticks([]); axs[1].set_yticks([]); axs[1].text(0.43, axs[1].get_ylim()[1] * 0.8, " threshold", color=ACCENT, fontsize=8)
    axs[2].imshow(img < 0.42, cmap="gray"); axs[2].set_title("3. binary mask (pores white)", fontsize=9); gray_axes(axs[2])
    f.suptitle("Thresholding workflow (the result depends on the chosen threshold)", fontsize=10)
    finish(f, TUT / "imagej_threshold.png")


def fig_t_nmr():
    f, axs = plt.subplots(1, 2, figsize=(9, 3.8), sharey=True); x = np.linspace(0, 8, 4000)
    peaks = gau(x, 2.0, 0.05, 1.0) + gau(x, 4.0, 0.05, 0.7) + gau(x, 6.0, 0.05, 0.5)
    base = 0.25 * np.exp(-((x - 3) / 2.5) ** 2) + 0.05 * x / 8
    disp = 0.35 * (x - 2.0) / ((x - 2.0) ** 2 + 0.02) * 0.05 + 0.35 * (x - 4.0) / ((x - 4.0) ** 2 + 0.02) * 0.04
    axs[0].plot(x, peaks + base + disp, color=ACCENT, lw=1.2); axs[0].set_title("before: baseline roll and phase distortion", fontsize=9)
    axs[1].plot(x, peaks, color=TEAL, lw=1.2); axs[1].set_title("after: phase and baseline corrected", fontsize=9)
    for a in axs:
        a.set_xlim(8, 0); a.set_xticks([]); a.set_yticks([]); a.set_xlabel("Chemical shift (ppm, arb.)")
    f.suptitle("Idealized NMR processing steps", fontsize=10)
    finish(f, TUT / "nmr_processing.png")


def fig_t_peakfit():
    f, ax = fig(); x = np.linspace(1500, 1800, 800)
    comps = [(1620, 14, 0.5), (1685, 12, 0.9), (1735, 11, 0.4)]
    base = 0.05 + 0.0002 * (x - 1500) * 0.1
    data = base + sum(lor(x, c, w, a) for c, w, a in comps) + rng.normal(0, 0.008, x.size)
    ax.plot(x, data, ".", ms=2.5, color=MUTED, label="measured (schematic noise)")
    for c, w, a in comps:
        ax.plot(x, base + lor(x, c, w, a), color=GREEN, lw=1.2)
    ax.plot(x, base + sum(lor(x, c, w, a) for c, w, a in comps), color=TEAL, lw=2, label="sum of fitted components")
    ax.set_xlim(1800, 1500); ax.set_xlabel("Wavenumber (cm$^{-1}$)"); ax.set_ylabel("Absorbance (arb.)"); ax.legend(frameon=False)
    ax.set_title("Peak fitting: overlapping bands described by several components", fontsize=10)
    finish(f, TUT / "origin_peakfit.png")


def fig_t_level():
    f, axs = plt.subplots(1, 2, figsize=(9, 4)); n = 150; yy, xx = np.mgrid[0:n, 0:n]
    h = blur(rng.standard_normal((n, n)), 3) * 1.2 + 0.05 * xx + 0.03 * yy
    plane = np.polyfit(np.c_[xx.ravel(), yy.ravel(), np.ones(n * n)].T[0], h.ravel(), 1)  # noqa: F841 (illustrative)
    A = np.c_[xx.ravel(), yy.ravel(), np.ones(n * n)]; coef = np.linalg.lstsq(A, h.ravel(), rcond=None)[0]
    lev = h - (A @ coef).reshape(n, n)
    axs[0].imshow(h, cmap="PuBu"); axs[0].set_title("raw scan: sample tilt dominates", fontsize=9)
    axs[1].imshow(lev, cmap="PuBu"); axs[1].set_title("after plane levelling", fontsize=9)
    for a in axs: gray_axes(a)
    f.suptitle("Why levelling matters before measuring roughness", fontsize=10)
    finish(f, TUT / "gwyddion_level.png")


def fig_t_tg():
    f, ax = fig(); T = np.linspace(40, 120, 600); y = 0.55 - 0.35 / (1 + np.exp(-(T - 80) / 3))
    ax.plot(T, y, color=TEAL, lw=2)
    ax.plot([40, 80], [0.55] * 2, color=MUTED, ls=":"); ax.plot([80, 120], [0.2] * 2, color=MUTED, ls=":")
    ax.axvline(80, color=ACCENT, ls="--", lw=1)
    ax.annotate("midpoint (half-height) T$_g$", (80, 0.375), (88, 0.47), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.annotate("onset", (72.5, 0.53), (50, 0.35), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.annotate("endset", (88, 0.22), (95, 0.1), fontsize=8.5, color=DEEP, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_xlabel("Temperature (arb. scale)"); ax.set_ylabel("Heat flow (exo up, arb.)"); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("A glass transition can be reported as onset, midpoint or endset - always state which", fontsize=10)
    finish(f, TUT / "thermal_tg.png")


def fig_t_bet():
    f, ax = fig(); p = np.linspace(0.02, 0.45, 100); y = 0.4 + 6.0 * p + rng.normal(0, 0.05, p.size)
    ax.plot(p, y, ".", color=MUTED, ms=4); sel = (p >= 0.05) & (p <= 0.30)
    ax.plot(p[sel], y[sel], "o", color=TEAL, ms=4); ax.axvspan(0.05, 0.30, color=SOFT, alpha=0.7)
    ax.text(0.175, 0.5, "range often used for the linear fit\n(select it with the criteria in ISO 9277 / IUPAC)", ha="center", fontsize=8.5, color=DEEP)
    ax.set_xlabel("p/p$_0$"); ax.set_ylabel("p / [V (p$_0$ - p)]  (arb.)"); ax.set_yticks([])
    ax.set_title("BET transform: a linear region gives monolayer capacity (schematic)", fontsize=10)
    finish(f, TUT / "bet_linear.png")


if __name__ == "__main__":
    for fn in [fig_sem, fig_tem, fig_afm, fig_optical, fig_ftir, fig_raman, fig_uvvis, fig_nmr, fig_xps, fig_eds, fig_dsc, fig_tga,
               fig_dma, fig_tma, fig_xrd, fig_bet, fig_dls, fig_poro, fig_gpc, fig_rheology, fig_tensile, fig_contact,
               fig_t_scale, fig_t_threshold, fig_t_nmr, fig_t_peakfit, fig_t_level, fig_t_tg, fig_t_bet]:
        fn()
        print("ok", fn.__name__)
