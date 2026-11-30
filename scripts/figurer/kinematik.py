"""Figurer til Emner B -> Kinematik. Gemmes i static/img/kinematik/."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, Rectangle

plt.rcParams.update({"font.size": 11, "svg.fonttype": "none"})
UD = "static/img/kinematik/"
G = 9.82
BLÅ, RØD, GRØN, GRÅ = "#1e3a8a", "#dc2626", "#16a34a", "#64748b"

def pil(ax, p0, p1, farve, lw=2.5, ms=18):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, color=farve, lw=lw))

def person(ax, x, y0, h=1.8, arm_op=True):
    """Simpel stregmand med fødderne i y0 og højden h."""
    k = dict(color="#334155", lw=3, solid_capstyle="round")
    hoved = y0 + h - 0.12
    ax.add_patch(Circle((x, hoved), 0.12, color="#334155"))
    ax.plot([x, x], [hoved - 0.12, y0 + 0.85], **k)                       # krop
    ax.plot([x, x - 0.18], [y0 + 0.85, y0], **k); ax.plot([x, x + 0.18], [y0 + 0.85, y0], **k)
    ax.plot([x, x - 0.3], [y0 + 1.4, y0 + 1.05], **k)
    ax.plot([x, x + 0.25], [y0 + 1.4, y0 + 1.8] if arm_op else [y0 + 1.4, y0 + 1.1], **k)

# ---------- Figur 1: to valg af koordinatsystem ----------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 5.2))
for ax in (a1, a2):
    ax.set_xlim(-1.6, 2.4); ax.set_ylim(-0.6, 5.6); ax.set_aspect("equal"); ax.axis("off")

# Venstre: op er positiv, origo ved jorden (kast op)
a1.set_title("Valg 1: opad er positiv, origo ved jorden", fontsize=12, color=BLÅ)
a1.add_patch(Rectangle((-1.6, -0.6), 4.0, 0.6, color="#d6c3a5"))
person(a1, 0.6, 0)
a1.add_patch(Circle((0.85, 2.0), 0.09, color=RØD))
pil(a1, (0.85, 2.15), (0.85, 3.0), GRØN); a1.text(0.95, 2.6, "$v_0$", color=GRØN)
a1.plot([0.85, 0.85], [3.05, 3.4], ls=":", color=RØD)
a1.add_patch(Circle((0.85, 3.45), 0.09, color=RØD, alpha=0.4))
pil(a1, (-0.8, -0.3), (-0.8, 5.2), BLÅ, lw=2)
for h in range(0, 6):
    a1.plot([-0.88, -0.72], [h, h], color=BLÅ); a1.text(-1.0, h, f"{h} m", ha="right", va="center", fontsize=9, color=BLÅ)
a1.text(-0.62, 5.15, "$s$  (+)", color=BLÅ, fontsize=12)
pil(a1, (1.8, 4.1), (1.8, 3.1), GRÅ, lw=2); a1.text(1.95, 3.6, "$g$", color=GRÅ, fontsize=12)
a1.text(1.05, 4.65, "$a = -g = -9{,}82\\ \\mathrm{m/s^2}$", fontsize=11, ha="center",
        bbox=dict(fc="#eff6ff", ec=BLÅ, boxstyle="round"))
a1.text(0.4, -0.45, "origo: $s = 0$ ved jorden", fontsize=9, color=GRÅ, ha="center")

# Højre: ned er positiv, origo hvor bolden slippes (bold falder)
a2.set_title("Valg 2: nedad er positiv, origo hvor bolden slippes", fontsize=12, color=RØD)
a2.add_patch(Rectangle((-1.6, -0.6), 4.0, 0.6, color="#d6c3a5"))
a2.add_patch(Rectangle((0.75, 4.75), 1.65, 0.15, color="#94a3b8"))          # altan
a2.text(1.55, 4.98, "altan", ha="center", fontsize=9, color=GRÅ)
a2.add_patch(Circle((0.6, 5.0 - 0.0), 0.09, color=RØD))
for k, t in enumerate([0.3, 0.55, 0.75]):
    a2.add_patch(Circle((0.6, 5.0 - 0.5 * G * t**2), 0.09, color=RØD, alpha=0.25 + 0.2 * k))
pil(a2, (-0.8, 5.3), (-0.8, -0.2), RØD, lw=2)
for d in range(0, 6):
    a2.plot([-0.88, -0.72], [5 - d, 5 - d], color=RØD); a2.text(-1.0, 5 - d, f"{d} m", ha="right", va="center", fontsize=9, color=RØD)
a2.text(-0.62, -0.3, "$s$  (+)", color=RØD, fontsize=12)
pil(a2, (1.8, 3.6), (1.8, 2.6), GRÅ, lw=2); a2.text(1.95, 3.1, "$g$", color=GRÅ, fontsize=12)
a2.text(1.1, 1.6, "$a = +g = +9{,}82\\ \\mathrm{m/s^2}$", fontsize=11, ha="center",
        bbox=dict(fc="#fef2f2", ec=RØD, boxstyle="round"))
a2.text(0.25, 5.3, "origo: $s = 0$", fontsize=9, color=GRÅ, ha="center")
fig.tight_layout()
fig.savefig(UD + "koordinatsystem-valg.svg", bbox_inches="tight")

# ---------- Figur 2: s(t), v(t) og a(t) for kastet ----------
v0, s0 = 2.8, 1.8
t_top = v0 / G
t_slut = (v0 + np.sqrt(v0**2 + 2 * G * s0)) / G
t = np.linspace(0, t_slut, 400)
s = s0 + v0 * t - 0.5 * G * t**2
v = v0 - G * t
komma = plt.FuncFormatter(lambda x, _: f"{x:g}".replace(".", ","))

fig, axs = plt.subplots(3, 1, figsize=(7, 7.2), sharex=True)
axs[0].plot(t, s, color=BLÅ, lw=2.5); axs[0].set_ylabel("$s$ / m"); axs[0].set_ylim(0, 2.5)
axs[0].plot(t_top, s0 + v0**2 / (2 * G), "o", color=RØD)
axs[0].annotate("toppunkt: 2,20 m", (t_top, 2.199), xytext=(15, -2), textcoords="offset points", color=RØD)
axs[0].set_title("Bold kastet op med 2,8 m/s fra 1,8 m (opad er positiv)", fontsize=11)
axs[1].plot(t, v, color=GRØN, lw=2.5); axs[1].axhline(0, color="k", lw=0.8)
axs[1].set_ylabel("$v$ / (m/s)"); axs[1].plot(t_top, 0, "o", color=RØD)
axs[1].annotate("$v = 0$ i toppunktet", (t_top, 0), xytext=(12, 10), textcoords="offset points", color=RØD)
axs[1].text(0.6, -2.2, "hældning = $a$", color=GRØN)
axs[2].plot(t, np.full_like(t, -G), color="#7c3aed", lw=2.5); axs[2].axhline(0, color="k", lw=0.8)
axs[2].set_ylabel("$a$ / (m/s²)"); axs[2].set_ylim(-12, 2); axs[2].set_xlabel("$t$ / s")
axs[2].text(0.02, -8.2, "$a = -9{,}82\\ \\mathrm{m/s^2}$ hele vejen – også i toppunktet", color="#7c3aed")
for ax in axs:
    ax.axvline(t_top, color=RØD, ls=":", lw=1); ax.grid(alpha=0.3)
    ax.xaxis.set_major_formatter(komma); ax.yaxis.set_major_formatter(komma)
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(UD + "kast-s-v-a.svg", bbox_inches="tight")
print(t_top, s0 + v0**2 / (2 * G), t_slut, v0 - G * t_slut)
