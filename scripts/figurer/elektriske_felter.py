"""Figurer til Emner A -> Elektriske felter. Gemmes i static/img/elektriske-felter/."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle

plt.rcParams.update({"font.size": 12, "svg.fonttype": "none"})
UD = "static/img/elektriske-felter/"
RØD, BLÅ, GRÅ = "#dc2626", "#2563eb", "#64748b"

def ladning(ax, x, y, q, r=0.32):
    ax.add_patch(Circle((x, y), r, color=RØD if q > 0 else BLÅ, zorder=5))
    ax.text(x, y - 0.02, "+" if q > 0 else "−", color="white", ha="center", va="center", fontsize=20, fontweight="bold", zorder=6)

def pil(ax, p0, p1, farve="#0f172a", lw=2.5):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=20, color=farve, lw=lw, zorder=4))

# ---------- Figur 1: kræfter mellem punktladninger ----------
fig, ax = plt.subplots(figsize=(9, 5.4))
ax.set_xlim(-0.5, 9.5); ax.set_ylim(-0.6, 6.3); ax.set_aspect("equal"); ax.axis("off")
rækker = [(5.2, +1, +1, "Ens ladninger frastøder hinanden"),
          (3.0, -1, -1, "Ens ladninger frastøder hinanden"),
          (0.8, +1, -1, "Modsatte ladninger tiltrækker hinanden")]
for y, q1, q2, tekst in rækker:
    x1, x2 = 3.0, 6.0
    ladning(ax, x1, y, q1); ladning(ax, x2, y, q2)
    if q1 * q2 > 0:
        pil(ax, (x1 - 0.4, y), (x1 - 1.6, y)); pil(ax, (x2 + 0.4, y), (x2 + 1.6, y))
    else:
        pil(ax, (x1 + 0.4, y), (x1 + 1.3, y)); pil(ax, (x2 - 0.4, y), (x2 - 1.3, y))
    ax.text(4.5, y + 0.62, tekst, ha="center", fontsize=12, color="#0f172a")
    ax.text(x1 - 1.1 if q1 * q2 > 0 else x1 + 0.85, y - 0.42, "$F$", ha="center", fontsize=13)
    ax.text(x2 + 1.1 if q1 * q2 > 0 else x2 - 0.85, y - 0.42, "$F$", ha="center", fontsize=13)
# afstanden r
ax.annotate("", (6.0, -0.35), (3.0, -0.35), arrowprops=dict(arrowstyle="<->", color=GRÅ, lw=1.5))
ax.text(4.5, -0.6, "$r$ = afstanden mellem centrene", ha="center", color=GRÅ, fontsize=11)
fig.savefig(UD + "punktladninger-kraefter.svg", bbox_inches="tight")

# ---------- Figur 2: feltlinjer ----------
fig, axs = plt.subplots(1, 4, figsize=(14, 4))
titler = ["Positiv punktladning", "Negativ punktladning", "To modsatte ladninger", "Mellem to plader: homogent felt"]
for ax, tt in zip(axs, titler):
    ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(tt, fontsize=12)
# Radiale felter
for ax, q in [(axs[0], 1), (axs[1], -1)]:
    for v in np.linspace(0, 2 * np.pi, 12, endpoint=False):
        r0, r1 = 0.42, 1.85
        p0, p1 = (r0 * np.cos(v), r0 * np.sin(v)), (r1 * np.cos(v), r1 * np.sin(v))
        ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=GRÅ, lw=1.3)
        m = 1.2
        a, b = ((m - 0.1) * np.cos(v), (m - 0.1) * np.sin(v)), ((m + 0.1) * np.cos(v), (m + 0.1) * np.sin(v))
        pil(ax, a if q > 0 else b, b if q > 0 else a, GRÅ, lw=1.3)
    ladning(ax, 0, 0, q)
# Dipol med streamplot
Y, X = np.mgrid[-2:2:200j, -2:2:200j]
Ex = np.zeros_like(X); Ey = np.zeros_like(Y)
for q, x0 in [(1, -0.9), (-1, 0.9)]:
    dx, dy = X - x0, Y; r3 = (dx**2 + dy**2) ** 1.5 + 1e-9
    Ex += q * dx / r3; Ey += q * dy / r3
start = [(-0.9 + 0.36 * np.cos(v), 0.36 * np.sin(v)) for v in np.linspace(0, 2 * np.pi, 16, endpoint=False)]
axs[2].streamplot(X, Y, Ex, Ey, color=GRÅ, linewidth=1.2, density=3, start_points=start, arrowsize=1.2, broken_streamlines=False)
ladning(axs[2], -0.9, 0, 1); ladning(axs[2], 0.9, 0, -1)
# Homogent felt
ax = axs[3]
ax.add_patch(plt.Rectangle((-1.7, 1.25), 3.4, 0.22, color=RØD)); ax.add_patch(plt.Rectangle((-1.7, -1.47), 3.4, 0.22, color=BLÅ))
for x in np.linspace(-1.3, 1.3, 6):
    ax.plot([x, x], [1.2, -1.2], color=GRÅ, lw=1.3); pil(ax, (x, 0.12), (x, -0.12), GRÅ, lw=1.3)
for x in np.linspace(-1.5, 1.5, 7):
    ax.text(x, 1.36, "+", color="white", ha="center", va="center", fontsize=13, fontweight="bold")
    ax.text(x, -1.37, "−", color="white", ha="center", va="center", fontsize=13, fontweight="bold")
ax.text(1.85, 0, "$E$", fontsize=14, va="center")
fig.tight_layout()
fig.savefig(UD + "feltlinjer.svg", bbox_inches="tight")
