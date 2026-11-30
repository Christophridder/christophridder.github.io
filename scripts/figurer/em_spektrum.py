"""Det elektromagnetiske spektrum med zoom på det synlige område -> static/img/atomfysik/em-spektrum.svg"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams.update({"font.size": 10, "svg.fonttype": "none"})

def farve(nm):
    """Omtrentlig RGB-farve for en bølgelængde i nm (380-750 nm)."""
    r = g = b = 0.0
    if nm < 440: r, b = -(nm - 440) / 60, 1
    elif nm < 490: g, b = (nm - 440) / 50, 1
    elif nm < 510: g, b = 1, -(nm - 510) / 20
    elif nm < 580: r, g = (nm - 510) / 70, 1
    elif nm < 645: r, g = 1, -(nm - 645) / 65
    else: r = 1
    f = 0.3 + 0.7 * (nm - 380) / 40 if nm < 420 else (0.3 + 0.7 * (750 - nm) / 50 if nm > 700 else 1)
    return (r * f, g * f, b * f)

# Områder: (navn, fra λ i m, til λ i m, farve). Grænserne er glidende.
omr = [("Gamma", 1e-14, 1e-11, "#7c3aed"), ("Røntgen", 1e-11, 1e-8, "#6366f1"),
       ("UV", 1e-8, 3.8e-7, "#a78bfa"), ("", 3.8e-7, 7.5e-7, "white"),
       ("Infrarød", 7.5e-7, 1e-3, "#f87171"), ("Mikrobølger", 1e-3, 1e-1, "#fb923c"),
       ("Radiobølger", 1e-1, 1e4, "#fbbf24")]

fig, (ax, az) = plt.subplots(2, 1, figsize=(10, 4.2), gridspec_kw={"height_ratios": [1.3, 1], "hspace": 0.9})
for navn, a, b, fv in omr:
    ax.add_patch(Rectangle((np.log10(a), 0), np.log10(b) - np.log10(a), 1, color=fv, alpha=0.85, lw=0))
    if navn: ax.text((np.log10(a) + np.log10(b)) / 2, 0.5, navn, ha="center", va="center", fontsize=10, fontweight="bold", color="#0f172a")
# Synligt i regnbuefarver
for nm in np.arange(380, 750, 1):
    ax.add_patch(Rectangle((np.log10(nm * 1e-9), 0), np.log10((nm + 1) * 1e-9) - np.log10(nm * 1e-9), 1, color=farve(nm), lw=0))
ax.set_xlim(-14, 4); ax.set_ylim(0, 1); ax.set_yticks([])
ticks = list(range(-14, 5, 2))
ax.set_xticks(ticks)
ax.set_xticklabels([f"$10^{{{t}}}$" for t in ticks])
ax.set_xlabel("Bølgelængde λ / m")
for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
# Frekvensakse foroven: f = c/λ
sec = ax.secondary_xaxis("top", functions=(lambda x: np.log10(3e8) - x, lambda y: np.log10(3e8) - y))
ft = list(range(-4, 23, 4)); sec.set_xticks(ft); sec.set_xticklabels([f"$10^{{{t}}}$" for t in ft])
sec.set_xlabel("Frekvens f / Hz")

# Zoom på det synlige lys
for nm in np.arange(380, 750, 0.5):
    az.add_patch(Rectangle((nm, 0), 0.5, 1, color=farve(nm), lw=0))
az.set_xlim(380, 750); az.set_ylim(0, 1); az.set_yticks([])
az.set_xticks([380, 400, 450, 500, 550, 600, 650, 700, 750])
az.set_xlabel("Synligt lys: bølgelængde λ / nm")
for nm, navn in [(420, "violet"), (470, "blå"), (530, "grøn"), (580, "gul"), (605, "orange"), (680, "rød")]:
    az.text(nm, 1.12, navn, ha="center", fontsize=9, color="#334155")
for s in ["top", "right", "left"]: az.spines[s].set_visible(False)
fig.savefig("static/img/atomfysik/em-spektrum.svg", bbox_inches="tight")
