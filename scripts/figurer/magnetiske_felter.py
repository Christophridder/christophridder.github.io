"""Figurer til Emner A -> Magnetiske felter. Gemmes i static/img/magnetiske-felter/.
Kør fra crsite-roden:  python3 scripts/figurer/magnetiske_felter.py
(Samme figurer som B-felt-afsnittet i præsentationen, scripts/magnetiske-felter/byg_b_felter.py, plus strømvægten.)
Retninger tjekket med F = q v × B (højrehåndsreglen: tommel v/I, pegefinger B, langefinger F).
"""
import math, random, os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, Rectangle, Polygon, FancyBboxPatch

plt.rcParams.update({"font.size": 12, "svg.fonttype": "none"})
UD = "static/img/magnetiske-felter/"
os.makedirs(UD, exist_ok=True)
SORT, BLÅ, RØD, GRØN, GRÅ, ORANGE = "#0f172a", "#2563eb", "#dc2626", "#15803d", "#64748b", "#c2410c"
NORD, SYD = "#dc2626", "#2563eb"      # N rød, S blå

def pil(ax, x0, y0, x1, y1, farve=SORT, lw=2.5, ms=18):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms,
                                 color=farve, lw=lw, shrinkA=0, shrinkB=0, zorder=4))

def kryds(ax, x0, x1, y0, y1, d=0.6):
    for x in np.arange(x0 + d / 2, x1, d):
        for y in np.arange(y0 + d / 2, y1, d):
            ax.plot(x, y, marker="x", ms=8, mew=1.5, color=BLÅ, alpha=0.5)

def gem(fig, navn):
    fig.savefig(UD + navn + ".svg", bbox_inches="tight")
    if os.environ.get("PREVIEW"):
        fig.savefig(os.environ["PREVIEW"] + navn + ".png", bbox_inches="tight", dpi=70)
    plt.close(fig)

# ---------- 1: stangmagnet ----------
def B(x, y, a=1.0):
    bx = by = 0.0
    for xq, q in ((a, 1), (-a, -1)):
        dx = x - xq; r3 = (dx * dx + y * y) ** 1.5 + 1e-9
        bx += q * dx / r3; by += q * y / r3
    return bx, by

def linje(x, y, tegn, stop):
    xs, ys = [x], [y]
    for _ in range(4000):
        bx, by = B(x, y); n = math.hypot(bx, by)
        x += tegn * 0.01 * bx / n; y += tegn * 0.01 * by / n
        xs.append(x); ys.append(y)
        if stop(x, y): break
    return np.array(xs), np.array(ys)

fig, ax = plt.subplots(figsize=(8, 5.6))
ax.set_xlim(-4.2, 4.2); ax.set_ylim(-2.9, 2.9); ax.set_aspect("equal"); ax.axis("off")
L, H, a = 2.6, 0.7, 1.0
ude = lambda xs, ys: ~((np.abs(xs) < L / 2) & (np.abs(ys) < H / 2))
for k in range(-7, 8):
    if k == 0: continue
    th = k * math.pi / 8
    xs, ys = linje(a + 0.08 * math.cos(th), 0.08 * math.sin(th), 1,
                   lambda x, y: math.hypot(x + a, y) < 0.08 or abs(x) > 4.5 or abs(y) > 3.2)
    u = ude(xs, ys)
    ax.plot(np.where(u, xs, np.nan), np.where(u, ys, np.nan), color=GRÅ, lw=1.3)
    idx = np.nonzero(u)[0]
    if len(idx) > 40:
        i = idx[len(idx) // 2]; pil(ax, xs[i], ys[i], xs[i + 3], ys[i + 3], GRÅ, 1.3, 13)
for th in (math.pi - math.pi / 8, math.pi + math.pi / 8, math.pi - math.pi / 4, math.pi + math.pi / 4):
    xs, ys = linje(-a + 0.08 * math.cos(th), 0.08 * math.sin(th), -1, lambda x, y: abs(x) > 4.5 or abs(y) > 3.2)
    ax.plot(xs, ys, color=GRÅ, lw=1.3)
    i = len(xs) // 2; pil(ax, xs[i], ys[i], xs[i - 3], ys[i - 3], GRÅ, 1.3, 13)
ax.add_patch(Rectangle((0, -H / 2), L / 2, H, color=NORD, zorder=3))
ax.add_patch(Rectangle((-L / 2, -H / 2), L / 2, H, color=SYD, zorder=3))
ax.text(L / 4, 0, "N", color="white", fontsize=22, fontweight="bold", ha="center", va="center", zorder=5)
ax.text(-L / 4, 0, "S", color="white", fontsize=22, fontweight="bold", ha="center", va="center", zorder=5)
gem(fig, "stangmagnet")

# ---------- 2: spin ----------
fig, ax = plt.subplots(figsize=(10, 4.2))
ax.set_xlim(0, 10); ax.set_ylim(0, 4.2); ax.set_aspect("equal"); ax.axis("off")
for x, op in ((0.9, True), (2.4, False)):
    ax.add_patch(Circle((x, 2.2), 0.5, color="#bfdbfe", ec=BLÅ, lw=2))
    ax.text(x + 0.25, 2.55, "e⁻", fontsize=14, ha="center", va="center", color=BLÅ)
    pil(ax, x, 1.2, x, 3.3, RØD, 3, 22) if op else pil(ax, x, 3.2, x, 1.1, RØD, 3, 22)
    ax.text(x, 0.55, "spin op" if op else "spin ned", ha="center", fontsize=13)
ax.text(1.65, 3.85, "elektronen er en lille magnet", ha="center", fontsize=13, fontweight="bold")
def kasse(x, y, t):
    ax.add_patch(Rectangle((x, y), 0.8, 0.9, fill=False, ec=SORT, lw=1.6))
    if t == "op": pil(ax, x + 0.4, y + 0.12, x + 0.4, y + 0.8, RØD, 2.2, 14)
    else:
        pil(ax, x + 0.27, y + 0.12, x + 0.27, y + 0.8, RØD, 2.2, 14)
        pil(ax, x + 0.53, y + 0.8, x + 0.53, y + 0.12, RØD, 2.2, 14)
kasse(3.8, 1.75, "par")
ax.text(4.2, 3.85, "et par", ha="center", fontsize=13, fontweight="bold")
ax.text(4.2, 1.05, "ophæver\nhinanden", ha="center", va="center", fontsize=12)
ax.text(7.55, 3.85, "jern: 3d-elektronerne", ha="center", fontsize=13, fontweight="bold")
for i, t in enumerate(["par", "op", "op", "op", "op"]):
    kasse(5.55 + i * 0.8, 1.75, t)
ax.text(7.55, 1.05, "4 uparrede elektroner\n→ jernatomet er en lille magnet", ha="center", va="center", fontsize=12)
gem(fig, "spin")

# ---------- 3: domæner ----------
rnd = random.Random(7)
nx, ny, w, h = 5, 3, 5.0, 3.0
P = np.zeros((nx + 1, ny + 1, 2))
for i in range(nx + 1):
    for j in range(ny + 1):
        x, y = i * w / nx, j * h / ny
        if 0 < i < nx: x += rnd.uniform(-0.3, 0.3) * w / nx
        if 0 < j < ny: y += rnd.uniform(-0.3, 0.3) * h / ny
        P[i, j] = (x, y)
vinkler = [rnd.uniform(0, 2 * math.pi) for _ in range(nx * ny)]
fig, axs = plt.subplots(1, 2, figsize=(12, 4.3))
for k, ax in enumerate(axs):
    ax.set_xlim(-0.2, 5.2); ax.set_ylim(-0.95, 3.75); ax.set_aspect("equal"); ax.axis("off")
    for i in range(nx):
        for j in range(ny):
            poly = [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]]
            ax.add_patch(Polygon(poly, closed=True, fc="#e5e7eb" if (i + j) % 2 else "#f3f4f6", ec=SORT, lw=1.4))
            cx, cy = np.mean(poly, axis=0)
            v = vinkler[i * ny + j] if k == 0 else 0.0
            dx, dy = 0.33 * math.cos(v), 0.33 * math.sin(v)
            pil(ax, cx - dx, cy - dy, cx + dx, cy + dy, RØD, 2.2, 15)
    if k == 0:
        ax.text(2.5, 3.35, "Umagnetiseret jern", ha="center", fontsize=14, fontweight="bold")
        ax.text(2.5, -0.6, "domænerne peger hver sin vej", ha="center", fontsize=12)
    else:
        ax.text(2.5, 3.35, "Jern i et ydre magnetfelt", ha="center", fontsize=14, fontweight="bold")
        pil(ax, 0.6, -0.55, 4.4, -0.55, BLÅ, 3, 20)
        ax.text(4.55, -0.55, "B", color=BLÅ, fontsize=16, fontweight="bold", va="center")
gem(fig, "domaener")

# ---------- 4: Laplace – leder i felt ----------
fig, ax = plt.subplots(figsize=(6, 4.6))
ax.set_xlim(0, 6); ax.set_ylim(-0.4, 4.6); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((1.6, 0.6), 2.8, 3.2, fc="#eef2ff", ec=BLÅ, lw=1.2))
kryds(ax, 1.6, 4.4, 0.6, 3.8, 0.7)
ax.plot([0.2, 5.8], [2.2, 2.2], color=ORANGE, lw=5, solid_capstyle="round", zorder=3)
pil(ax, 4.7, 2.2, 5.6, 2.2, SORT, 2.5, 20); ax.text(5.15, 2.45, "I", fontsize=16)
pil(ax, 3.0, 2.3, 3.0, 3.6, GRØN, 3, 22); ax.text(3.2, 3.3, "F", fontsize=16, color=GRØN)
ax.annotate("", xy=(1.6, 0.3), xytext=(4.4, 0.3), arrowprops=dict(arrowstyle="<->", lw=1.3))
ax.text(3.0, -0.1, "L = længden i feltet", ha="center", fontsize=12)
ax.text(3.0, 4.05, "B ind i tavlen (×)", ha="center", fontsize=12, color=BLÅ)
gem(fig, "laplace-leder")

# ---------- 5: Lorentz – ladning i felt ----------
fig, ax = plt.subplots(figsize=(6.4, 5.4))
ax.set_xlim(0, 6.4); ax.set_ylim(-0.9, 5.2); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((0.1, 0.1), 6.2, 5.0, fill=False, ec=GRÅ, lw=1))
kryds(ax, 0.1, 6.3, 0.1, 5.1, 0.75)
ax.add_patch(Circle((2.6, 2.1), 0.38, color="#fecaca", ec=RØD, lw=2, zorder=5))
ax.text(2.6, 2.1, "+", fontsize=20, ha="center", va="center", color=RØD, zorder=6, fontweight="bold")
pil(ax, 3.0, 2.1, 5.2, 2.1, SORT, 3, 22); ax.text(5.3, 2.1, "v", fontsize=18, va="center")
pil(ax, 2.6, 2.5, 2.6, 4.4, GRØN, 3, 22); ax.text(2.8, 4.25, "F", fontsize=18, color=GRØN)
ax.text(3.2, -0.3, "B ind i tavlen (×)", fontsize=12, color=BLÅ, ha="center", va="top")
gem(fig, "lorentz-ladning")

# ---------- 6: højrehåndsreglen (perspektiv med gitter) ----------
# Tavlen = x-y-planen (forfra). Dybden ind i tavlen tegnes skråt op mod højre.
# Tjek: tommel x, pegefinger ind i tavlen (−z), langefinger: x × (−z) = +y -> op.
def P(x, y, d):                      # (x, y, dybde) -> tegneplan
    return (x + 0.62 * d, y + 0.42 * d)

def hoejrehaand(navn, lille=False):
    fs = 11 if lille else 13
    fig, ax = plt.subplots(figsize=(5.2, 4.6) if lille else (7.0, 5.8))
    ax.set_xlim(-0.9, 6.2); ax.set_ylim(-1.1, 5.6); ax.set_aspect("equal"); ax.axis("off")
    W, Hh, D = 3.6, 3.4, 3.0
    # "gulvet" (x–dybde-planen) med gitter: her ligger pegefingeren
    gulv = [P(0, 0, 0), P(W, 0, 0), P(W, 0, D), P(0, 0, D)]
    ax.add_patch(Polygon(gulv, closed=True, fc="#bfdbfe", ec=BLÅ, lw=0.8, alpha=0.45, zorder=3))
    for t in np.linspace(0, 1, 7):
        ax.plot(*zip(P(W * t, 0, 0), P(W * t, 0, D)), color="#60a5fa", lw=0.9, zorder=3)
        ax.plot(*zip(P(0, 0, D * t), P(W, 0, D * t)), color="#60a5fa", lw=0.9, zorder=3)
    # bagvæg (y–dybde) kun som stiplede kanter, så rummet kan ses
    for p0, p1 in ((P(0, Hh, 0), P(0, Hh, D)), (P(0, 0, D), P(0, Hh, D)), (P(W, 0, D), P(W, Hh, D)), (P(0, Hh, D), P(W, Hh, D))):
        ax.plot(*zip(p0, p1), color=GRÅ, lw=0.9, ls=":", zorder=1)
    # tavlen (x–y-planen) forrest, halvgennemsigtig med gitter
    ax.add_patch(Rectangle(P(0, 0, 0), W, Hh, fc="#f8fafc", ec=GRÅ, lw=1.2, alpha=0.5, zorder=2))
    for t in np.linspace(0, 1, 7):
        ax.plot([W * t, W * t], [0, Hh], color="#cbd5e1", lw=0.8, zorder=2)
        ax.plot([0, W], [Hh * t, Hh * t], color="#cbd5e1", lw=0.8, zorder=2)
    ax.text(W - 0.08, Hh - 0.12, "tavlen", fontsize=fs - 1, color=GRÅ, ha="right", va="top", zorder=3)
    # pilene
    pil(ax, *P(0, 0, 0), *P(W + 0.4, 0, 0), RØD, 4, 26)
    pil(ax, *P(0, 0, 0), *P(0, Hh + 0.4, 0), GRØN, 4, 26)
    pil(ax, *P(0, 0, 0), *P(0, 0, D), BLÅ, 4, 26)
    ax.plot(0, 0, "o", color=SORT, ms=6, zorder=5)
    ax.text(W + 0.5, -0.25, "tommelfinger\nv (eller I)", color=RØD, fontsize=fs, ha="center", va="top")
    bx, by = P(0, 0, D)
    ax.text(bx + 0.15, by + 0.05, "pegefinger: B\n(ind i tavlen)", color=BLÅ, fontsize=fs, ha="left", va="bottom")
    ax.text(-0.15, Hh + 0.5, "langefinger: F", color=GRØN, fontsize=fs, ha="right", va="bottom")
    gem(fig, navn)

hoejrehaand("hoejrehaandsreglen")
hoejrehaand("hoejrehaandsreglen-lille", lille=True)

# ---------- 6b: symbolerne × og • og elektronen ----------
fig, axs = plt.subplots(1, 4, figsize=(15, 4.4))
for ax in axs:
    ax.set_xlim(0, 4); ax.set_ylim(-0.9, 4.2); ax.set_aspect("equal"); ax.axis("off")
def felt(ax, tegn):
    for x in np.arange(0.5, 4, 0.75):
        for y in np.arange(0.4, 3.8, 0.75):
            if tegn == "x":
                ax.plot(x, y, marker="x", ms=9, mew=1.6, color=BLÅ, alpha=0.55)
            else:
                ax.add_patch(Circle((x, y), 0.13, fill=False, ec=BLÅ, lw=1.4, alpha=0.6))
                ax.plot(x, y, "o", color=BLÅ, ms=2.5, alpha=0.7)
# 1) ind i tavlen
ax = axs[0]; felt(ax, "x")
ax.add_patch(Circle((2.0, 2.0), 0.75, fc="white", ec=SORT, lw=2, zorder=5))
ax.plot([1.47, 2.53], [1.47, 2.53], color=SORT, lw=2.5, zorder=6); ax.plot([1.47, 2.53], [2.53, 1.47], color=SORT, lw=2.5, zorder=6)
ax.text(2, -0.25, "×  B ind i tavlen", ha="center", fontsize=14, fontweight="bold", color=BLÅ)
ax.text(2, -0.75, "du ser pilen bagfra (fjerene)", ha="center", fontsize=12)
# 2) ud af tavlen
ax = axs[1]; felt(ax, "o")
ax.add_patch(Circle((2.0, 2.0), 0.75, fc="white", ec=SORT, lw=2, zorder=5))
ax.plot(2.0, 2.0, "o", color=SORT, ms=12, zorder=6)
ax.text(2, -0.25, "•  B ud af tavlen", ha="center", fontsize=14, fontweight="bold", color=BLÅ)
ax.text(2, -0.75, "du ser pilen forfra (spidsen)", ha="center", fontsize=12)
# 3) proton i ×-felt: F op ;  4) elektron i ×-felt: F ned
for ax, q, navn in ((axs[2], +1, "proton"), (axs[3], -1, "elektron")):
    felt(ax, "x")
    ax.add_patch(Circle((1.3, 1.7), 0.3, color="#fecaca" if q > 0 else "#bfdbfe", ec=RØD if q > 0 else BLÅ, lw=2, zorder=5))
    ax.text(1.3, 1.7, "+" if q > 0 else "−", ha="center", va="center", fontsize=18, fontweight="bold", color=RØD if q > 0 else BLÅ, zorder=6)
    pil(ax, 1.65, 1.7, 3.3, 1.7, SORT, 3, 20); ax.text(3.35, 1.9, "v", fontsize=15)
    if q > 0:
        pil(ax, 1.3, 2.05, 1.3, 3.5, GRØN, 3, 20); ax.text(1.5, 3.25, "F", fontsize=15, color=GRØN)
    else:
        pil(ax, 1.3, 1.35, 1.3, 0.05, GRØN, 3, 20); ax.text(1.5, 0.25, "F", fontsize=15, color=GRØN)
    ax.text(2, -0.25, f"{navn} i et ×-felt", ha="center", fontsize=14, fontweight="bold")
    ax.text(2, -0.75, "kraften op" if q > 0 else "kraften vender: ned", ha="center", fontsize=12)
gem(fig, "kryds-og-prik")

# ---------- 7: felt om en leder (set ovenfra) ----------
fig, ax = plt.subplots(figsize=(5.6, 5.6))
ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect("equal"); ax.axis("off")
for r in (0.9, 1.6, 2.4):
    ax.add_patch(Circle((0, 0), r, fill=False, ec=BLÅ, lw=1.6))
    for t in (0.25 * math.pi, 1.25 * math.pi):           # mod uret
        x, y = r * math.cos(t), r * math.sin(t); tx, ty = -math.sin(t), math.cos(t)
        pil(ax, x - 0.12 * tx, y - 0.12 * ty, x + 0.12 * tx, y + 0.12 * ty, BLÅ, 1.6, 16)
ax.add_patch(Circle((0, 0), 0.32, color="#fde68a", ec=SORT, lw=2, zorder=4))
ax.plot(0, 0, "o", color=SORT, ms=6, zorder=5)
ax.text(0.42, -0.42, "I ud af\ntavlen (•)", fontsize=11, va="top")
cx, cy = 0.0, -1.6                                         # kompas: N langs feltlinjen (mod højre)
ax.add_patch(Circle((cx, cy), 0.42, color="white", ec=SORT, lw=1.5, zorder=6))
ax.add_patch(Polygon([(cx - 0.33, cy), (cx, cy + 0.08), (cx, cy - 0.08)], color=SYD, zorder=7))
ax.add_patch(Polygon([(cx + 0.33, cy), (cx, cy + 0.08), (cx, cy - 0.08)], color=NORD, zorder=7))
ax.annotate("", xy=(-1.6, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="<->", color=SORT, lw=1.3))
ax.text(-0.8, 0.12, "r", fontsize=14, ha="center")
ax.text(-2.95, 2.75, "set ovenfra", fontsize=11, color=GRÅ)
gem(fig, "felt-om-leder")

# ---------- 8: strømvægten ----------
# Set fra siden. Polerne: N til venstre, S til højre -> B peger mod højre (+x) i spalten.
# Strømmen ud af tavlen (+z):  F = I L × B = (+z) × (+x) = +y  -> kraften på lederen er OPAD.
# Newtons 3. lov: magneten (og vægten) får lige så stor kraft NEDAD -> vægten viser mere.
fig, ax = plt.subplots(figsize=(10, 6.6))
ax.set_xlim(0, 10); ax.set_ylim(-0.3, 6.6); ax.set_aspect("equal"); ax.axis("off")
# vægt
ax.add_patch(FancyBboxPatch((1.2, 0.0), 5.6, 1.0, boxstyle="round,pad=0,rounding_size=0.15", fc="#e5e7eb", ec=SORT, lw=1.5))
ax.add_patch(Rectangle((2.9, 0.22), 2.2, 0.56, fc="#ecfccb", ec=SORT, lw=1.2))
ax.text(4.0, 0.5, "+1,02 g", fontsize=14, ha="center", va="center", family="monospace")
ax.text(1.45, 0.5, "vægt", fontsize=12, va="center")
# magnet: U-formet jernåg med to poler
ax.add_patch(Rectangle((1.9, 1.0), 4.2, 0.6, fc="#9ca3af", ec=SORT, lw=1.3))
ax.add_patch(Rectangle((1.9, 1.6), 0.8, 2.4, fc="#9ca3af", ec=SORT, lw=1.3))
ax.add_patch(Rectangle((5.3, 1.6), 0.8, 2.4, fc="#9ca3af", ec=SORT, lw=1.3))
ax.add_patch(Rectangle((2.7, 2.3), 0.9, 1.3, fc=NORD, ec=SORT, lw=1.3))
ax.add_patch(Rectangle((4.4, 2.3), 0.9, 1.3, fc=SYD, ec=SORT, lw=1.3))
ax.text(3.15, 2.95, "N", color="white", fontsize=18, fontweight="bold", ha="center", va="center")
ax.text(4.85, 2.95, "S", color="white", fontsize=18, fontweight="bold", ha="center", va="center")
for yb in (2.5, 3.4):
    pil(ax, 3.65, yb, 4.35, yb, BLÅ, 1.5, 12)
ax.text(4.0, 2.05, "B", color=BLÅ, fontsize=15, ha="center")
# lederen (set fra enden) – holdes af et stativ, rører ikke magneten
ax.plot([4.0, 4.0, 8.2], [3.0, 6.1, 6.1], color="#a8a29e", lw=2.5, zorder=1)
ax.plot([8.2, 8.2], [6.1, 0.0], color="#a8a29e", lw=5, zorder=1)
ax.text(8.35, 4.6, "stativ", fontsize=12, color="#57534e")
ax.add_patch(Circle((4.0, 2.95), 0.22, color="#fdba74", ec=SORT, lw=1.6, zorder=6))
ax.plot(4.0, 2.95, "o", color=SORT, ms=4, zorder=7)
# kræfter
pil(ax, 4.0, 3.2, 4.0, 4.6, GRØN, 3, 22)
ax.text(4.15, 4.25, "F på lederen\n(opad)", color=GRØN, fontsize=12, va="center")
pil(ax, 6.5, 1.6, 6.5, 0.4, ORANGE, 3, 22)
ax.text(6.65, 1.25, "F på magneten\n(nedad)", color=ORANGE, fontsize=12, va="center")
ax.text(0.0, 5.9, "Lederen ses fra enden:\nstrømmen I går ud af tavlen (•)", fontsize=12, va="center")
ax.text(0.0, 4.9, "Lederen hænger fast i stativet\nog rører ikke magneten", fontsize=11, color=GRÅ, va="center")
gem(fig, "stroemvaegt")
print("figurer gemt i", UD)
