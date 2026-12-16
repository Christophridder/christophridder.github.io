"""Figurer til Emner A -> Elbilens fysik -> Elmotoren. Gemmes i static/img/elmotor/.
Kør fra crsite-roden:  python3 scripts/figurer/elmotor.py
(Sæt PREVIEW=/sti/ for også at få små PNG-forhåndsvisninger.)

Samme stil og konventioner som scripts/figurer/magnetiske_felter.py:
retninger tjekket med F = I L × B (højrehåndsreglen: tommel I, pegefinger B, langefinger F).
Koordinater: x mod højre, y op, z ud af tavlen (mod dig). B mellem polerne peger mod højre (+x).
  strøm ud af tavlen (•) i felt mod højre -> F = z × x = +y  -> kraft OP
  strøm ind i tavlen (×) i felt mod højre -> kraft NED
"""
import math, os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, Rectangle, Polygon, Wedge, Arc

plt.rcParams.update({"font.size": 12, "svg.fonttype": "none"})
UD = "static/img/elmotor/"
os.makedirs(UD, exist_ok=True)
SORT, BLÅ, RØD, GRØN, GRÅ, ORANGE = "#0f172a", "#2563eb", "#dc2626", "#15803d", "#64748b", "#c2410c"
NORD, SYD = "#dc2626", "#2563eb"      # N rød, S blå
KOBBER, KOBBER2 = "#b45309", "#f59e0b"
LYSBLÅ = "#93c5fd"


def pil(ax, x0, y0, x1, y1, farve=SORT, lw=2.5, ms=18, z=4, stil="-|>"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=stil, mutation_scale=ms,
                                 color=farve, lw=lw, shrinkA=0, shrinkB=0, zorder=z))


def buepil(ax, cx, cy, r, fra, til, farve=SORT, lw=2, ms=16):
    """Bue fra vinkel 'fra' til 'til' (grader) med pilespids i 'til'-enden."""
    t = np.radians(np.linspace(fra, til, 60))
    ax.plot(cx + r * np.cos(t[:-3]), cy + r * np.sin(t[:-3]), color=farve, lw=lw, zorder=5)
    pil(ax, cx + r * np.cos(t[-6]), cy + r * np.sin(t[-6]), cx + r * np.cos(t[-1]), cy + r * np.sin(t[-1]),
        farve, lw, ms, z=5)


def prik(ax, x, y, r=0.22, farve=ORANGE):
    """Leder set fra enden, strøm UD af tavlen (•)."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=farve, lw=2.5, zorder=6))
    ax.add_patch(Circle((x, y), r * 0.28, color=SORT, zorder=7))


def kryds(ax, x, y, r=0.22, farve=ORANGE):
    """Leder set fra enden, strøm IND i tavlen (×)."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=farve, lw=2.5, zorder=6))
    d = r * 0.55
    ax.plot([x - d, x + d], [y - d, y + d], color=SORT, lw=2, zorder=7)
    ax.plot([x - d, x + d], [y + d, y - d], color=SORT, lw=2, zorder=7)


def gem(fig, navn):
    fig.savefig(UD + navn + ".svg", bbox_inches="tight")
    if os.environ.get("PREVIEW"):
        fig.savefig(os.environ["PREVIEW"] + navn + ".png", bbox_inches="tight", dpi=70)
    plt.close(fig)


def magneter(ax, x_ind=2.4, x_ud=3.2, h=1.6, feltlinjer=True):
    """N til venstre, S til højre, homogent felt mod højre imellem."""
    ax.add_patch(Rectangle((-x_ud, -h), x_ud - x_ind, 2 * h, color=NORD, zorder=2))
    ax.add_patch(Rectangle((x_ind, -h), x_ud - x_ind, 2 * h, color=SYD, zorder=2))
    ax.text(-(x_ind + x_ud) / 2, 0, "N", color="white", fontsize=20, fontweight="bold", ha="center", va="center", zorder=3)
    ax.text((x_ind + x_ud) / 2, 0, "S", color="white", fontsize=20, fontweight="bold", ha="center", va="center", zorder=3)
    if feltlinjer:
        for y in np.linspace(-h + 0.3, h - 0.3, 5):
            ax.plot([-x_ind, x_ind], [y, y], color=LYSBLÅ, lw=1.2, zorder=1)
            pil(ax, 0.9, y, 1.25, y, LYSBLÅ, 1.2, 12, z=1)


# ======================================================================
# 1: DC-motoren i perspektiv (skrå projektion)
# ======================================================================
C, A = 0.6, math.radians(42)        # dybde tegnes skråt op mod højre


def P(x, y, z):
    """3D -> 2D. z ud af tavlen (mod dig); z < 0 ligger længere væk og tegnes op/til højre."""
    return x - C * z * math.cos(A), y - C * z * math.sin(A)


def flade(ax, pkt, **kw):
    ax.add_patch(Polygon([P(*p) for p in pkt], closed=True, **kw))


def kasse(ax, x0, x1, y0, y1, z0, z1, farve, tekst):
    # synlige flader: top, højre side, forside (z = z1 er forrest)
    flade(ax, [(x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)], fc=farve, ec=SORT, lw=1, alpha=0.75, zorder=2)
    flade(ax, [(x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1)], fc=farve, ec=SORT, lw=1, alpha=0.6, zorder=2)
    flade(ax, [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], fc=farve, ec=SORT, lw=1, zorder=2)
    ax.text(*P((x0 + x1) / 2, (y0 + y1) / 2, z1), tekst, color="white", fontsize=22,
            fontweight="bold", ha="center", va="center", zorder=3)


def linje3(ax, a, b, **kw):
    (x0, y0), (x1, y1) = P(*a), P(*b)
    ax.plot([x0, x1], [y0, y1], **kw)


def pil3(ax, a, b, farve=SORT, lw=2.5, ms=18, z=8):
    (x0, y0), (x1, y1) = P(*a), P(*b)
    pil(ax, x0, y0, x1, y1, farve, lw, ms, z)


fig, ax = plt.subplots(figsize=(10, 7.4))
ax.set_xlim(-5.6, 7.4); ax.set_ylim(-4.4, 4.4); ax.set_aspect("equal"); ax.axis("off")
b, L = 1.2, 3.0                               # halv bredde og længde af vindingen
zf, zb = 0.0, -L                              # forreste og bageste ende af vindingen
kasse(ax, -4.2, -3.0, -1.3, 1.3, -3.6, 0.5, NORD, "N")
# feltlinjer mellem polerne (over og under vindingen)
for y in (-1.0, 1.0):
    for z in (0.2, -1.6, -3.4):
        linje3(ax, (-3.0, y, z), (3.0, y, z), color=LYSBLÅ, lw=1.3, zorder=1)
        pil3(ax, (0.3, y, z), (0.75, y, z), LYSBLÅ, 1.3, 12, z=1)
# akse
linje3(ax, (0, 0, -4.6), (0, 0, zb), color=GRÅ, lw=3, zorder=3, solid_capstyle="round")
linje3(ax, (0, 0, zf + 0.2), (0, 0, 2.0), color=GRÅ, lw=3, zorder=3, solid_capstyle="round")
# vindingen: højre leder går bagud (−z), bagstykket mod venstre, venstre leder fremad (+z)
kob = dict(color=KOBBER, lw=6, solid_capstyle="round", zorder=5)
linje3(ax, (b, 0, zf), (b, 0, zb), **kob)
linje3(ax, (b, 0, zb), (-b, 0, zb), **kob)
linje3(ax, (-b, 0, zb), (-b, 0, zf), **kob)
# tilledninger til kommutatoren
zk = 1.6
linje3(ax, (b, 0, zf), (0.18, 0.12, zk - 0.35), color=KOBBER, lw=3, zorder=5)
linje3(ax, (-b, 0, zf), (-0.18, -0.12, zk - 0.35), color=KOBBER, lw=3, zorder=5)
# kommutator: to halvringe (skillelinjer foroven og forneden), forfladen tegnes i sand form
kx, ky = P(0, 0, zk); rk = 0.42
kbx, kby = P(0, 0, zk - 0.35)
ax.add_patch(Circle((kbx, kby), rk, fc="#92400e", ec=SORT, lw=1, zorder=6))
ax.add_patch(Wedge((kx, ky), rk, -82, 82, fc=KOBBER2, ec=SORT, lw=1, zorder=7))
ax.add_patch(Wedge((kx, ky), rk, 98, 262, fc=KOBBER2, ec=SORT, lw=1, zorder=7))
ax.add_patch(Circle((kx, ky), 0.09, color=GRÅ, zorder=8))
# børster (kul) i venstre og højre side
bw, bh = 0.55, 0.32
ax.add_patch(Rectangle((kx + rk, ky - bh / 2), bw, bh, fc="#334155", ec=SORT, zorder=8))
ax.add_patch(Rectangle((kx - rk - bw, ky - bh / 2), bw, bh, fc="#334155", ec=SORT, zorder=8))
# ledninger til batteriet
yb = -3.4
hx, vx = kx + rk + bw, kx - rk - bw
ax.plot([hx, hx + 0.9, hx + 0.9, 0.35 + kx], [ky, ky, yb, yb], color=SORT, lw=1.8, zorder=4)
ax.plot([vx, vx - 0.9, vx - 0.9, kx - 0.35], [ky, ky, yb, yb], color=SORT, lw=1.8, zorder=4)
# batterisymbol: lang streg = +
ax.plot([kx + 0.35, kx + 0.35], [yb - 0.55, yb + 0.55], color=SORT, lw=2.5)
ax.plot([kx + 0.05, kx + 0.05], [yb - 0.28, yb + 0.28], color=SORT, lw=5)
ax.plot([kx + 0.05, kx - 0.35], [yb, yb], color=SORT, lw=1.8)
ax.text(kx + 0.75, yb + 0.45, "+", fontsize=18, ha="center", va="center")
ax.text(kx - 0.45, yb + 0.45, "−", fontsize=18, ha="center", va="center")
ax.text(kx + 0.2, yb - 0.85, "batteri (jævnspænding)", ha="center", fontsize=12)
# S-magneten tegnes til sidst, så den ligger foran bagstykket
kasse(ax, 3.0, 4.2, -1.3, 1.3, -3.6, 0.5, SYD, "S")
# B
bx0, by0 = P(-2.4, 2.2, 0.5)
pil(ax, bx0, by0, bx0 + 1.3, by0, BLÅ, 3, 20, z=9)
ax.text(bx0 + 1.45, by0, "B", color=BLÅ, fontsize=17, fontweight="bold", va="center")
# strømpile langs vindingen
pil3(ax, (b, 0, -0.6), (b, 0, -1.3), SORT, 2, 15, z=9)
pil3(ax, (0.3, 0, zb), (-0.3, 0, zb), SORT, 2, 15, z=9)
pil3(ax, (-b, 0, -1.9), (-b, 0, -1.2), SORT, 2, 15, z=9)
ax.text(*P(b + 0.25, 0.3, -0.9), "I", fontsize=16, ha="center", va="center")
ax.text(*P(-b - 0.3, -0.3, -1.9), "I", fontsize=16, ha="center", va="center")
# kræfter: venstre leder op, højre leder ned
pil3(ax, (-b, 0.05, -1.5), (-b, 1.25, -1.5), GRØN, 3.2, 22, z=10)
pil3(ax, (b, -0.05, -1.5), (b, -1.25, -1.5), GRØN, 3.2, 22, z=10)
ax.text(*P(-b + 0.35, 1.0, -1.5), "F", fontsize=17, color=GRØN, ha="center", va="center", fontweight="bold")
ax.text(*P(b + 0.4, -1.0, -1.5), "F", fontsize=17, color=GRØN, ha="center", va="center", fontweight="bold")
# omdrejningsretning (med uret set forfra) ved akseenden bagerst
ex, ey = P(0, 0, -4.6)
buepil(ax, ex, ey, 0.55, 150, -80, SORT, 2, 15)
# tekster
ax.text(ex + 0.75, ey + 0.35, "drejer med uret\n(set forfra)", fontsize=11, va="center")
ax.annotate("kommutator\n(delt ring)", xy=(kx - 0.1, ky - 0.35), xytext=(kx - 3.6, ky - 1.3),
            fontsize=11, ha="center", arrowprops=dict(arrowstyle="-", color=GRÅ, lw=1))
ax.annotate("børste (kul)", xy=(kx + rk + bw / 2, ky - bh / 2), xytext=(kx + 2.9, ky - 1.0),
            fontsize=11, ha="center", arrowprops=dict(arrowstyle="-", color=GRÅ, lw=1))
ax.annotate("vinding af kobbertråd", xy=P(-0.6, 0, zb), xytext=(-2.2, 4.0),
            fontsize=11, ha="center", arrowprops=dict(arrowstyle="-", color=GRÅ, lw=1))
ax.annotate("akse", xy=P(0, 0, -4.2), xytext=(0.4, 4.0),
            fontsize=11, ha="center", arrowprops=dict(arrowstyle="-", color=GRÅ, lw=1))
gem(fig, "dc-motor")

# ======================================================================
# 2: Kraftmomentet på vindingen i tre stillinger (set fra enden)
# ======================================================================
fig, axs = plt.subplots(1, 3, figsize=(15, 5.2))
r = 1.35
for ax, (vinkel, titel, under) in zip(axs, [
        (0, "Vindingen vandret", "θ = 90°:  størst moment\nfluxen Φ = 0"),
        (45, "Drejet 45°", "θ = 45°:  mindre moment\n(armen er kortere)"),
        (90, "Vindingen lodret", "θ = 0°:  intet moment\nfluxen Φ er størst")]):
    ax.set_xlim(-3.4, 3.4); ax.set_ylim(-3.9, 2.7); ax.set_aspect("equal"); ax.axis("off")
    magneter(ax, 2.4, 3.2, 1.6)
    v = math.radians(vinkel)
    xl, yl = -r * math.cos(v), r * math.sin(v)          # venstre leder (•), drejer med uret
    xr, yr = -xl, -yl                                   # højre leder (×)
    ax.plot([xl, xr], [yl, yr], color=KOBBER, lw=3, ls="--", zorder=4)
    ax.add_patch(Circle((0, 0), 0.09, color=SORT, zorder=6))
    # normalvektor n (vinkelret på vindingens plan)
    nx, ny = math.sin(v), math.cos(v)
    pil(ax, 0, 0, 0.95 * nx, 0.95 * ny, GRÅ, 1.6, 13, z=5)
    ax.text(1.15 * nx + 0.12, 1.15 * ny, "n", color=GRÅ, fontsize=14, style="italic", va="center")
    prik(ax, xl, yl); kryds(ax, xr, yr)
    pil(ax, xl, yl + 0.25, xl, yl + 1.15, GRØN, 3, 20, z=8)
    pil(ax, xr, yr - 0.25, xr, yr - 1.15, GRØN, 3, 20, z=8)
    ax.text(xl - 0.3, yl + 0.85, "F", color=GRØN, fontsize=15, fontweight="bold", ha="center")
    ax.text(xr + 0.3, yr - 0.95, "F", color=GRØN, fontsize=15, fontweight="bold", ha="center")
    if vinkel < 90:
        # kraftens virkelinje og armen
        ax.plot([xl, xl], [-1.75, 2.0], color=GRØN, lw=1, ls=":", zorder=3)
        ax.annotate("", xy=(xl, -1.95), xytext=(0, -1.95), arrowprops=dict(arrowstyle="<->", lw=1.3))
        ax.plot([0, 0], [-1.75, -2.1], color=SORT, lw=0.8)
        ax.text(xl / 2, -2.2, "arm", ha="center", va="top", fontsize=11)
        buepil(ax, 0, 0, 0.55, 140, 40, SORT, 1.8, 13)
    ax.set_title(titel, fontsize=14, fontweight="bold")
    ax.text(0, -2.95, under, ha="center", va="top", fontsize=12)
gem(fig, "sloejfe-moment")

# ======================================================================
# 3: Kommutatoren vender strømmen hver halve omgang
# ======================================================================
fig, axs = plt.subplots(1, 3, figsize=(15, 5.6))
r, rk = 1.5, 0.42
for k, ax in enumerate(axs):
    ax.set_xlim(-3.4, 3.4); ax.set_ylim(-3.1, 2.4); ax.set_aspect("equal"); ax.axis("off")
    magneter(ax, 2.4, 3.2, 1.6)
    a_venstre = (k == 0)
    xa = -r if a_venstre else r
    xb = -xa
    ax.plot([-r, r], [0, 0], color=KOBBER, lw=3, ls="--", zorder=4)
    if k < 2:
        # delt ring: A-halvdelen sidder på A's side, B-halvdelen på B's side
        sa = (98, 262) if a_venstre else (-82, 82)
        sb = (-82, 82) if a_venstre else (98, 262)
        ax.add_patch(Wedge((0, 0), rk, *sa, fc=ORANGE, ec=SORT, lw=1, zorder=7))
        ax.add_patch(Wedge((0, 0), rk, *sb, fc=KOBBER2, ec=SORT, lw=1, zorder=7))
        ax.text(-0.21 if a_venstre else 0.21, 0, "A", fontsize=9, ha="center", va="center", color="white", zorder=8, fontweight="bold")
        ax.text(0.21 if a_venstre else -0.21, 0, "B", fontsize=9, ha="center", va="center", color=SORT, zorder=8, fontweight="bold")
    else:
        ax.add_patch(Circle((0, 0), rk, fc="#e5e7eb", ec=SORT, lw=1, zorder=7))
    # børster: − til venstre, + til højre
    ax.add_patch(Rectangle((rk, -0.15), 0.5, 0.3, fc="#334155", zorder=8))
    ax.add_patch(Rectangle((-rk - 0.5, -0.15), 0.5, 0.3, fc="#334155", zorder=8))
    ax.text(rk + 0.62, 0.0, "+", fontsize=16, va="center", fontweight="bold")
    ax.text(-rk - 0.62, 0.0, "−", fontsize=16, va="center", ha="right", fontweight="bold")
    # strøm: med kommutator løber strømmen altid IND (×) i lederen til højre
    if k < 2:
        kryds(ax, r, 0); prik(ax, -r, 0)
        pil(ax, -r, 0.3, -r, 1.3, GRØN, 3, 20, z=8); pil(ax, r, -0.3, r, -1.3, GRØN, 3, 20, z=8)
    else:   # uden kommutator: A beholder sin strøm (•), selv om den nu er til højre
        prik(ax, r, 0); kryds(ax, -r, 0)
        pil(ax, r, 0.3, r, 1.3, RØD, 3, 20, z=8); pil(ax, -r, -0.3, -r, -1.3, RØD, 3, 20, z=8)
    ax.text(xa, 0.45 if xa < 0 else -0.55, "A", fontsize=14, fontweight="bold", ha="center",
            va="center", color=ORANGE, zorder=9,
            bbox=dict(fc="white", ec="none", pad=0.5))
    ax.text(xb, -0.55 if xb > 0 else 0.45, "B", fontsize=14, fontweight="bold", ha="center",
            va="center", color=KOBBER, zorder=9, bbox=dict(fc="white", ec="none", pad=0.5))
    if k < 2:
        buepil(ax, 0, 0, 2.05, 150, 30, GRØN, 2, 16)
    else:
        buepil(ax, 0, 0, 2.05, 30, 150, RØD, 2, 16)
titler = ["Start: A til venstre", "En halv omgang senere\n– med kommutator", "En halv omgang senere\n– uden kommutator"]
tekster = ["Strømmen går ind (×) i B og ud (•) af A.\nVenstre side op, højre side ned: med uret.",
           "Ringen har drejet med. Nu går strømmen\nind i A. Højre side ned igen: med uret ✓",
           "A har stadig strømmen ud (•).\nNu skubbes højre side OP: mod uret – forkert vej!\nMotoren vipper frem og tilbage."]
for ax, t, s in zip(axs, titler, tekster):
    ax.set_title(t, fontsize=14, fontweight="bold")
    ax.text(0, -2.3, s, ha="center", va="top", fontsize=11.5)
gem(fig, "kommutator")

# ======================================================================
# 4: Kraftmomentet som funktion af vinklen
# ======================================================================
th = np.linspace(0, 720, 1441)
s = np.sin(np.radians(th))
fig, axs = plt.subplots(3, 1, figsize=(9, 7.6), sharex=True)
tre = sum(np.abs(np.sin(np.radians(th - k * 60))) for k in range(3)) / 2
for ax, y, farve, titel in [
        (axs[0], s, RØD, "Uden kommutator: momentet skifter fortegn – i gennemsnit 0"),
        (axs[1], np.abs(s), GRØN, "Med kommutator: momentet har altid samme fortegn, men bumper"),
        (axs[2], tre, BLÅ, "Tre vindinger forskudt 60°: næsten jævnt moment")]:
    ax.axhline(0, color=GRÅ, lw=0.8)
    ax.plot(th, y, color=farve, lw=2.4)
    ax.fill_between(th, 0, y, color=farve, alpha=0.12)
    ax.set_ylim(-1.25, 1.65); ax.set_yticks([-1, 0, 1]); ax.set_yticklabels(["−M maks", "0", "M maks"])
    ax.set_title(titel, fontsize=12.5, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylabel("M")
for x in (180, 360, 540):
    axs[1].annotate("dødpunkt", xy=(x, 0), xytext=(x, -0.85), ha="center", fontsize=10,
                    arrowprops=dict(arrowstyle="->", color=GRÅ, lw=1))
axs[2].set_xticks(range(0, 721, 90))
axs[2].set_xlabel("vinkel θ mellem B og vindingens normal (grader) – to hele omgange")
fig.tight_layout()
gem(fig, "moment-graf")

# ======================================================================
# 5: Modinduktion: kredsløbet og opstarten
# ======================================================================
fig, (ax, ax2) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw=dict(width_ratios=[1, 1.35]))
ax.set_xlim(-0.3, 6.3); ax.set_ylim(-0.6, 4.6); ax.set_aspect("equal"); ax.axis("off")
# ledninger
ax.plot([1, 1, 5, 5, 1, 1], [2.6, 4, 4, 0.5, 0.5, 1.6], color=SORT, lw=2)
# batteri U (lodret, + foroven)
ax.plot([0.55, 1.45], [2.6, 2.6], color=SORT, lw=2.5)
ax.plot([0.75, 1.25], [2.25, 2.25], color=SORT, lw=5)
ax.plot([1, 1], [2.25, 1.6], color=SORT, lw=2)
ax.text(0.45, 2.75, "+", fontsize=15, ha="center")
ax.text(0.2, 2.15, "U", fontsize=17, ha="center", va="center", style="italic")
ax.text(0.2, 1.7, "batteri", fontsize=10, ha="center", va="center")
# modstand R (vindingernes resistans)
ax.add_patch(Rectangle((2.3, 3.75), 1.4, 0.5, fc="white", ec=SORT, lw=2, zorder=3))
ax.text(3.0, 4.55, "R  (trådens resistans)", fontsize=12, ha="center")
# motoren som en modspænding
ax.add_patch(Circle((5, 2.25), 0.65, fc="#fef3c7", ec=SORT, lw=2, zorder=3))
ax.text(5, 2.25, "M", fontsize=18, ha="center", va="center", fontweight="bold", zorder=4)
ax.text(5.8, 2.75, "+", fontsize=15, ha="center")
ax.text(5.85, 1.95, "ε", fontsize=18, ha="left", va="center", style="italic")
ax.text(5.25, 1.25, "modspænding\n(modinduktion)", fontsize=10, ha="left", va="top")
# strømretning
pil(ax, 2.0, 4, 2.25, 4, SORT, 2, 16); ax.text(1.75, 4.25, "I", fontsize=15, style="italic")
ax.text(3.0, 0.0, "U = ε + R · I", fontsize=16, ha="center", va="center")
# graf: opstart
U, R, epsmax, tau = 12.0, 0.80, 10.8, 0.30
t = np.linspace(0, 1.6, 400)
eps = epsmax * (1 - np.exp(-t / tau))
I = (U - eps) / R
ax2.plot(t, U + 0 * t, color=SORT, lw=1.6, ls="--", label="batteriets spænding U")
ax2.plot(t, eps, color=ORANGE, lw=2.5, label="modspænding ε (vokser med farten)")
ax2.set_xlabel("tid efter start (s)"); ax2.set_ylabel("spænding (V)")
ax2.set_ylim(0, 13.5); ax2.set_xlim(0, 1.6)
ax2.spines[["top"]].set_visible(False)
ax3 = ax2.twinx()
ax3.plot(t, I, color=BLÅ, lw=2.5, label="strøm I")
ax3.set_ylabel("strøm (A)", color=BLÅ); ax3.tick_params(axis="y", colors=BLÅ)
ax3.set_ylim(0, 16.875); ax3.spines[["top"]].set_visible(False)
ax3.annotate("startstrøm U/R = 15 A", xy=(0.01, 15), xytext=(0.25, 15.6), color=BLÅ, fontsize=11,
             arrowprops=dict(arrowstyle="->", color=BLÅ))
ax3.annotate("ved fuld fart: 1,5 A", xy=(1.5, 1.5), xytext=(0.95, 4.2), color=BLÅ, fontsize=11,
             arrowprops=dict(arrowstyle="->", color=BLÅ))
h1, l1 = ax2.get_legend_handles_labels(); h2, l2 = ax3.get_legend_handles_labels()
ax2.legend(h1 + h2, l1 + l2, loc="center right", fontsize=10, frameon=False)
ax2.set_title("Opstart af en 12 V-motor med R = 0,80 Ω", fontsize=12.5)
fig.tight_layout()
gem(fig, "modinduktion")

# ======================================================================
# 6: Trefaset strøm giver et drejefelt
# ======================================================================
fig, (ax, ax2) = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw=dict(width_ratios=[1.25, 1]))
FASE = [RØD, GRØN, BLÅ]
wt = np.linspace(0, 360, 721)
for k in range(3):
    ax.plot(wt, np.cos(np.radians(wt - 120 * k)), color=FASE[k], lw=2.3, label=f"strøm i spole {k + 1}")
ax.axhline(0, color=GRÅ, lw=0.8)
TID = [(0, "t₁", "#111827"), (60, "t₂", "#7c2d12"), (120, "t₃", "#a16207")]
for x, nav, f in TID:
    ax.axvline(x, color=f, lw=1.2, ls=":")
    ax.text(x + 4, 1.12, nav, fontsize=13, color=f)
ax.set_xlim(0, 360); ax.set_ylim(-1.25, 1.3); ax.set_xticks(range(0, 361, 60))
ax.set_xlabel("tid (én periode = 360°)"); ax.set_yticks([-1, 0, 1]); ax.set_ylabel("strøm")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="lower center", ncol=3, fontsize=10, frameon=False, bbox_to_anchor=(0.5, -0.35))
ax.set_title("Tre vekselstrømme, forskudt 120° (en tredjedel periode)", fontsize=12.5)
# stator set fra enden
ax2.set_xlim(-2.7, 2.7); ax2.set_ylim(-2.7, 2.7); ax2.set_aspect("equal"); ax2.axis("off")
ax2.add_patch(Circle((0, 0), 2.3, fc="none", ec=GRÅ, lw=10, alpha=0.35))
for k in range(3):
    phi = math.radians(120 * k)
    for sgn, nav in ((1, f"{k + 1}"), (-1, f"{k + 1}′")):
        cx, cy = sgn * 2.3 * math.cos(phi), sgn * 2.3 * math.sin(phi)
        ax2.add_patch(Circle((cx, cy), 0.28, fc="white", ec=FASE[k], lw=3, zorder=3))
        ax2.text(cx, cy, nav, fontsize=10, ha="center", va="center", color=FASE[k], fontweight="bold", zorder=4)
    ax2.plot([-1.95 * math.cos(phi), 1.95 * math.cos(phi)], [-1.95 * math.sin(phi), 1.95 * math.sin(phi)],
             color=FASE[k], lw=0.8, ls=":", zorder=1)
for x, nav, f in TID:
    w = math.radians(x)
    bx, by = 1.5 * math.cos(w), 1.5 * math.sin(w)
    pil(ax2, 0, 0, bx, by, f, 3, 20, z=5)
    ax2.text(1.75 * math.cos(w), 1.75 * math.sin(w), nav, fontsize=13, color=f, ha="center", va="center")
buepil(ax2, 0, 0, 0.75, 10, 115, SORT, 1.8, 14)
ax2.add_patch(Circle((0, 0), 0.08, color=SORT, zorder=6))
ax2.set_title("Det samlede felt B drejer rundt\n– samme styrke hele tiden", fontsize=12.5)
fig.tight_layout()
gem(fig, "drejefelt")

# ======================================================================
# 7: To slags rotorer i elbiler
# ======================================================================
fig, axs = plt.subplots(1, 2, figsize=(12, 6.0))
for k, ax in enumerate(axs):
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-3.6, 3.4); ax.set_aspect("equal"); ax.axis("off")
    # stator med spoler i noter
    ax.add_patch(Circle((0, 0), 2.45, fc="#e5e7eb", ec=SORT, lw=1.5))
    ax.add_patch(Circle((0, 0), 1.75, fc="white", ec=SORT, lw=1.5))
    for i in range(12):
        v = math.radians(15 + 30 * i)
        ax.add_patch(Circle((2.05 * math.cos(v), 2.05 * math.sin(v)), 0.17, fc=KOBBER2, ec=KOBBER, lw=1.2, zorder=3))
    ax.text(0, 3.1, "stator (står stille) med spoler", ha="center", fontsize=11)
    ax.add_patch(Circle((0, 0), 1.6, fc="#cbd5e1", ec=SORT, lw=1.5, zorder=2))
    w = math.radians(40)          # drejefeltets retning lige nu
    if k == 0:
        # permanentmagnet-rotor: nordpol peger (næsten) langs feltet
        rv = math.radians(28)
        ax.add_patch(Wedge((0, 0), 1.6, math.degrees(rv) - 90, math.degrees(rv) + 90, fc=NORD, ec=SORT, zorder=3))
        ax.add_patch(Wedge((0, 0), 1.6, math.degrees(rv) + 90, math.degrees(rv) + 270, fc=SYD, ec=SORT, zorder=3))
        ax.text(0.85 * math.cos(rv), 0.85 * math.sin(rv), "N", color="white", fontsize=22, fontweight="bold", ha="center", va="center", zorder=4)
        ax.text(-0.85 * math.cos(rv), -0.85 * math.sin(rv), "S", color="white", fontsize=22, fontweight="bold", ha="center", va="center", zorder=4)
        ax.set_title("Synkronmotor\nmed permanente magneter", fontsize=14, fontweight="bold")
        tekst = ("Rotoren ER en magnet. Den følger\ndrejefeltet i takt – samme omdrejningstal.\n"
                 "Meget effektiv. Kræver neodym-magneter.")
    else:
        # kortslutningsrotor: stænger, inducerede strømme ind/ud
        for i in range(14):
            v = math.radians(360 / 14 * i + 5)
            x, y = 1.3 * math.cos(v), 1.3 * math.sin(v)
            # retning af induceret strøm: fortegn efter side af feltet
            s_ = math.cos(v - w)   # induceret strøm ∝ B_r: • hvor feltet går ud, × modsat (tjek: F = I B_r u_θ trækker med feltet)
            if abs(s_) < 0.2:
                ax.add_patch(Circle((x, y), 0.15, fc="#94a3b8", ec=SORT, lw=1, zorder=4))
            elif s_ > 0:
                prik(ax, x, y, 0.15, SORT)
            else:
                kryds(ax, x, y, 0.15, SORT)
        ax.add_patch(Circle((0, 0), 0.25, fc=GRÅ, zorder=4))
        ax.set_title("Induktionsmotor\n(asynkronmotor)", fontsize=14, fontweight="bold")
        tekst = ("Rotoren er stænger af aluminium/kobber.\nDrejefeltet inducerer strømme i dem,\n"
                 "og Laplace-kraften trækker rotoren med.\nRotoren halter lidt efter (slip).")
    pil(ax, 0, 0, 2.3 * math.cos(w), 2.3 * math.sin(w), BLÅ, 3, 22, z=6)
    ax.text(2.55 * math.cos(w), 2.55 * math.sin(w), "B", color=BLÅ, fontsize=16, fontweight="bold", ha="center", va="center", zorder=7,
            bbox=dict(fc="white", ec="none", pad=0.3))
    buepil(ax, 0, 0, 2.75, 15, 75, BLÅ, 1.8, 14)
    ax.text(0, -2.7, tekst, ha="center", va="top", fontsize=11.5)
gem(fig, "rotorer")
print("Figurer gemt i", UD)
