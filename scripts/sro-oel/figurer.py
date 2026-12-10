# Figurer til siden "SRO med ølbrygning"
# Kør: python3 scripts/sro-oel/figurer.py  (fra crsite-mappen)
# Gemmer SVG og PDF i static/img/sro-oel/

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = "DejaVu Sans"

UD = os.path.join(os.path.dirname(__file__), "..", "..", "static", "img", "sro-oel")
os.makedirs(UD, exist_ok=True)

BLAA = "#2a6fb0"
GRAA = "#9aa3ad"
TEKST = "#222222"


def gem(navn):
    for ext in ("svg", "pdf"):
        plt.savefig(os.path.join(UD, f"{navn}.{ext}"), bbox_inches="tight")
    plt.close()


# ---------- 1. Brygprocessen ----------
trin = [
    ("Malt + vand", "knust bygmalt"),
    ("Mæskning", "ca. 65 °C, 1 time\nenzymer: stivelse → sukker\nmaltet sies fra"),
    ("Kogning", "den søde væske koges\nmed humle"),
    ("Urt", "afkølet til ca. 20 °C"),
    ("Gæring", "gær, 1–2 uger\nsukker → ethanol + CO₂"),
    ("Øl", ""),
]
fig, ax = plt.subplots(figsize=(10, 2.6))
ax.set_xlim(0, 10)
ax.set_ylim(0.55, 2.6)
ax.axis("off")
bredde, hoejde, y0 = 1.45, 0.75, 1.25
xs = [0.1 + i * 1.65 for i in range(len(trin))]
for i, (x, (navn, tekst)) in enumerate(zip(xs, trin)):
    farve = "#dbe8f5" if navn not in ("Urt", "Øl") else "#f6e3b4"
    ax.add_patch(FancyBboxPatch((x, y0), bredde, hoejde, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=farve, ec="#555555", lw=1))
    ax.text(x + bredde / 2, y0 + hoejde / 2, navn, ha="center", va="center", fontsize=12,
            fontweight="bold", color=TEKST)
    if tekst:
        ax.text(x + bredde / 2, y0 - 0.12, tekst, ha="center", va="top", fontsize=8, color=TEKST)
    if i < len(trin) - 1:
        ax.annotate("", xy=(xs[i + 1] - 0.02, y0 + hoejde / 2), xytext=(x + bredde + 0.02, y0 + hoejde / 2),
                    arrowprops=dict(arrowstyle="-|>", color="#555555", lw=1.4))
# OG og FG
ax.text(xs[3] + bredde / 2, y0 + hoejde + 0.18, "OG måles her\n(før gæren kommer i)", ha="center",
        va="bottom", fontsize=9, color="#b35900")
ax.text(xs[5] + bredde / 2, y0 + hoejde + 0.18, "FG måles her\n(efter gæringen)", ha="center",
        va="bottom", fontsize=9, color="#b35900")
gem("brygprocessen")


# ---------- 2. Sukker i urten ----------
# Typisk urt af ren malt. Andel af kulhydraterne i urten (afrundet).
# Kilde: Beer & Brewing Dictionary ("Wort"): ca. 7 % glucose, 45 % maltose, 20 % maltotriose,
# resten (ca. 25 %) er saccharose, fructose og ikke-gærbare dextriner.
stoffer = [
    ("Maltose (C₁₂H₂₂O₁₁)", 45, True),
    ("Maltotriose (C₁₈H₃₂O₁₆)", 17, True),
    ("Glukose (C₆H₁₂O₆)", 8, True),
    ("Saccharose og fruktose", 5, True),
    ("Dextriner (lange kæder)", 25, False),
]
fig, ax = plt.subplots(figsize=(7, 2.9))
navne = [s[0] for s in stoffer][::-1]
vaerdi = [s[1] for s in stoffer][::-1]
farver = [BLAA if s[2] else GRAA for s in stoffer][::-1]
bars = ax.barh(navne, vaerdi, color=farver, height=0.62)
for b, v in zip(bars, vaerdi):
    ax.text(b.get_width() + 0.8, b.get_y() + b.get_height() / 2, f"ca. {v} %", va="center",
            fontsize=10, color=TEKST)
ax.set_xlim(0, 55)
ax.set_xlabel("Andel af sukkeret i urten (%)", color=TEKST)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
ax.tick_params(colors=TEKST)
ax.text(54, 2.25, "blå: kan gære (ca. 75 %)", ha="right", va="center", fontsize=9.5, color=BLAA)
ax.text(54, 1.7, "grå: kan ikke gære (ca. 25 %)", ha="right", va="center", fontsize=9.5, color="#666666")
ax.set_title("Sukkeret i en typisk urt", fontsize=12, color=TEKST, loc="left")
gem("sukker-i-urt")
print("ok", os.path.abspath(UD))
