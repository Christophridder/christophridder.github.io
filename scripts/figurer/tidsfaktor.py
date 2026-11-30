import numpy as np
import matplotlib.pyplot as plt

def tidsfaktor(beta):
    """Δt / Δt₀ = 1 / √(1 − v²/c²) som funktion af v/c (= beta)."""
    return 1 / np.sqrt(1 - beta**2)

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "svg.fonttype": "none"})
fig, ax = plt.subplots(figsize=(8, 5))

beta = np.linspace(0, 0.9995, 2000)
ax.plot(beta, tidsfaktor(beta), color="#1e3a8a", lw=2.5,
        label=r"$\Delta t / \Delta t_0 = 1/\sqrt{1 - v^2/c^2}$")

# Lysets fart som asymptote
ax.axvline(1, ls="--", color="grey")
ax.text(0.99, 17.5, "v = c", rotation=90, color="grey", ha="right")

# Klassisk område: under 1 % ekstra tid (v/c < 0,14)
ax.axvspan(0, 0.14, color="#16a34a", alpha=0.15,
           label="Klassisk område (under 1 % ekstra tid)")

# Udvalgte farter
forskyd = {0.5: (-120, 12), 0.8: (-120, 12), 0.9: (-150, 40), 0.99: (-120, 12)}
for b in [0.5, 0.8, 0.9, 0.99]:
    f = tidsfaktor(b)
    ax.plot(b, f, "o", color="#dc2626", zorder=3)
    ax.annotate(f"v = {b}c: {f:.2f}".replace(".", ","), xy=(b, f), xytext=forskyd[b],
                textcoords="offset points", fontsize=9.5,
                arrowprops=dict(arrowstyle="->", color="#dc2626"))

# Myonerne
b = 0.998
ax.plot(b, tidsfaktor(b), "o", color="#7c3aed", zorder=3)
ax.annotate(f"myoner, v = 0,998c: {tidsfaktor(b):.1f}".replace(".", ","), xy=(b, tidsfaktor(b)),
            xytext=(-190, 0), textcoords="offset points", fontsize=9.5, color="#7c3aed",
            arrowprops=dict(arrowstyle="->", color="#7c3aed"))

ax.set_xlim(0, 1.02); ax.set_ylim(0, 20)
ax.set_xlabel("v / c"); ax.set_ylabel("Δt / Δt₀")
ax.set_title("Hvor mange gange længere tid går der udefra end om bord?", fontsize=11)
ax.grid(alpha=0.3)
komma = plt.FuncFormatter(lambda x, _: f"{x:g}".replace(".", ","))
ax.xaxis.set_major_formatter(komma); ax.yaxis.set_major_formatter(komma)
ax.legend(loc="upper left", frameon=False)
fig.tight_layout()
fig.savefig("static/img/relativitet/tidsfaktor.svg")
