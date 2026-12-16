"""Tilføjer et B-felt-afsnit (magnetiske felter) i bunden af FY-lys-elektro-magnetiske-felter.odp.

Kør:  python3 byg_b_felter.py [<ind.odp> [<ud.odp>]]
Standard:
  ind: _praesentationer/fysik/emner-a/FY-lys-elektro-magnetiske-felter.odp   (røres ikke)
  ud:  _praesentationer/fysik/emner-a/FY-lys-elektro-magnetiske-felter-ny.odp
Figurer og formler (PNG, matplotlib) skrives til _praesentationer/fysik/emner-a/_byg/b-felter/.

Stilen kopieres fra deckets egne E-felt-slides (gr14/gr15/gr16/gr17/gr18/gr20/gr21, T1/T14/...),
omdøbt med præfikset "B", så nye slides ser ens ud og ikke afhænger af senere håndrettelser.
Klik: ooo-entrance-appear on-click (samme som resten af decket).
Opgaver: opgaven står fra start -> klik 1 formler -> klik 2 formlerne på opgaven -> klik 3 løsning.
"""
import os, re, sys, zipfile, hashlib, struct, math, random
from xml.sax.saxutils import escape
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, Rectangle, Polygon, FancyBboxPatch, Arc
plt.rcParams["mathtext.fontset"] = "stix"
plt.rcParams["font.family"] = "Liberation Sans"

HER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HER, "..", ".."))
MAPPE = os.path.join(REPO, "_praesentationer", "fysik", "emner-a")
BYG = os.path.join(MAPPE, "_byg", "b-felter"); os.makedirs(BYG, exist_ok=True)
standard = [os.path.join(MAPPE, "FY-lys-elektro-magnetiske-felter.odp"),
            os.path.join(MAPPE, "FY-lys-elektro-magnetiske-felter-ny.odp")]
ind, ud = (sys.argv[1:] + standard[len(sys.argv) - 1:])[:2]
assert os.path.abspath(ind) != os.path.abspath(ud), "skriv ikke oven i originalen"

VIDEO1 = "https://www.youtube.com/watch?v=dFT7-_s0jh0"
VIDEO2 = "https://www.youtube.com/watch?v=nfSJ62mzKyY"

SORT, BLAA, ROED, GROEN, GRAA, ORANGE = "#222222", "#1d4ed8", "#c0392b", "#2e7d32", "#6b7280", "#c2410c"
NORD, SYD = "#d64541", "#3b6fb6"     # magnetfarver: N rød, S blå

# ================================================================ figurer
def gem(fig, navn):
    sti = os.path.join(BYG, navn + ".png")
    fig.savefig(sti, dpi=200, bbox_inches="tight", pad_inches=0.05, transparent=False, facecolor="white")
    plt.close(fig)
    return sti

def pil(ax, x0, y0, x1, y1, farve=SORT, lw=2.5, ms=18, **kw):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms,
                                 color=farve, lw=lw, shrinkA=0, shrinkB=0, **kw))

def kryds_felt(ax, x0, x1, y0, y1, d=0.6, farve=BLAA, s=9):
    for x in np.arange(x0 + d / 2, x1, d):
        for y in np.arange(y0 + d / 2, y1, d):
            ax.plot(x, y, marker="x", ms=s, mew=1.6, color=farve, alpha=0.55)

def fig_stangmagnet():
    """Feltlinjer for en stangmagnet: to 'magnetiske ladninger' (+N, -S) – godt billede udenfor magneten."""
    a, L, H = 1.0, 2.6, 0.7
    def B(x, y):
        bx = by = 0.0
        for xq, q in ((a, 1), (-a, -1)):
            dx, dy = x - xq, y - y * 0 - 0
            r3 = (dx * dx + y * y) ** 1.5 + 1e-9
            bx += q * dx / r3; by += q * y / r3
        return bx, by
    fig, ax = plt.subplots(figsize=(8, 5.6))
    ax.set_xlim(-4.2, 4.2); ax.set_ylim(-2.9, 2.9); ax.set_aspect("equal"); ax.axis("off")
    for k in range(-7, 8):
        if k == 0:
            continue
        th = k * math.pi / 8           # startvinkler omkring N-polen
        x, y = a + 0.08 * math.cos(th), 0.08 * math.sin(th)
        xs, ys = [x], [y]
        for _ in range(4000):
            bx, by = B(x, y); n = math.hypot(bx, by)
            x += 0.01 * bx / n; y += 0.01 * by / n
            xs.append(x); ys.append(y)
            if math.hypot(x + a, y) < 0.08 or abs(x) > 4.5 or abs(y) > 3.2:
                break
        xs, ys = np.array(xs), np.array(ys)
        ude = ~((np.abs(xs) < L / 2) & (np.abs(ys) < H / 2))
        ax.plot(np.where(ude, xs, np.nan), np.where(ude, ys, np.nan), color=GRAA, lw=1.4)
        # pil midt på linjen (kun dem der er synlige udenfor)
        idx = [i for i in range(len(xs)) if ude[i]]
        if len(idx) > 40:
            i = idx[len(idx) // 2]
            pil(ax, xs[i], ys[i], xs[i + 3], ys[i + 3], GRAA, lw=1.4, ms=14)
    for th in (math.pi - math.pi / 8, math.pi + math.pi / 8, math.pi - math.pi / 4, math.pi + math.pi / 4):
        x, y = -a + 0.08 * math.cos(th), 0.08 * math.sin(th)      # baglæns fra S ud mod venstre
        xs, ys = [x], [y]
        for _ in range(4000):
            bx, by = B(x, y); n = math.hypot(bx, by)
            x -= 0.01 * bx / n; y -= 0.01 * by / n
            xs.append(x); ys.append(y)
            if abs(x) > 4.5 or abs(y) > 3.2:
                break
        ax.plot(xs, ys, color=GRAA, lw=1.4)
        i = len(xs) // 2
        pil(ax, xs[i], ys[i], xs[i - 3], ys[i - 3], GRAA, lw=1.4, ms=14)
    ax.add_patch(Rectangle((0, -H / 2), L / 2, H, color=NORD, zorder=3))
    ax.add_patch(Rectangle((-L / 2, -H / 2), L / 2, H, color=SYD, zorder=3))
    ax.text(L / 4, 0, "N", color="white", fontsize=26, fontweight="bold", ha="center", va="center", zorder=4)
    ax.text(-L / 4, 0, "S", color="white", fontsize=26, fontweight="bold", ha="center", va="center", zorder=4)
    return gem(fig, "stangmagnet")

def fig_spin():
    fig, ax = plt.subplots(figsize=(10, 4.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.2); ax.set_aspect("equal"); ax.axis("off")
    # 1) elektronen som lille magnet
    for x, op in ((0.9, True), (2.4, False)):
        ax.add_patch(Circle((x, 2.2), 0.5, color="#93c5fd", ec=BLAA, lw=2))
        ax.text(x, 2.2, r"$e^{-}$", fontsize=18, ha="center", va="center", color=BLAA)
        if op:
            pil(ax, x, 1.2, x, 3.3, ROED, lw=3, ms=24)
        else:
            pil(ax, x, 3.2, x, 1.1, ROED, lw=3, ms=24)
        ax.text(x, 0.55, "spin op" if op else "spin ned", ha="center", fontsize=15)
    ax.text(1.65, 3.85, "elektronen er en lille magnet", ha="center", fontsize=15, fontweight="bold")
    # 2) par
    def kasse(x, y, pile):
        ax.add_patch(Rectangle((x, y), 0.8, 0.9, fill=False, ec=SORT, lw=1.8))
        if pile == "op":
            pil(ax, x + 0.4, y + 0.12, x + 0.4, y + 0.8, ROED, lw=2.4, ms=16)
        elif pile == "par":
            pil(ax, x + 0.27, y + 0.12, x + 0.27, y + 0.8, ROED, lw=2.4, ms=16)
            pil(ax, x + 0.53, y + 0.8, x + 0.53, y + 0.12, ROED, lw=2.4, ms=16)
    kasse(3.8, 1.75, "par")
    ax.text(4.2, 3.85, "par", ha="center", fontsize=15, fontweight="bold")
    ax.text(4.2, 1.05, "ophæver\nhinanden", ha="center", va="center", fontsize=14)
    # 3) jern 3d
    ax.text(7.55, 3.85, "jern: 3d-elektroner", ha="center", fontsize=15, fontweight="bold")
    for i, t in enumerate(["par", "op", "op", "op", "op"]):
        kasse(5.55 + i * 0.8, 1.75, t)
    ax.text(7.55, 1.05, "4 uparrede elektroner\n→ jernatomet er en lille magnet", ha="center", va="center", fontsize=14)
    return gem(fig, "spin")

def jitter_gitter(nx, ny, w, h, rnd):
    P = np.zeros((nx + 1, ny + 1, 2))
    for i in range(nx + 1):
        for j in range(ny + 1):
            x, y = i * w / nx, j * h / ny
            if 0 < i < nx: x += rnd.uniform(-0.3, 0.3) * w / nx
            if 0 < j < ny: y += rnd.uniform(-0.3, 0.3) * h / ny
            P[i, j] = (x, y)
    return P

def fig_domaener():
    rnd = random.Random(7)
    nx, ny, w, h = 5, 3, 5.0, 3.0
    P = jitter_gitter(nx, ny, w, h, rnd)
    vinkler = [rnd.uniform(0, 2 * math.pi) for _ in range(nx * ny)]
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.3))
    for k, ax in enumerate(axs):
        ax.set_xlim(-0.2, 5.2); ax.set_ylim(-0.95, 3.75); ax.set_aspect("equal"); ax.axis("off")
        for i in range(nx):
            for j in range(ny):
                poly = [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]]
                ax.add_patch(Polygon(poly, closed=True, fc="#e5e7eb" if (i + j) % 2 else "#f3f4f6", ec=SORT, lw=1.6))
                cx, cy = np.mean(poly, axis=0)
                v = vinkler[i * ny + j] if k == 0 else 0.0
                dx, dy = 0.33 * math.cos(v), 0.33 * math.sin(v)
                pil(ax, cx - dx, cy - dy, cx + dx, cy + dy, ROED, lw=2.4, ms=16)
        if k == 0:
            ax.text(2.5, 3.35, "Umagnetiseret jern", ha="center", fontsize=16, fontweight="bold")
            ax.text(2.5, -0.6, "domænerne peger hver sin vej", ha="center", fontsize=14)
        else:
            ax.text(2.5, 3.35, "I et ydre magnetfelt", ha="center", fontsize=16, fontweight="bold")
            pil(ax, 0.6, -0.55, 4.4, -0.55, BLAA, lw=3, ms=22)
            ax.text(4.55, -0.55, "B", color=BLAA, fontsize=18, fontweight="bold", va="center")
    return gem(fig, "domaener")

def fig_lorentz():
    fig, ax = plt.subplots(figsize=(6.4, 5.2))
    ax.set_xlim(0, 6.4); ax.set_ylim(-0.9, 5.2); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0.1, 0.1), 6.2, 5.0, fill=False, ec=GRAA, lw=1))
    kryds_felt(ax, 0.1, 6.3, 0.1, 5.1, d=0.75)
    ax.add_patch(Circle((2.6, 2.1), 0.38, color="#fca5a5", ec=ROED, lw=2, zorder=4))
    ax.text(2.6, 2.1, "+", fontsize=24, ha="center", va="center", color=ROED, zorder=5, fontweight="bold")
    pil(ax, 3.0, 2.1, 5.2, 2.1, SORT, lw=3, ms=24); ax.text(5.3, 2.1, "v", fontsize=24, style="italic", va="center")
    pil(ax, 2.6, 2.5, 2.6, 4.4, GROEN, lw=3, ms=24); ax.text(2.8, 4.25, "F", fontsize=24, style="italic", color=GROEN)
    ax.text(3.2, -0.35, "B ind i skærmen (×)", fontsize=15, color=BLAA, ha="center", va="top")
    return gem(fig, "lorentz")

def fig_hoejrehaand():
    """Perspektiv: skærmen = x-y-planen (gråt gitter), gulvet bagud (blåt gitter) bærer pegefingeren.
    Tommel (v eller I) mod højre, pegefinger (B) ind i skærmen, langefinger (F) op.  x × (−z) = +y."""
    P = lambda x, y, d: (x + 0.62 * d, y + 0.42 * d)
    fig, ax = plt.subplots(figsize=(7.0, 5.8))
    ax.set_xlim(-0.9, 6.2); ax.set_ylim(-1.1, 5.6); ax.set_aspect("equal"); ax.axis("off")
    W, Hh, D = 3.6, 3.4, 3.0
    for p0, p1 in ((P(0, Hh, 0), P(0, Hh, D)), (P(0, 0, D), P(0, Hh, D)), (P(W, 0, D), P(W, Hh, D)), (P(0, Hh, D), P(W, Hh, D))):
        ax.plot(*zip(p0, p1), color=GRAA, lw=0.9, ls=":", zorder=1)
    ax.add_patch(Rectangle(P(0, 0, 0), W, Hh, fc="#f8fafc", ec=GRAA, lw=1.2, alpha=0.5, zorder=2))
    for t in np.linspace(0, 1, 7):
        ax.plot([W * t, W * t], [0, Hh], color="#cbd5e1", lw=0.8, zorder=2)
        ax.plot([0, W], [Hh * t, Hh * t], color="#cbd5e1", lw=0.8, zorder=2)
    ax.text(W - 0.08, Hh - 0.12, "skærmen", fontsize=12, color=GRAA, ha="right", va="top", zorder=3)
    ax.add_patch(Polygon([P(0, 0, 0), P(W, 0, 0), P(W, 0, D), P(0, 0, D)], closed=True, fc="#bfdbfe", ec=BLAA, lw=0.8, alpha=0.45, zorder=3))
    for t in np.linspace(0, 1, 7):
        ax.plot(*zip(P(W * t, 0, 0), P(W * t, 0, D)), color="#60a5fa", lw=0.9, zorder=3)
        ax.plot(*zip(P(0, 0, D * t), P(W, 0, D * t)), color="#60a5fa", lw=0.9, zorder=3)
    pil(ax, *P(0, 0, 0), *P(W + 0.4, 0, 0), ROED, lw=4, ms=28, zorder=5)
    pil(ax, *P(0, 0, 0), *P(0, Hh + 0.4, 0), GROEN, lw=4, ms=28, zorder=5)
    pil(ax, *P(0, 0, 0), *P(0, 0, D), BLAA, lw=4, ms=28, zorder=5)
    ax.plot(0, 0, "o", color=SORT, ms=6, zorder=5)
    ax.text(W + 0.5, -0.25, "tommelfinger\nv (eller I)", color=ROED, fontsize=14, ha="center", va="top")
    bx, by = P(0, 0, D)
    ax.text(bx + 0.15, by + 0.05, "pegefinger: B\n(ind i skærmen)", color=BLAA, fontsize=14, ha="left", va="bottom")
    ax.text(-0.15, Hh + 0.5, "langefinger: F", color=GROEN, fontsize=14, ha="right", va="bottom")
    return gem(fig, "hoejrehaand")

def fig_leder(navn="leder", kompas=False, r_txt=None):
    """Set ovenfra: strømmen ud af skærmen (•) -> feltlinjer mod uret (højrehåndsgrebet)."""
    fig, ax = plt.subplots(figsize=(5.6, 5.6))
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect("equal"); ax.axis("off")
    for r in (0.9, 1.6, 2.4):
        ax.add_patch(Circle((0, 0), r, fill=False, ec=BLAA, lw=1.8))
        for t in (0.25 * math.pi, 1.25 * math.pi):       # pile mod uret
            x, y = r * math.cos(t), r * math.sin(t)
            tx, ty = -math.sin(t), math.cos(t)
            pil(ax, x - 0.12 * tx, y - 0.12 * ty, x + 0.12 * tx, y + 0.12 * ty, BLAA, lw=1.8, ms=18)
    ax.add_patch(Circle((0, 0), 0.32, color="#fde68a", ec=SORT, lw=2, zorder=4))
    ax.plot(0, 0, "o", color=SORT, ms=7, zorder=5)
    ax.text(0.42, -0.42, "I ud af\nskærmen", fontsize=12, va="top")
    if kompas:
        cx, cy = 1.6 * math.cos(-0.25 * math.pi + 0.0), 1.6 * math.sin(-0.25 * math.pi)
        cx, cy = 0.0, -1.6
        ax.add_patch(Circle((cx, cy), 0.42, color="white", ec=SORT, lw=1.6, zorder=6))
        ax.add_patch(Polygon([(cx - 0.33, cy), (cx, cy + 0.08), (cx, cy - 0.08)], color=SYD, zorder=7))
        ax.add_patch(Polygon([(cx + 0.33, cy), (cx, cy + 0.08), (cx, cy - 0.08)], color=NORD, zorder=7))
    if r_txt:
        ax.annotate("", xy=(-1.6, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="<->", color=SORT, lw=1.4))
        ax.text(-0.8, 0.12, r_txt, fontsize=15, ha="center", style="italic")
    ax.text(-2.95, 2.75, "set ovenfra", fontsize=12, color=GRAA)
    return gem(fig, navn)

def fig_opg1():
    fig, ax = plt.subplots(figsize=(6, 4.4))
    ax.set_xlim(0, 6); ax.set_ylim(0, 4.4); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((1.6, 0.6), 2.8, 3.2, fc="#eef2ff", ec=BLAA, lw=1.2))
    kryds_felt(ax, 1.6, 4.4, 0.6, 3.8, d=0.7)
    ax.plot([0.2, 5.8], [2.2, 2.2], color=ORANGE, lw=5, solid_capstyle="round", zorder=3)
    pil(ax, 4.7, 2.2, 5.6, 2.2, SORT, lw=2.5, ms=22); ax.text(5.15, 2.45, "I", fontsize=20, style="italic")
    ax.annotate("", xy=(1.6, 0.25), xytext=(4.4, 0.25), arrowprops=dict(arrowstyle="<->", lw=1.4))
    ax.text(3.0, -0.15, "L = 5,0 cm", ha="center", fontsize=14)
    ax.text(3.0, 4.0, "B = 0,080 T (×)", ha="center", fontsize=14, color=BLAA)
    return gem(fig, "opg1")

def fig_opg2():
    fig, ax = plt.subplots(figsize=(6, 4.6))
    ax.set_xlim(0, 6); ax.set_ylim(0, 4.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((2.0, 0.2), 3.8, 4.2, fc="#eef2ff", ec=BLAA, lw=1.2))
    kryds_felt(ax, 2.0, 5.8, 0.2, 4.4, d=0.7)
    y0, r = 3.4, 2.6
    ax.plot([0.3, 2.0], [y0, y0], color=SORT, lw=1.6, ls="--")
    t = np.linspace(math.pi / 2, math.pi / 2 - 1.15, 60)             # bøjer nedad (med uret)
    ax.plot(2.0 + r * np.cos(t), y0 - r + r * np.sin(t), color=SORT, lw=1.6, ls="--")
    ax.add_patch(Circle((0.7, y0), 0.26, color="#93c5fd", ec=BLAA, lw=1.8, zorder=4))
    ax.text(0.7, y0, "−", fontsize=18, ha="center", va="center", color=BLAA, zorder=5)
    pil(ax, 1.0, y0 + 0.45, 1.9, y0 + 0.45, SORT, lw=2.4, ms=20); ax.text(1.35, y0 + 0.6, "v", fontsize=18, style="italic")
    ax.text(3.9, 4.0, "B = 2,0 mT (×)", ha="center", fontsize=14, color=BLAA)
    ax.text(3.9, 0.45, "?", fontsize=22, ha="center", color=ORANGE)
    return gem(fig, "opg2")

def fig_video(navn, titel, under):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.set_xlim(0, 16); ax.set_ylim(0, 9); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.2, 0.2), 15.6, 8.6, boxstyle="round,pad=0,rounding_size=0.5", fc="#0f172a", ec="none"))
    ax.add_patch(FancyBboxPatch((6.3, 3.6), 3.4, 2.4, boxstyle="round,pad=0,rounding_size=0.6", fc="#e11d48", ec="none"))
    ax.add_patch(Polygon([(7.5, 4.2), (7.5, 5.4), (8.6, 4.8)], color="white"))
    ax.text(8, 7.4, titel, color="white", fontsize=20, ha="center", va="center", fontweight="bold")
    ax.text(8, 2.2, under, color="#cbd5e1", fontsize=14, ha="center", va="center")
    ax.text(8, 1.1, "klik for at åbne på YouTube", color="#94a3b8", fontsize=12, ha="center", va="center")
    fig.subplots_adjust(0, 0, 1, 1)
    sti = os.path.join(BYG, navn + ".png")
    fig.savefig(sti, dpi=200, transparent=True)
    plt.close(fig)
    return sti

# ================================================================ formler som PNG
FDPI = 200
CM_PR_PX = 2.54 / FDPI
def formel(navn, s, farve=SORT, fs=24):
    fig = plt.figure(figsize=(30, 3), dpi=FDPI)
    fig.text(0, 0.4, s, fontsize=fs, color=farve, va="baseline", ha="left")
    sti = os.path.join(BYG, "f_" + navn + ".png")
    fig.savefig(sti, dpi=FDPI, bbox_inches="tight", pad_inches=0.04, transparent=True)
    plt.close(fig)
    return sti

# ================================================================ ODF-hjælpere
def img_size(sti):
    with open(sti, "rb") as f:
        f.read(16); return struct.unpack(">II", f.read(8))

billeder = {}
def pic(sti):
    if sti not in billeder:
        h = hashlib.md5(open(sti, "rb").read()).hexdigest()[:16].upper()
        billeder[sti] = f"Pictures/bfelt_{h}.png"


    return billeder[sti]

ID = [0]
def nid():
    ID[0] += 1; return f"bf{ID[0]}"

def idattr(fid):
    return f' xml:id="{fid}" draw:id="{fid}"' if fid else ""

# tekststile: navn -> (normal, fed). Kopieret fra deckets egne stile (se STILKOPI nederst).
TS = {"krop": ("BT14", "BT15"), "lille": ("BT17", "BT25"), "opg": ("BT30", "BT20"), "fed16": ("BT3", "BT2")}

def spans(t, st="krop"):
    """**fed**, _{sænket} og ^{hævet} -> text:span'er."""
    norm, fed = TS[st]
    ud = []
    for i, d in enumerate(re.split(r"\*\*", t)):
        s = fed if i % 2 else norm
        for del_ in re.split(r"(_\{[^}]*\}|\^\{[^}]*\})", d):
            if not del_:
                continue
            if del_.startswith("_{"):
                ud.append(f'<text:span text:style-name="{s}sub">{escape(del_[2:-1])}</text:span>')
            elif del_.startswith("^{"):
                ud.append(f'<text:span text:style-name="{s}sup">{escape(del_[2:-1])}</text:span>')
            else:
                ud.append(f'<text:span text:style-name="{s}">{escape(del_)}</text:span>')
    return "".join(ud)

def p(t, st="krop", pst="BP10"):
    return f'<text:p text:style-name="{pst}">{spans(t, st)}</text:p>'

def pk(t, st="krop"):          # punkt med hængende indrykning
    return p("• " + t, st, "BP12")

def link(tekst, url, st="krop"):
    n, f = TS[st]
    return (f'<text:p text:style-name="BP10"><text:a xlink:href="{url}" xlink:type="simple">'
            f'<text:span text:style-name="{f}">{escape(tekst)}</text:span></text:a></text:p>')

BOKS = {"ingen": ("Bgr14", "BP8"), "blaa": ("Bgr21", "BP15"), "orange": ("Bgr18", "BP13"),
        "lysgroen": ("Bgr20", "BP20"), "groen": ("Bgr17", "BP11")}

def tekstboks(x, y, w, h, indhold, boks="ingen", fid=None):
    gs, ps = BOKS[boks]
    return (f'<draw:frame draw:style-name="{gs}" draw:text-style-name="{ps}"{idattr(fid)} draw:layer="layout" '
            f'svg:width="{w:.3f}cm" svg:height="{h:.3f}cm" svg:x="{x:.3f}cm" svg:y="{y:.3f}cm">'
            f'<draw:text-box>{indhold}</draw:text-box></draw:frame>')

def billede(sti, x, y, w, h, fid=None, centrer=True, url=None):
    iw, ih = img_size(sti)
    f = min(w / iw, h / ih)
    bw, bh = iw * f, ih * f
    if centrer:
        x, y = x + (w - bw) / 2, y + (h - bh) / 2
    klik = ""
    if url:
        klik = (f'<office:event-listeners><presentation:event-listener script:event-name="dom:click" '
                f'presentation:action="show" xlink:href="{url}" xlink:type="simple" xlink:show="embed" '
                f'xlink:actuate="onRequest"/></office:event-listeners>')
    return (f'<draw:frame draw:style-name="Bgr16" draw:text-style-name="BP8"{idattr(fid)} draw:layer="layout" '
            f'svg:width="{bw:.3f}cm" svg:height="{bh:.3f}cm" svg:x="{x:.3f}cm" svg:y="{y:.3f}cm">'
            f'<draw:image xlink:href="{pic(sti)}" xlink:type="simple" xlink:show="embed" xlink:actuate="onLoad" '
            f'draw:mime-type="image/png"><text:p/></draw:image>{klik}</draw:frame>')

def fbillede(sti, x, y, fid=None, k=0.62):
    """Formel i fast skala. Returnerer (xml, bredde, højde) i cm."""
    iw, ih = img_size(sti)
    w, h = iw * CM_PR_PX * k, ih * CM_PR_PX * k
    return billede(sti, x, y, w, h, fid, centrer=False), w, h

def overskrift(t, w=25.6):
    return (tekstboks(1.2, 0.55, w, 1.4, f'<text:p text:style-name="BP7"><text:span text:style-name="BT1">{escape(t)}</text:span></text:p>')
            + '<draw:rect draw:style-name="Bgr15" draw:text-style-name="BP9" draw:layer="layout" svg:width="3cm" '
              'svg:height="0.13cm" svg:x="1.3cm" svg:y="2cm"><text:p/></draw:rect>')

def anim(trin):
    ud = []
    for ids in trin:
        par = []
        for i, fid in enumerate(ids):
            typ = "on-click" if i == 0 else "with-previous"
            par.append(f'<anim:par smil:begin="0s" smil:fill="hold" presentation:node-type="{typ}" '
                       f'presentation:preset-class="entrance" presentation:preset-id="ooo-entrance-appear">'
                       f'<anim:set smil:begin="0s" smil:dur="0.001s" smil:fill="hold" smil:targetElement="{fid}" '
                       f'smil:attributeName="visibility" smil:to="visible"/></anim:par>')
        ud.append(f'<anim:par smil:begin="next"><anim:par smil:begin="0s">{"".join(par)}</anim:par></anim:par>')
    return ('<anim:par presentation:node-type="timing-root"><anim:seq presentation:node-type="main-sequence">'
            + "".join(ud) + "</anim:seq></anim:par>")

# ================================================================ læs decket
zin = zipfile.ZipFile(ind)
c = zin.read("content.xml").decode("utf-8")
sider_foer = len(re.findall(r"<draw:page ", c))
sidste = re.findall(r"<draw:page .*?</draw:page>", c, re.S)[-1]
NOTE_SKABELON = re.search(r"<presentation:notes.*?</presentation:notes>", sidste, re.S).group(0)

sider = []
def note(n, t):
    s = re.sub(r'draw:page-number="\d+"', f'draw:page-number="{n}"', NOTE_SKABELON)
    return re.sub(r"<draw:text-box>.*?</draw:text-box>",
                  "<draw:text-box>" + "".join(f"<text:p>{escape(x)}</text:p>" for x in t.split("\n")) + "</draw:text-box>",
                  s, flags=re.S)

def side(indhold, notetekst, trin=None, sektion=False):
    n = sider_foer + len(sider) + 1
    stil = "Bdp3" if sektion else "Bdp1"
    sider.append(f'<draw:page draw:name="page{n}" draw:style-name="{stil}" draw:master-page-name="Default">'
                 f'{indhold}{anim(trin) if trin else ""}{note(n, notetekst)}</draw:page>')

def klikpar(x, y, w, hq, ha, sp, sv, st="krop"):
    """Spørgsmål (orange) og svar (grøn) – ét klik hver. Returnerer (xml, trin, ny y)."""
    a, b = nid(), nid()
    xml = (tekstboks(x, y, w, hq, p(sp, st), "orange", a)
           + tekstboks(x, y + hq + 0.15, w, ha, p(sv, st), "groen", b))
    return xml, [[a], [b]], y + hq + ha + 0.45

# ================================================================ slides
# B1 sektionsforside
side(tekstboks(2, 5.6, 24, 2.2, '<text:p text:style-name="BP7"><text:span text:style-name="BT12">Magnetiske felter</text:span></text:p>')
     + tekstboks(2, 7.9, 24, 1.4, '<text:p text:style-name="BP7"><text:span text:style-name="BT13">'
                 'Magneter · spin og domæner · Lorentzkraften · feltet om en leder</text:span></text:p>'),
     "Nyt afsnit: B-felter. Rækkefølge: magneter → film → spin og domæner → Lorentzkraften og højrehåndsreglen "
     "→ film om feltet omkring en leder → teori → opgave M1–M3 (4 trin: opgave, formler, formlerne på opgaven, løsning) → formeloversigt.\n"
     "Kobling til E-felter: et elektrisk felt virker på alle ladninger, et magnetfelt kun på ladninger i bevægelse (S3: et E-felt alene kan ikke skille isotoper – det kan et B-felt).",
     sektion=True)

# B2 magneter og feltlinjer
ind_ = overskrift("Magneter og feltlinjer") + billede(fig_stangmagnet(), 0.8, 2.5, 13.6, 9.6)
ind_ += tekstboks(14.8, 2.6, 12.4, 5.2,
                  pk("To poler: **nord (N)** og **syd (S)**")
                  + pk("Ens poler **frastøder**, forskellige **tiltrækker**")
                  + pk("Feltlinjerne går fra **N mod S** uden for magneten")
                  + pk("Tætte linjer = **stærkt felt**"))
x1, t1, y = klikpar(14.8, 7.9, 12.4, 1.45, 1.45, "Du knækker en stangmagnet midt over. Hvad får du?",
                    "To nye magneter – hver med N og S. En pol findes aldrig alene.", "lille")
x2, t2, y = klikpar(14.8, y - 0.15, 12.4, 1.45, 1.0, "Kompassets N-pol peger mod nord. Hvilken magnetisk pol ligger ved Nordpolen?",
                    "En magnetisk **sydpol** (modsatte poler tiltrækker).", "lille")
side(ind_ + x1 + x2,
     "Figuren er en idealiseret dipol (to 'polladninger'), så linjerne er rigtige uden for magneten; inde i magneten går feltlinjerne fra S til N, så de er lukkede kurver. "
     "Ingen magnetiske monopoler er nogensinde observeret. Jordens magnetiske sydpol ligger i det arktiske Canada og vandrer (i 2020'erne mod Sibirien).",
     t1 + t2)

# B3 film 1
ind_ = overskrift("Film: magnetfeltet og Lorentzkraften")
ind_ += billede(fig_video("video1", "Magnetfelter og Lorentzkraften", "Lorentzkraften · højrehåndsreglen"),
                1.2, 2.7, 15.4, 8.7, url=VIDEO1)
ind_ += tekstboks(1.2, 11.7, 15.4, 1.0, link("▶ Åbn filmen: " + VIDEO1, VIDEO1, "lille"))
ind_ += tekstboks(17.2, 2.7, 10.0, 1.0, p("**Se efter:**"))
ind_ += tekstboks(17.2, 3.8, 10.0, 6.6,
                  pk("Hvad er et magnetfelt, og hvordan tegner man det?")
                  + pk("Hvornår mærker en ladning en kraft fra feltet?")
                  + pk("Hvilken vej virker kraften?")
                  + pk("Hvordan bruger man **højrehåndsreglen**?"), "blaa")
side(ind_,
     "Klik på billedet (i præsentationstilstand) eller på linket – filmen åbner i browseren. "
     "YouTube kan ikke indlejres direkte i LibreOffice; vil du afspille uden net, så hent filmen og brug Indsæt → Lyd eller video.\n"
     "Tjek at fingrene i filmen passer med den regel vi bruger på næste slides: tommel = v (eller I), pegefinger = B, langefinger = F. "
     "Der findes flere varianter (fx 'flad hånd'-reglen); de giver samme retning, men eleverne bliver forvirrede, hvis de blandes.")

# B4 spin
ind_ = overskrift("Hvor kommer magnetismen fra?") + billede(fig_spin(), 1.0, 2.4, 15.6, 6.6)
ind_ += tekstboks(17.0, 2.5, 10.3, 7.2,
                  pk("Magnetfelter skabes af **ladninger i bevægelse**", "lille")
                  + pk("Elektronen har desuden **spin**: den er selv en lille magnet (spin op ↑ eller ned ↓)", "lille")
                  + pk("To elektroner i samme orbital har **modsat spin** → deres felter ophæver hinanden", "lille")
                  + pk("Jern har **4 uparrede** 3d-elektroner → hvert jernatom er en lille magnet", "lille"))
ind_ += tekstboks(1.2, 9.3, 15.4, 1.6, p("Spin er en kvanteegenskab – elektronen drejer ikke bogstaveligt rundt om sig selv.", "lille"), "blaa")
x1, t1, _ = klikpar(1.2, 11.0, 25.6, 1.05, 1.15, "Hvorfor er træ, vand og plastik ikke magnetiske?",
                    "Næsten alle elektroner sidder i par med modsat spin – de små magnetfelter ophæver hinanden.", "lille")
side(ind_ + x1,
     "Fe: [Ar] 3d⁶ 4s² – Hunds regel: 5 elektroner med spin op, 1 med spin ned i 3d → 4 uparrede. 4s er fyldt (par).\n"
     "Elektronens magnetiske moment er ca. 1 Bohr-magneton (9,27·10⁻²⁴ J/T). I faststof-jern er momentet ca. 2,2 Bohr-magnetoner pr. atom (båndmagnetisme), ikke 4 – men billedet med uparrede elektroner er det rigtige udgangspunkt.\n"
     "Banebevægelsen giver også et bidrag, men i jern er det næsten 'slukket' – spin dominerer.\n"
     "Uparrede elektroner er ikke nok til en magnet: ilt (O₂) er paramagnetisk, mangan er antiferromagnetisk. Det kræver også, at naboerne retter ind efter hinanden (næste slide).",
     t1)

# B5 domæner
ind_ = overskrift("Domæner: atommagneterne retter ind") + billede(fig_domaener(), 1.0, 2.3, 26.0, 6.6)
ind_ += tekstboks(1.2, 9.1, 15.0, 4.6,
                  pk("I **jern, kobolt og nikkel** vil naboatomernes spin gerne pege samme vej", "lille")
                  + pk("Et område med ens retning kaldes et **domæne** (typisk µm til mm)", "lille")
                  + pk("Ydre felt: domæner i feltets retning **vokser** → stoffet bliver magnetisk", "lille")
                  + pk("Blødt jern 'glemmer' det igen – en permanent magnet beholder ordenen", "lille"))
x1, t1, _ = klikpar(16.6, 9.1, 10.6, 1.65, 2.5, "Hvad sker der, hvis man varmer en magnet op til over 770 °C?",
                    "Varmebevægelsen ødelægger ordenen: over **Curie-temperaturen** (jern: 770 °C) er jern ikke længere magnetisk.", "lille")
side(ind_ + x1,
     "Det er ikke magnetkraften mellem atommagneterne, der retter dem ind – den er alt for svag. Det er en kvanteeffekt (udvekslingsvekselvirkning: Pauli-princippet + elektrisk frastødning).\n"
     "Curie-temperaturer: Fe 770 °C (1043 K), Ni 358 °C (631 K), Co 1115 °C (1388 K). Gadolinium er kun ferromagnetisk under ca. 20 °C.\n"
     "Stærke permanente magneter: NdFeB (neodym-magneter), ferrit (køleskabsmagneter). Domænevægge kan ses med Kerr-mikroskop eller magnetisk 'viewing film'.",
     t1)

# B6 Lorentzkraften
fL = formel("FqvB", r"$F = q\cdot v\cdot B$", fs=30)
fBIL = formel("FBIL", r"$F = B\cdot I\cdot L$", fs=30)
ind_ = overskrift("Lorentzkraften") + billede(fig_lorentz(), 18.2, 2.4, 9.2, 7.5)
ind_ += tekstboks(1.2, 2.6, 16.5, 1.0, pk("Et magnetfelt påvirker kun ladninger **i bevægelse**"))
xml, w, h = fbillede(fL, 1.9, 3.75, k=0.7); ind_ += xml
ind_ += tekstboks(2.5 + w, 3.75 + h / 2 - 0.45, 7.0, 1.0, p("(v vinkelret på B)", "lille"))
y = 3.75 + h + 0.3
ind_ += tekstboks(1.2, y, 16.5, 3.4,
                  pk("Kraften står vinkelret på **både v og B** – den ændrer retningen, ikke farten")
                  + pk("En strøm er ladninger i bevægelse. Kraften på en leder (Laplace):"))
xml, w, h = fbillede(fBIL, 1.9, y + 3.2, k=0.7); ind_ += xml
ind_ += tekstboks(2.2 + w + 0.6, y + 3.35, 9.0, 1.0, p("(I vinkelret på B)", "lille"))
a, b = nid(), nid()
ind_ += tekstboks(1.2, 12.2, 25.6, 2.0,
                  p("**Enhed:** 1 T = 1 N/(A·m).  Jordens felt ≈ 5·10^{-5} T, køleskabsmagnet ≈ 5 mT, MR-scanner 1,5–3 T", "lille")
                  + p("Skrå vinkel: kun komposanten vinkelret på B tæller → F = q·v·B·sin θ", "lille"), "blaa", a)
side(ind_,
     "F = q·v·B og F = B·I·L er samme fysik: I·L = q·v for de ladninger, der er i lederstykket.\n"
     "Fordi F ⊥ v, udfører magnetkraften intet arbejde → kinetisk energi og fart er konstante. Derfor cirkelbane (opgave M2).\n"
     "Fuld Lorentzkraft er F = q(E + v × B); her ser vi kun på den magnetiske del.\n"
     "Klik: boks med enhed, størrelsesordener og sin θ.",
     [[a]])

# B7 højrehåndsreglen
ind_ = overskrift("Højrehåndsreglen") + billede(fig_hoejrehaand(), 0.8, 2.4, 11.6, 9.4)
ind_ += tekstboks(12.8, 2.6, 14.4, 4.4,
                  pk("**Tommelfinger:** v (eller strømmen I)")
                  + pk("**Pegefinger:** feltet B")
                  + pk("**Langefinger:** kraften F")
                  + p("Gælder for **positiv** ladning. Elektron: kraften vender **modsat**.", "lille"), "blaa")
ind_ += tekstboks(12.8, 7.2, 14.4, 1.0, p("×  = B ind i skærmen     •  = B ud af skærmen", "lille"))
x1, t1, y = klikpar(12.8, 8.2, 14.4, 1.45, 1.0, "Proton mod højre, B ind i skærmen (×). Hvilken vej er F?", "**Op.**", "lille")
x2, t2, y = klikpar(12.8, y - 0.15, 14.4, 1.45, 1.5, "Elektron mod højre, B ud af skærmen (•). Hvilken vej er F?",
                    "**Op.** En proton ville få kraften ned – elektronen er negativ, så kraften vender.", "lille")
ind_ += tekstboks(1.2, 12.3, 11.2, 1.6, p("Samme regel for en leder: tommel langs I.", "lille"))
side(ind_ + x1 + x2,
     "Kontrol med krydsprodukt: F = q v × B. Opgave 1: v = x̂, B = −ẑ → x̂ × (−ẑ) = +ŷ (op). Opgave 2: v = x̂, B = +ẑ → x̂ × ẑ = −ŷ for en positiv ladning, så elektronen får +ŷ (op).\n"
     "Lad eleverne stå op og vise med hånden. Højre hånd med håndfladen opad: tommel mod højre, pegefinger væk fra dig, langefinger lige op.",
     t1 + t2)

# B8 film 2
ind_ = overskrift("Film: magnetfeltet omkring en leder")
ind_ += billede(fig_video("video2", "Magnetic Field of a Wire", "Bozeman Science · engelsk"),
                1.2, 2.7, 15.4, 8.7, url=VIDEO2)
ind_ += tekstboks(1.2, 11.7, 15.4, 1.0, link("▶ Åbn filmen: " + VIDEO2, VIDEO2, "lille"))
ind_ += tekstboks(17.2, 2.7, 10.0, 1.0, p("**Se efter:**"))
ind_ += tekstboks(17.2, 3.8, 10.0, 6.6,
                  pk("Hvilken form har feltlinjerne omkring ledningen?")
                  + pk("Hvordan finder man feltets retning?")
                  + pk("Hvad sker der med feltet, når strømmen øges – og når man går længere væk?")
                  + pk("Hvad sker der med to parallelle ledere?"), "blaa")
side(ind_,
     "Filmen er på engelsk (Paul Andersen, Bozeman Science, 2014): Ørsteds forsøg, højrehåndsgrebet, B afhænger af I og r, to parallelle ledere med strøm samme vej tiltrækker hinanden.\n"
     "Gloser: wire = ledning, current = strøm, magnetic field = magnetfelt, right-hand rule = højrehåndsregel.")

# B9 feltet om en leder
fB = formel("Bleder", r"$B = \dfrac{\mu_0 \cdot I}{2\pi \cdot r}$", fs=30)
ind_ = overskrift("Feltet omkring en strømførende leder") + billede(fig_leder("leder", kompas=True), 18.4, 2.3, 8.8, 8.8)
ind_ += tekstboks(1.2, 2.6, 16.6, 4.2,
                  pk("**Ørsted 1820:** en strøm i en ledning drejer en kompasnål")
                  + pk("Feltlinjerne er **cirkler** omkring lederen")
                  + pk("**Højrehåndsgrebet:** tommelfinger langs strømmen → fingrene krummer i feltets retning"))
xml, w, h = fbillede(fB, 2.0, 7.0, k=0.7); ind_ += xml
ind_ += tekstboks(2.6 + w, 7.25, 10.5, 1.6,
                  p("μ_{0} = 4π·10^{-7} T·m/A", "lille") + p("r = afstand fra lederen", "lille"))
x1, t1, _ = klikpar(1.2, 7.4 + h, 16.6, 1.05, 1.15, "Hvad sker der med B, hvis afstanden fordobles?",
                    "B halveres (B ∝ 1/r). Dobbelt strøm giver dobbelt felt.", "lille")
side(ind_ + x1,
     "Figuren: strømmen ud af skærmen (mod os) → feltlinjerne går mod uret. Kompasnålens N peger langs feltlinjen (her mod højre under lederen).\n"
     "μ₀ = 1,25663706·10⁻⁶ T·m/A efter SI-revisionen i 2019 – stadig 4π·10⁻⁷ med 9 cifres nøjagtighed. Formelsamlingen: μ₀/(2π) = 2,0·10⁻⁷ T·m/A.\n"
     "Formlen gælder for en lang, lige leder og r ≫ lederens tykkelse.\n"
     "H.C. Ørsted opdagede det i 1820 (som står i formelsamlingens personliste).",
     t1)

# ---------------------------------------------------------------- opgaver (4 trin)
def opgave(titel, tekst, figsti, formler, anvendt, loesning, notetekst, fig_h=4.6):
    ind_ = overskrift(titel)
    ind_ += tekstboks(1.2, 2.5, 18.6, 4.6, "".join(p(t, "opg") for t in tekst), "blaa")
    ind_ += billede(figsti, 20.2, 2.3, 7.2, fig_h)
    trin = []
    # klik 1: formler (orange)
    r1 = nid(); ids = [r1]
    ys, xs = 7.3, 1.2
    boks = tekstboks(xs, ys, 25.6, 1.55, p("**Formler**", "lille"), "orange", r1)
    x = 3.6
    ekstra = ""
    for navn, s in formler:
        fid = nid(); ids.append(fid)
        xml, w, h = fbillede(formel(navn, s, fs=24), x, ys + 0.12, fid, k=0.7)
        ekstra += xml; x += w + 0.9
    ind_ += boks + ekstra; trin.append(ids)
    # klik 2: formlerne på opgaven (lysegrøn)
    r2 = nid(); ids = [r2]
    ys = 9.05
    ekstra = ""; y = ys + 0.15
    for navn, s in anvendt:
        fid = nid(); ids.append(fid)
        xml, w, h = fbillede(formel(navn, s, fs=22), 1.6, y, fid, k=0.66)
        ekstra += xml; y += h + 0.1
    hb = y - ys + 0.1
    ind_ += tekstboks(1.2, ys, 25.6, hb, "<text:p/>", "lysgroen", r2) + ekstra
    trin.append(ids)
    # klik 3: løsning (grøn)
    r3 = nid()
    ind_ += tekstboks(1.2, ys + hb + 0.2, 25.6, 15.4 - (ys + hb + 0.2), "".join(p(t, "lille") for t in loesning), "groen", r3)
    trin.append([r3])
    side(ind_, notetekst, trin)

opgave("Opgave M1 — Kraft på en leder (strømvægt)",
       ["En vandret leder ligger i et homogent magnetfelt **B = 0,080 T**, der peger ind i skærmen. "
        "**5,0 cm** af lederen er i feltet, og strømmen er **2,5 A** mod højre.",
        "**a)** Beregn kraften på lederen.   **b)** Bestem kraftens retning.",
        "**c)** Magneten står på en vægt. Hvor meget ændrer visningen sig?"],
       fig_opg1(),
       [("m1f1", r"$F = B\cdot I\cdot L$"), ("m1f2", r"$F = m\cdot g$"), ("m1f3", r"$F_{\mathrm{på\ magnet}} = -F_{\mathrm{på\ leder}}$")],
       [("m1a1", r"$\mathrm{a)}\ \ F = 0{,}080\,\mathrm{T}\cdot 2{,}5\,\mathrm{A}\cdot 0{,}050\,\mathrm{m}$"),
        ("m1a2", r"$\mathrm{b)}\ \ $tommel $\rightarrow$ højre ($I$),  pegefinger $\rightarrow$ ind ($B$),  langefinger $\rightarrow$ ?"),
        ("m1a3", r"$\mathrm{c)}\ \ m = \dfrac{F}{g} = \dfrac{F}{9{,}82\,\mathrm{m/s^2}}$")],
       ["**a)** F = 1,0·10^{-2} N = 10 mN   **b)** opad (vinkelret på både leder og felt)",
        "**c)** Magneten får modkraften **nedad** (Newtons 3. lov) → vægten viser **1,0 g mere**",
        "BC: 0,080 T og 2,5 A og 5,0 cm har 2 BC → svar med 2 BC"],
       "Tal: F = 0,080 · 2,5 · 0,050 = 0,0100 N. m = 0,0100/9,82 = 1,02·10⁻³ kg ≈ 1,0 g.\n"
       "Retning: x̂ × (−ẑ) = +ŷ → op. Det er præcis strømvægt-forsøget fra crsite-siden om magnetiske felter: vægten måler modkraften på magneten.\n"
       "Klik 1: formler · klik 2: formlerne på opgaven · klik 3: løsning.", fig_h=4.0)

opgave("Opgave M2 — Elektron i et magnetfelt",
       ["Elektroner accelereres fra hvile gennem 500 V (som i S1) og får farten **1,33·10^{7} m/s**. "
        "De skydes vandret mod højre ind i et homogent felt **B = 2,0 mT**, der peger ind i skærmen.",
        "**a)** Beregn Lorentzkraften.   **b)** Afbøjes elektronerne op eller ned?",
        "**c)** Beregn radius i elektronernes cirkelbane."],
       fig_opg2(),
       [("m2f1", r"$F = q\cdot v\cdot B$"), ("m2f2", r"$q\cdot v\cdot B = \dfrac{m\cdot v^2}{r}$"), ("m2f3", r"$r = \dfrac{m\cdot v}{q\cdot B}$")],
       [("m2a1", r"$\mathrm{a)}\ \ F = 1{,}602\cdot 10^{-19}\,\mathrm{C}\cdot 1{,}33\cdot 10^{7}\,\mathrm{m/s}\cdot 2{,}0\cdot 10^{-3}\,\mathrm{T}$"),
        ("m2a2", r"$\mathrm{b)}\ \ $positiv ladning: tommel højre, pegefinger ind $\rightarrow$ op.  Elektronen er negativ $\rightarrow$ ?"),
        ("m2a3", r"$\mathrm{c)}\ \ r = \dfrac{9{,}109\cdot 10^{-31}\,\mathrm{kg}\cdot 1{,}33\cdot 10^{7}\,\mathrm{m/s}}{1{,}602\cdot 10^{-19}\,\mathrm{C}\cdot 2{,}0\cdot 10^{-3}\,\mathrm{T}}$")],
       ["**a)** F = 4,3·10^{-15} N   **b)** **nedad** (modsat en positiv ladning)   **c)** r = 3,8·10^{-2} m = **3,8 cm**",
        "Magnetkraften står vinkelret på farten → farten er konstant, kun retningen ændres (cirkelbevægelse)",
        "BC: 2,0 mT har 2 BC → svar med 2 BC.  Tyngdekraften (m·g ≈ 9·10^{-30} N) er helt ubetydelig"],
       "Tal: F = 1,602e-19 · 1,33e7 · 2,0e-3 = 4,26·10⁻¹⁵ N. r = 9,109e-31 · 1,33e7 / (1,602e-19 · 2,0e-3) = 1,211e-23 / 3,204e-22 = 0,0378 m.\n"
       "Med v = 1,3262·10⁷ m/s (urundet fra S1) fås 0,0377 m – samme svar på 2 BC.\n"
       "Retning: x̂ × (−ẑ) = +ŷ for positiv → elektron −ŷ (ned). Banen krummer med uret.\n"
       "Udvidelse: omløbstid T = 2πm/(qB) = 17,9 ns – uafhængig af farten (cyklotron).")

opgave("Opgave M3 — Kompas ved et strømkabel",
       ["Et lodret kabel fører en jævnstrøm på **10 A** opad (set ovenfra: ud af skærmen). "
        "Jordens magnetfelt er ca. **5,0·10^{-5} T**.",
        "**a)** Beregn feltet 5,0 cm fra kablet.   **b)** Går feltlinjerne med eller mod uret?",
        "**c)** Hvor langt fra kablet er dets felt kun 10 % af Jordens felt?"],
       fig_leder("opg3", kompas=False, r_txt="r"),
       [("m3f1", r"$B = \dfrac{\mu_0 \cdot I}{2\pi \cdot r}$"), ("m3f2", r"$r = \dfrac{\mu_0 \cdot I}{2\pi \cdot B}$"),
        ("m3f3", r"$\mu_0 = 4\pi\cdot 10^{-7}\,\mathrm{T\cdot m/A}$")],
       [("m3a1", r"$\mathrm{a)}\ \ B = \dfrac{4\pi\cdot 10^{-7}\,\mathrm{T\cdot m/A}\cdot 10\,\mathrm{A}}{2\pi\cdot 0{,}050\,\mathrm{m}}$"),
        ("m3a2", r"$\mathrm{b)}\ \ $højrehåndsgrebet: tommel ud af skærmen $\rightarrow$ fingrene krummer ?"),
        ("m3a3", r"$\mathrm{c)}\ \ B = 0{,}10\cdot 5{,}0\cdot 10^{-5}\,\mathrm{T}\ \ \Rightarrow\ \ r = \dfrac{4\pi\cdot 10^{-7}\,\mathrm{T\cdot m/A}\cdot 10\,\mathrm{A}}{2\pi\cdot 5{,}0\cdot 10^{-6}\,\mathrm{T}}$")],
       ["**a)** B = 4,0·10^{-5} T – næsten lige så stort som Jordens felt → kompasset drejer tydeligt",
        "**b)** **mod uret**   **c)** r = **0,40 m**",
        "BC: 10 A og 5,0 cm → 2 BC"],
       "Tal: μ₀/(2π) = 2,0·10⁻⁷ T·m/A. a) 2,0e-7 · 10 / 0,050 = 4,0·10⁻⁵ T. c) B = 5,0·10⁻⁶ T → r = 2,0e-7 · 10 / 5,0e-6 = 0,40 m.\n"
       "Nuance: kompasset reagerer kun på den vandrette komposant af Jordens felt. I Danmark er totalfeltet ca. 50 µT, men den vandrette del kun ca. 17 µT (inklination ca. 70°). Så i praksis kan kablet påvirke kompasset længere væk end 0,40 m – godt A-niveau-spørgsmål.\n"
       "Vekselstrøm (50 Hz) i en stikkontakt giver et felt, der skifter retning 100 gange i sekundet – kompasset når ikke at følge med. Derfor jævnstrøm i opgaven.")

# B13 formeloversigt
rk = [("Lorentzkraften", r"$F = q\cdot v\cdot B\cdot\sin\theta$", "N"),
      ("Kraft på leder (Laplace)", r"$F = B\cdot I\cdot L\cdot\sin\theta$", "N"),
      ("Cirkelbane i B-felt", r"$r = \dfrac{m\cdot v}{q\cdot B}$", "m"),
      ("Felt om lang lige leder", r"$B = \dfrac{\mu_0\cdot I}{2\pi\cdot r}$", "T"),
      ("Vakuumpermeabilitet", r"$\mu_0 = 4\pi\cdot 10^{-7}\,\mathrm{T\cdot m/A}$", ""),
      ("Enhed", r"$1\,\mathrm{T} = 1\,\mathrm{N/(A\cdot m)}$", "")]
ind_ = overskrift("Formler — magnetiske felter")
y = 2.6
for i, (navn, s, enhed) in enumerate(rk):
    sti = formel(f"ov{i}", s, fs=30)
    xml, w, h = fbillede(sti, 10.0, y, k=0.8)
    ind_ += tekstboks(1.2, y + max(0, h / 2 - 0.5), 8.6, 1.0, p(navn, "fed16")) + xml
    if enhed:
        ind_ += tekstboks(22.0, y + max(0, h / 2 - 0.5), 4.0, 1.0, p(enhed))
    y += max(h, 1.0) + 0.45
ind_ += tekstboks(1.2, y + 0.1, 25.6, 1.6,
                  p("Retning: **højrehåndsreglen** (tommel v/I, pegefinger B, langefinger F – positiv ladning) og "
                    "**højrehåndsgrebet** (tommel langs I → fingrene viser B).", "lille"), "blaa")
side(ind_, "Samme formler og notation som formelsamlingen på crsite (Magnetisk felt). θ er vinklen mellem v (eller I) og B.")

# ================================================================ skriv filen
STILKOPI = ["dp1", "dp3", "gr14", "gr15", "gr16", "gr17", "gr18", "gr20", "gr21",
            "P7", "P8", "P9", "P10", "P11", "P12", "P13", "P15",
            "T1", "T2", "T3", "T12", "T13", "T14", "T15", "T17", "T20", "T25", "T30"]
auto = re.search(r"<office:automatic-styles>.*?</office:automatic-styles>", c, re.S).group(0)
nye = ""
for n in STILKOPI:
    m = re.search(r'<style:style style:name="' + n + r'".*?</style:style>', auto, re.S)
    assert m, f"stil {n} mangler i decket"
    s = m.group(0).replace(f'style:name="{n}"', f'style:name="B{n}"', 1)
    nye += s
    if n.startswith("T"):
        for suf, pos in (("sub", "sub 58%"), ("sup", "super 58%")):
            nye += s.replace(f'style:name="B{n}"', f'style:name="B{n}{suf}"', 1) \
                    .replace("<style:text-properties ", f'<style:text-properties style:text-position="{pos}" ', 1)
# lysegrøn tekstboks (gr20) har ingen P-stil med samme fyld; lav en
nye += ('<style:style style:name="BP20" style:family="paragraph"><loext:graphic-properties draw:fill="solid" '
        'draw:fill-color="#eaf5ea"/></style:style>')
c2 = c.replace("</office:automatic-styles>", nye + "</office:automatic-styles>", 1)
pos = c2.rfind("</draw:page>") + len("</draw:page>")
c2 = c2[:pos] + "".join(sider) + c2[pos:]
for ns, uri in (("office", "urn:oasis:names:tc:opendocument:xmlns:office:1.0"),
                ("script", "urn:oasis:names:tc:opendocument:xmlns:script:1.0"),
                ("anim", "urn:oasis:names:tc:opendocument:xmlns:animation:1.0"),
                ("smil", "urn:oasis:names:tc:opendocument:xmlns:smil-compatible:1.0")):
    assert f'xmlns:{ns}="{uri}"' in c2[:5000], f"navnerum {ns} mangler"

man = zin.read("META-INF/manifest.xml").decode("utf-8")
man = man.replace("</manifest:manifest>", "".join(
    f' <manifest:file-entry manifest:full-path="{v}" manifest:media-type="image/png"/>\n' for v in sorted(set(billeder.values()))) + "</manifest:manifest>")
with zipfile.ZipFile(ud, "w") as z:
    z.writestr(zipfile.ZipInfo("mimetype"), zin.read("mimetype"), compress_type=zipfile.ZIP_STORED)
    for it in zin.infolist():
        n = it.filename
        if n in ("mimetype", "content.xml", "META-INF/manifest.xml"):
            continue
        z.writestr(it, zin.read(n), compress_type=it.compress_type)
    z.writestr("content.xml", c2, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("META-INF/manifest.xml", man, compress_type=zipfile.ZIP_DEFLATED)
    for navn, sti in {v: k for k, v in billeder.items()}.items():
        z.write(sti, navn, compress_type=zipfile.ZIP_STORED)
print(f"{sider_foer} + {len(sider)} slides, {len(set(billeder.values()))} nye billeder -> {ud}")
