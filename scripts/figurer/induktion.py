"""Figurer til Emner A -> Magnetiske felter -> Induktion. Gemmes i static/img/induktion/.
Kør fra crsite-roden:  python3 scripts/figurer/induktion.py
Samme stil som scripts/figurer/magnetiske_felter.py (ingen mathtext i etiketter: svg.fonttype none).
"""
import math, os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, Rectangle, Polygon, Ellipse, Arc

plt.rcParams.update({"font.size": 12, "svg.fonttype": "none"})
UD = "static/img/induktion/"
os.makedirs(UD, exist_ok=True)
SORT, BLÅ, RØD, GRØN, GRÅ, ORANGE = "#0f172a", "#2563eb", "#dc2626", "#15803d", "#64748b", "#c2410c"
NORD, SYD, KOBBER = "#dc2626", "#2563eb", "#b45309"

def pil(ax, x0, y0, x1, y1, farve=SORT, lw=2.5, ms=18, z=4, **kw):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms,
                                 color=farve, lw=lw, shrinkA=0, shrinkB=0, zorder=z, **kw))

def gem(fig, navn):
    fig.savefig(UD + navn + ".svg", bbox_inches="tight")
    if os.environ.get("PREVIEW"):
        fig.savefig(os.environ["PREVIEW"] + navn + ".png", bbox_inches="tight", dpi=70)
    plt.close(fig)

def magnet(ax, x, y, w, h, n_til_hoejre=True, fs=16):
    """Stangmagnet, vandret. n_til_hoejre: N-polen er den højre halvdel."""
    venstre, hoejre = (SYD, NORD) if n_til_hoejre else (NORD, SYD)
    ax.add_patch(Rectangle((x, y), w / 2, h, color=venstre, zorder=5))
    ax.add_patch(Rectangle((x + w / 2, y), w / 2, h, color=hoejre, zorder=5))
    ax.text(x + w / 4, y + h / 2, "S" if n_til_hoejre else "N", color="white", fontsize=fs, fontweight="bold", ha="center", va="center", zorder=6)
    ax.text(x + 3 * w / 4, y + h / 2, "N" if n_til_hoejre else "S", color="white", fontsize=fs, fontweight="bold", ha="center", va="center", zorder=6)

def spole(ax, x0, x1, R, N, yc=0.0, lw=2.4, skraa=0.35):
    """Spole langs x-aksen set lidt skråt. Forreste halvdel af vindingerne fuld, bagerste lys."""
    t = np.linspace(0, 2 * math.pi * N, 2000)
    x = x0 + (x1 - x0) * t / t[-1]
    y, z = R * np.cos(t), R * np.sin(t)
    X, Y = x + skraa * z, yc + y
    foran = z >= 0
    ax.plot(np.where(~foran, X, np.nan), np.where(~foran, Y, np.nan), color="#e7c9a9", lw=lw, zorder=2)
    ax.plot(np.where(foran, X, np.nan), np.where(foran, Y, np.nan), color=KOBBER, lw=lw, zorder=6)
    return X, Y

# ---------- 1: flux og vinklen ----------
fig, axs = plt.subplots(1, 3, figsize=(14, 4.6))
for ax, (theta, titel, under) in zip(axs, [(0, "Vinkelret: størst flux", "Φ = B · A"),
                                           (55, "Skrå: mindre flux", "Φ = B · A · cos θ"),
                                           (90, "Parallel: ingen flux", "Φ = 0")]):
    ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2.4, 2.6); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(titel, fontsize=13, fontweight="bold")
    th = math.radians(theta)
    # sløjfen set fra siden: et linjestykke med længden 2.4; normalen n danner vinklen θ med B
    L = 1.2
    ex, ey = -math.sin(th), math.cos(th)            # retning langs sløjfen
    nx, ny = math.cos(th), math.sin(th)              # normal
    hoejde = abs(L * ey)                             # hvor langt sløjfen spænder lodret
    for yl in np.arange(-1.8, 1.81, 0.4):
        gennem = abs(yl) < hoejde - 1e-6
        ax.plot([-2.2, 2.2], [yl, yl], color=BLÅ if gennem else "#bfdbfe", lw=1.8 if gennem else 1.2, zorder=1)
        pil(ax, 1.9, yl, 2.25, yl, BLÅ if gennem else "#bfdbfe", 1.5, 12, z=1)
    ax.plot([-L * ex, L * ex], [-L * ey, L * ey], color=ORANGE, lw=6, solid_capstyle="round", zorder=5)
    pil(ax, 0, 0, 1.3 * nx, 1.3 * ny, SORT, 2.2, 16, z=6)
    ax.text(1.45 * nx + 0.05, 1.45 * ny + 0.05, "n", fontsize=14, style="italic", zorder=6)
    if 0 < theta < 90:
        ax.add_patch(Arc((0, 0), 1.4, 1.4, theta1=0, theta2=theta, color=SORT, lw=1.3, zorder=6))
        ax.text(0.85 * math.cos(th / 2), 0.85 * math.sin(th / 2), "θ", fontsize=14, zorder=6)
    ax.text(0, -2.25, under, ha="center", fontsize=14, color=SORT)
    ax.text(-2.2, 2.2, "B", fontsize=15, color=BLÅ, fontweight="bold")
gem(fig, "flux-vinkel")

# ---------- 2: spolen ----------
fig, ax = plt.subplots(figsize=(10, 4.6))
ax.set_xlim(-0.5, 10.2); ax.set_ylim(-2.6, 2.4); ax.set_aspect("equal"); ax.axis("off")
x0, x1, R = 2.0, 7.0, 1.2
# feltlinjer gennem spolen (når der går strøm): lige inde i spolen, buer udenfor
for yl in (-0.6, -0.2, 0.2, 0.6):
    ax.plot([0.2, 9.0], [yl, yl], color=BLÅ, lw=1.3, alpha=0.8, zorder=3)
pil(ax, 8.4, 0.2, 9.1, 0.2, BLÅ, 1.6, 14, z=3)
ax.text(9.2, 0.2, "B", fontsize=15, color=BLÅ, fontweight="bold", va="center")
spole(ax, x0, x1, R, N=10)
# tværsnitsarealet A
ax.add_patch(Ellipse((x0 - 0.05, 0), 2 * 0.35 * R, 2 * R, fc="#fde68a", ec=ORANGE, lw=1.5, alpha=0.75, zorder=4))
ax.annotate("A = tværsnitsarealet", xy=(x0 - 0.2, 0.9), xytext=(-0.4, 1.95), fontsize=12,
            arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.3), color=ORANGE)
# længden og antal vindinger
ax.annotate("", xy=(x0 + 0.2, -1.75), xytext=(x1 + 0.2, -1.75), arrowprops=dict(arrowstyle="<->", lw=1.3))
ax.text((x0 + x1) / 2 + 0.2, -2.15, "N = 10 vindinger på længden L", ha="center", fontsize=12)
ax.text(x1 + 0.6, -1.0, "én vinding =\nén tur rundt", fontsize=12, color=KOBBER)
# tilledninger fra spolens to ender
ax.plot([x0, x0], [R, 2.1], color=KOBBER, lw=2, zorder=1)
ax.plot([x1, x1], [R, 2.1], color=KOBBER, lw=2, zorder=1)
ax.text((x0 + x1) / 2, 2.0, "tilledninger", fontsize=11, color=KOBBER, ha="center")
gem(fig, "spole")

# ---------- 3: magnet gennem spole – Lenz' lov ----------
fig, axs = plt.subplots(1, 2, figsize=(14, 5.0))
for ax, ind in zip(axs, (True, False)):
    ax.set_xlim(-0.3, 9.8); ax.set_ylim(-3.2, 2.6); ax.set_aspect("equal"); ax.axis("off")
    spole(ax, 4.6, 8.6, 1.0, N=7, lw=2.0)
    magnet(ax, 0.4 if ind else 0.0, -0.35, 2.6, 0.7, n_til_hoejre=True)
    mx = 3.2 if ind else 2.8
    if ind:
        pil(ax, mx, 0.0, mx + 1.0, 0.0, SORT, 3, 22)
        ax.text(mx + 0.5, 0.35, "v", fontsize=15, style="italic", ha="center")
        titel = "Magneten skubbes IND: fluxen vokser"
        enden, farve, ord_ = "N", NORD, "frastøder"
    else:
        pil(ax, 1.9, 0.75, 0.7, 0.75, SORT, 3, 22)
        ax.text(1.3, 1.05, "v", fontsize=15, style="italic", ha="center")
        titel = "Magneten trækkes UD: fluxen aftager"
        enden, farve, ord_ = "S", SYD, "tiltrækker"
    ax.set_title(titel, fontsize=13, fontweight="bold")
    # spolens venstre ende bliver selv en pol
    ax.text(4.35, 1.55, f"spolens ende\nbliver {enden}", fontsize=12, color=farve, ha="center", fontweight="bold")
    ax.text(4.35, -1.75, f"→ {ord_} magneten", fontsize=12, color=farve, ha="center")
    # lille indsat: strømmen set fra magneten
    cx, cy = 8.0, -2.35
    ax.add_patch(Circle((cx, cy), 0.55, fill=False, ec=KOBBER, lw=2))
    if enden == "N":                    # inducerede felt peger mod magneten (mod beskueren) -> mod uret
        pil(ax, cx + 0.55, cy - 0.05, cx + 0.53, cy + 0.15, KOBBER, 2, 16)
        tekst = "strømmen set fra\nmagneten: mod uret"
    else:                               # inducerede felt peger væk fra beskueren -> med uret
        pil(ax, cx + 0.55, cy + 0.05, cx + 0.53, cy - 0.15, KOBBER, 2, 16)
        tekst = "strømmen set fra\nmagneten: med uret"
    ax.text(cx - 0.8, cy, tekst, fontsize=11, ha="right", va="center", color=KOBBER)
gem(fig, "lenz-magnet-spole")

# ---------- 4: generatoren ----------
fig, axs = plt.subplots(1, 2, figsize=(14, 4.8), gridspec_kw=dict(width_ratios=[1, 1.35]))
ax = axs[0]
ax.set_xlim(-3.2, 3.2); ax.set_ylim(-2.5, 2.6); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((-3.1, -1.4), 0.9, 2.8, color=NORD)); ax.text(-2.65, 0, "N", color="white", fontsize=20, fontweight="bold", ha="center", va="center")
ax.add_patch(Rectangle((2.2, -1.4), 0.9, 2.8, color=SYD)); ax.text(2.65, 0, "S", color="white", fontsize=20, fontweight="bold", ha="center", va="center")
for yl in (-1.0, -0.5, 0.0, 0.5, 1.0):
    ax.plot([-2.2, 2.2], [yl, yl], color="#93c5fd", lw=1.2, zorder=1)
    pil(ax, 1.6, yl, 1.95, yl, "#93c5fd", 1.3, 11, z=1)
# sløjfen drejet en vinkel om den lodrette akse (set skråt): et parallelogram
a = 0.9; hh = 1.5
loop = [(-a * 0.55, -hh - 0.25), (a * 0.55, -hh + 0.25), (a * 0.55, hh + 0.25), (-a * 0.55, hh - 0.25)]
ax.add_patch(Polygon(loop, closed=True, fill=False, ec=KOBBER, lw=3.5, zorder=3))
ax.plot([0, 0], [-2.3, 2.3], color=GRÅ, lw=1.2, ls="--", zorder=2)
ax.add_patch(Arc((0, 2.15), 1.4, 0.45, theta1=200, theta2=340, color=SORT, lw=1.8, zorder=4))
pil(ax, 0.55, 2.03, 0.72, 2.12, SORT, 1.8, 14)
ax.text(0.85, 2.25, "ω", fontsize=16)
ax.text(0, -2.5, "sløjfen drejer om den stiplede akse", ha="center", fontsize=12, color=GRÅ)
ax = axs[1]
t = np.linspace(0, 2.2, 400)
ax.plot(t, np.cos(2 * math.pi * t), color=BLÅ, lw=2, ls="--", label="flux Φ")
ax.plot(t, np.sin(2 * math.pi * t), color=RØD, lw=2.5, label="induceret spænding ε")
ax.axhline(0, color=SORT, lw=0.8)
for tt in (0.25, 0.75, 1.25, 1.75):
    ax.axvline(tt, color=GRÅ, lw=0.8, ls=":")
ax.set_xlabel("tid (omdrejninger)"); ax.set_yticks([])
ax.set_xlim(0, 2.2); ax.set_ylim(-1.35, 1.9)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.legend(loc="upper right", frameon=False, ncol=2, fontsize=12)
ax.text(0.27, -1.28, "ε størst, når Φ = 0:\nher ændrer fluxen sig hurtigst", fontsize=11, color=SORT)
gem(fig, "generator")

# ---------- 5: forsøget: to modsatte pulser ----------
# Magnet (dipol) falder lodret gennem en kort spole. Flux på aksen: Φ(z) ∝ a²/(a² + z²)^(3/2).
g, a, z0 = 9.82, 0.02, -0.15                      # m/s², spoleradius, start 15 cm over spolens midte
t = np.linspace(0, 0.30, 4000)
z = z0 + 0.5 * g * t ** 2
Phi = a ** 2 / (a ** 2 + z ** 2) ** 1.5
eps = -np.gradient(Phi, t)
eps /= np.max(np.abs(eps))
fig, ax = plt.subplots(figsize=(8.5, 4.2))
ax.plot(t * 1000, eps, color=RØD, lw=2.5)
ax.axhline(0, color=SORT, lw=0.8)
ax.set_xlabel("tid / ms"); ax.set_ylabel("induceret spænding ε")
ax.set_yticks([0]); ax.set_xlim(110, 230)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
i1, i2 = np.argmax(-eps), np.argmax(eps)
i1, i2 = (np.argmin(eps), np.argmax(eps)) if np.argmin(eps) < np.argmax(eps) else (np.argmax(eps), np.argmin(eps))
ax.annotate("magneten kører IND", xy=(t[i1] * 1000, eps[i1]), xytext=(115, eps[i1] * 0.7),
            arrowprops=dict(arrowstyle="-|>", color=SORT), fontsize=12)
ax.annotate("magneten kører UD\n(større fart: højere og smallere)", xy=(t[i2] * 1000, eps[i2]),
            xytext=(t[i2] * 1000 + 15, eps[i2] * 0.55), arrowprops=dict(arrowstyle="-|>", color=SORT), fontsize=12)
ax.text(185, -0.9, "Arealet under de to pulser\ner lige stort (modsat fortegn)", fontsize=11, color=GRÅ)
ax.set_ylim(-1.2, 1.2)
gem(fig, "to-pulser")
print("figurer gemt i", UD)
