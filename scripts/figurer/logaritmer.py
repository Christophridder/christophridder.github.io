"""Figurer til Matematik -> Logaritmer-start. Gemmes i static/img/logaritmer/.
Kør fra crsite-roden:  python3 scripts/figurer/logaritmer.py
(PREVIEW=/sti/ giver også små PNG'er til kontrol.)
Samme stil som scripts/figurer/induktion.py (ingen mathtext i etiketter: svg.fonttype none).
"""
import math, os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter

plt.rcParams.update({"font.size": 12, "svg.fonttype": "none",
                     "axes.spines.top": False, "axes.spines.right": False})
UD = "static/img/logaritmer/"
os.makedirs(UD, exist_ok=True)
SORT, BLÅ, RØD, GRØN, GRÅ, ORANGE = "#0f172a", "#2563eb", "#dc2626", "#15803d", "#64748b", "#c2410c"


def k(x, dec=None):
    """Tal med dansk decimalkomma."""
    if dec is None:
        s = f"{x:g}"
    else:
        s = f"{x:.{dec}f}"
    return s.replace(".", ",").replace("-", "−")


KOMMA = FuncFormatter(lambda v, p: k(round(v, 6)))


def gem(fig, navn):
    fig.savefig(UD + navn + ".svg", bbox_inches="tight")
    if os.environ.get("PREVIEW"):
        fig.savefig(os.environ["PREVIEW"] + navn + ".png", bbox_inches="tight", dpi=70)
    plt.close(fig)


def gitter(ax):
    ax.grid(True, color="#e2e8f0", lw=0.8, zorder=0)
    ax.xaxis.set_major_formatter(KOMMA)
    ax.yaxis.set_major_formatter(KOMMA)


# ======================================================================
# Den rene matematik:  y = 3 * 2^x
# ======================================================================
b, a = 3, 2
xs = np.arange(0, 7)
ys = b * a ** xs
xf = np.linspace(0, 6.3, 300)

# ---------- 1: almindelig y-akse ----------
fig, ax = plt.subplots(figsize=(7, 4.8))
gitter(ax)
ax.plot(xf, b * a ** xf, color=BLÅ, lw=2.5, zorder=3)
ax.plot(xs, ys, "o", color=BLÅ, ms=7, zorder=4)
for x, y in zip(xs, ys):
    ax.annotate(k(y), (x, y), textcoords="offset points", xytext=(-8, 8), ha="right", fontsize=11, color=SORT)
ax.set_xlim(0, 6.5); ax.set_ylim(0, 230)
ax.set_xlabel("x"); ax.set_ylabel("y")
ax.set_title("y = 3 · 2ˣ på en almindelig y-akse", fontweight="bold")
ax.text(0.3, 150, "Grafen krummer opad.\nDe første punkter ligger\nnæsten oven i hinanden.", fontsize=11, color=GRÅ)
gem(fig, "eksp-normal")

# ---------- 2: trappen – almindelig akse vs log-akse ----------
fig, (axL, axR) = plt.subplots(1, 2, figsize=(9, 6.2), gridspec_kw={"wspace": 0.9})
for ax in (axL, axR):
    ax.spines["bottom"].set_visible(False)
    ax.set_xticks([])
    ax.set_xlim(-0.5, 0.5)
farver = plt.cm.viridis(np.linspace(0.05, 0.85, len(ys)))
axL.set_ylim(0, 200); axL.yaxis.set_major_formatter(KOMMA)
axL.set_title("y-aksen\n(lige store skridt: +25)", fontsize=12, fontweight="bold")
axR.set_ylim(0, 2.4); axR.yaxis.set_major_formatter(KOMMA)
axR.set_yticks(np.arange(0, 2.41, 0.3))
axR.set_title("log(y)-aksen\n(lige store skridt: +0,3)", fontsize=12, fontweight="bold")
for y, f in zip(ys, farver):
    axL.plot(0, y, "o", color=f, ms=10, zorder=4)
    if y >= 24:
        axL.text(0.12, y, f"y = {y}", va="center", fontsize=11)
    ly = math.log10(y)
    axR.plot(0, ly, "o", color=f, ms=10, zorder=4)
    axR.text(0.12, ly, f"log({y}) = {k(ly, 3)}", va="center", fontsize=11)
for y in ys[:-1]:
    ly, ly2 = math.log10(y), math.log10(2 * y)
    axR.annotate("", xy=(-0.12, ly2), xytext=(-0.12, ly),
                 arrowprops=dict(arrowstyle="->", color=RØD, lw=1.6))
    axR.text(-0.16, (ly + ly2) / 2, "+0,301", color=RØD, fontsize=10, ha="right", va="center")
    axL.annotate("", xy=(-0.12, 2 * y), xytext=(-0.12, y),
                 arrowprops=dict(arrowstyle="->", color=RØD, lw=1.6))
axL.text(0.12, 8, "y = 3, 6 og 12 (klemt sammen)", va="center", fontsize=10, color=GRÅ)
axL.text(-0.16, 120, "·2", color=RØD, fontsize=12, ha="right", va="center")
fig.text(0.5, 0.02, "Venstre: hver gang y fordobles, bliver skridtet dobbelt så langt.\n"
         "Højre: hver fordobling er det SAMME skridt, nemlig log(2) ≈ 0,301.",
         ha="center", fontsize=11, color=SORT)
gem(fig, "trappe")

# ---------- 3: log(y) mod x – ret linje med hældningstrekant ----------
fig, ax = plt.subplots(figsize=(7, 5))
gitter(ax)
ax.plot(xf, math.log10(b) + xf * math.log10(a), color=BLÅ, lw=2.5, zorder=3)
ax.plot(xs, np.log10(ys), "o", color=BLÅ, ms=7, zorder=4)
x1, x2 = 1, 4
y1, y2 = math.log10(b * a ** x1), math.log10(b * a ** x2)
ax.plot([x1, x2], [y1, y1], color=RØD, lw=2, zorder=5)
ax.plot([x2, x2], [y1, y2], color=RØD, lw=2, zorder=5)
ax.text((x1 + x2) / 2, y1 - 0.11, "Δx = 4 − 1 = 3", color=RØD, ha="center", fontsize=11)
ax.text(x2 + 0.12, (y1 + y2) / 2, f"Δlog(y) = {k(y2, 3)} − {k(y1, 3)}\n            = {k(y2 - y1, 3)}",
        color=RØD, va="center", fontsize=11)
ax.plot(0, math.log10(b), "s", color=GRØN, ms=9, zorder=6)
ax.annotate(f"skæring med y-aksen:\nlog(3) = {k(math.log10(b), 3)}", (0, math.log10(b)),
            xytext=(0.35, 0.12), color=GRØN, fontsize=11, arrowprops=dict(arrowstyle="->", color=GRØN))
ax.text(0.2, 2.15, "hældning = 0,903 / 3 = 0,301 = log(2)", fontsize=12, color=RØD, fontweight="bold")
ax.set_xlim(0, 6.5); ax.set_ylim(0, 2.45)
ax.set_xlabel("x"); ax.set_ylabel("log(y)")
ax.set_title("De samme punkter med log(y) op ad aksen", fontweight="bold")
gem(fig, "logy-linje")

# ---------- 4: to måder at vise det samme på ----------
fig, (axA, axB) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"wspace": 0.35})
gitter(axA)
axA.plot(xf, np.log10(b * a ** xf), color=BLÅ, lw=2.5)
axA.plot(xs, np.log10(ys), "o", color=BLÅ, ms=7)
axA.set_ylim(0, 2.45); axA.set_xlim(0, 6.5)
axA.set_ylabel("log(y)"); axA.set_xlabel("x")
axA.set_title("A: vi har selv regnet log(y) ud", fontsize=12, fontweight="bold")
axB.set_yscale("log")
axB.grid(True, which="major", color="#cbd5e1", lw=0.9)
axB.grid(True, which="minor", color="#eef2f7", lw=0.6)
axB.plot(xf, b * a ** xf, color=BLÅ, lw=2.5)
axB.plot(xs, ys, "o", color=BLÅ, ms=7)
axB.set_ylim(1, 10 ** 2.45); axB.set_xlim(0, 6.5)
axB.yaxis.set_major_formatter(FuncFormatter(lambda v, p: k(v)))
axB.yaxis.set_minor_formatter(NullFormatter())
axB.xaxis.set_major_formatter(KOMMA)
axB.set_ylabel("y  (logaritmisk akse)"); axB.set_xlabel("x")
axB.set_title("B: programmet sætter y-aksen til log", fontsize=12, fontweight="bold")
for v, lv in [(1, 0), (10, 1), (100, 2)]:
    axB.text(6.45, v * 1.08, "= 10" + "⁰¹²"[lv], fontsize=9, color=GRÅ, ha="right")
gem(fig, "to-akser")

# ======================================================================
# Fysik 1: C-14 og Grauballemanden
# ======================================================================
A0, T = 0.226, 5730          # Bq pr. gram kulstof, år
A_mand = 0.170
t_mand = T * math.log10(A0 / A_mand) / math.log10(2)
tf = np.linspace(0, 30000, 400)
A = A0 * 0.5 ** (tf / T)

# ---------- 5: A(t) på almindelig akse ----------
fig, ax = plt.subplots(figsize=(8, 4.8))
gitter(ax)
ax.plot(tf, A, color=BLÅ, lw=2.5)
for n in range(1, 5):
    tn, An = n * T, A0 * 0.5 ** n
    ax.plot([tn, tn], [0, An], ls="--", color=GRÅ, lw=1)
    ax.plot([0, tn], [An, An], ls="--", color=GRÅ, lw=1)
    ax.text(tn + 250, 0.004, f"{n}·T½", ha="left", va="bottom", fontsize=10, color=GRÅ)
ax.plot(t_mand, A_mand, "o", color=RØD, ms=9, zorder=5)
ax.annotate(f"Grauballemanden\n{k(A_mand, 2)} Bq/g → ca. {round(t_mand, -1):.0f} år", (t_mand, A_mand),
            textcoords="offset points", xytext=(40, 8), color=RØD, fontsize=11,
            arrowprops=dict(arrowstyle="->", color=RØD))
ax.set_xlim(0, 30000); ax.set_ylim(0, 0.25)
ax.set_xlabel("tid siden døden  t  (år)"); ax.set_ylabel("aktivitet  A  (Bq pr. gram kulstof)")
ax.set_title("C-14: A(t) = 0,226 Bq/g · (1/2)^(t / 5730 år)", fontweight="bold")
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:,.0f}".replace(",", ".")))
gem(fig, "c14-normal")

# ---------- 6: log(A) mod t ----------
fig, ax = plt.subplots(figsize=(8, 4.8))
gitter(ax)
ax.plot(tf, np.log10(A), color=BLÅ, lw=2.5)
ta, tb = 12000, 12000 + T
la, lb = math.log10(A0 * 0.5 ** (ta / T)), math.log10(A0 * 0.5 ** (tb / T))
ax.plot([ta, tb], [la, la], color=ORANGE, lw=2)
ax.plot([tb, tb], [la, lb], color=ORANGE, lw=2)
ax.text((ta + tb) / 2, la + 0.04, "Δt = 5730 år", color=ORANGE, ha="center", fontsize=11)
ax.text(tb + 300, (la + lb) / 2, "Δlog(A) = −0,301", color=ORANGE, va="center", fontsize=11)
ax.plot(0, math.log10(A0), "s", color=GRØN, ms=9, zorder=6)
ax.annotate(f"log(0,226) = {k(math.log10(A0), 3)}", (0, math.log10(A0)), textcoords="offset points",
            xytext=(30, 6), color=GRØN, fontsize=11, arrowprops=dict(arrowstyle="->", color=GRØN))
lm = math.log10(A_mand)
ax.plot([0, t_mand], [lm, lm], ls="--", color=RØD, lw=1.3)
ax.plot([t_mand, t_mand], [-2.3, lm], ls="--", color=RØD, lw=1.3)
ax.plot(t_mand, lm, "o", color=RØD, ms=9, zorder=5)
ax.text(t_mand + 300, -2.25, f"t ≈ {round(t_mand, -1):.0f} år", color=RØD, fontsize=11)
ax.text(t_mand + 500, lm + 0.03, f"Grauballemanden: log(0,170) = {k(lm, 3)}", color=RØD, fontsize=10, va="bottom")
ax.text(19000, -0.95, "hældning = −0,301 / 5730 år\n= −5,25·10⁻⁵ pr. år", color=ORANGE, fontsize=12, fontweight="bold")
ax.set_xlim(0, 30000); ax.set_ylim(-2.3, -0.45)
ax.set_xlabel("tid siden døden  t  (år)"); ax.set_ylabel("log(A)")
ax.set_title("De samme tal med log(A) op ad aksen: en ret linje", fontweight="bold")
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:,.0f}".replace(",", ".")))
gem(fig, "c14-log")

# ======================================================================
# Fysik 2: trompeter og decibel
# ======================================================================
L1 = 90
nf = np.linspace(1, 100, 500)
fig, (axA, axB) = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw={"wspace": 0.3})
for ax in (axA, axB):
    gitter(ax)
    ax.plot(nf, L1 + 10 * np.log10(nf), color=BLÅ, lw=2.5)
    for n, f in [(1, SORT), (2, GRØN), (10, RØD), (100, ORANGE)]:
        L = L1 + 10 * math.log10(n)
        ax.plot(n, L, "o", color=f, ms=9, zorder=5)
    ax.set_ylim(88, 115); ax.set_xlabel("antal trompeter  n")
    ax.set_ylabel("lydniveau  L  (dB)")
axA.set_xlim(0, 105)
axA.set_title("Almindelig n-akse", fontsize=12, fontweight="bold")
for n, txt, f, dx, dy in [(1, "1 trompet: 90 dB", SORT, 8, -18), (2, "2: 93 dB", GRØN, 10, -6),
                          (10, "10: 100 dB", RØD, 10, -14), (100, "100: 110 dB", ORANGE, -80, -26)]:
    axA.annotate(txt, (n, L1 + 10 * math.log10(n)), textcoords="offset points", xytext=(dx, dy), color=f, fontsize=11)
axB.set_xscale("log"); axB.set_xlim(0.8, 130)
axB.xaxis.set_major_formatter(FuncFormatter(lambda v, p: k(v)))
axB.set_title("Logaritmisk n-akse: en ret linje", fontsize=12, fontweight="bold")
for n, txt, f in [(1, "1 trompet", SORT), (10, "10 trompeter\nlyder dobbelt så højt", RØD),
                  (100, "100 trompeter\nlyder 4 gange så højt", ORANGE)]:
    axB.annotate(txt, (n, L1 + 10 * math.log10(n)), textcoords="offset points",
                 xytext=(-10, 8) if n == 100 else (-6, 12), ha="right" if n == 100 else "left", color=f, fontsize=10)
gem(fig, "trompeter")

# ======================================================================
# Kemi: krystalviolet + OH-  (pseudo-første orden), målt som absorbans
# ======================================================================
kk, Abs0 = 0.0050, 0.80     # s^-1 (typisk størrelsesorden), absorbans ved t = 0
tm = np.arange(0, 601, 60)
rng = np.random.default_rng(7)
Am = Abs0 * np.exp(-kk * tm) * (1 + rng.normal(0, 0.012, tm.size))
tt = np.linspace(0, 620, 300)
p = np.polyfit(tm, np.log10(Am), 1)
fig, (axA, axB) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"wspace": 0.3})
for ax in (axA, axB):
    gitter(ax); ax.set_xlabel("tid  t  (s)"); ax.set_xlim(0, 630)
axA.plot(tt, Abs0 * np.exp(-kk * tt), color=BLÅ, lw=2, alpha=0.6)
axA.plot(tm, Am, "o", color=BLÅ, ms=7)
axA.set_ylim(0, 0.85); axA.set_ylabel("absorbans  (følger koncentrationen)")
axA.set_title("Målingerne direkte", fontsize=12, fontweight="bold")
axB.plot(tt, np.polyval(p, tt), color=RØD, lw=2)
axB.plot(tm, np.log10(Am), "o", color=BLÅ, ms=7)
axB.set_ylabel("log(absorbans)"); axB.set_ylim(-1.5, 0)
axB.set_title("log(absorbans) mod tid", fontsize=12, fontweight="bold")
axB.text(240, -0.25, f"tendenslinje:\nlog(Abs) = {k(p[0], 5)}·t {k(p[1], 3)}", color=RØD, fontsize=11)
gem(fig, "krystalviolet")

print(f"Grauballe: t = {t_mand:.0f} år;  kemi: hældning {p[0]:.6f}, skæring {p[1]:.4f}, "
      f"k = {-p[0] * math.log(10):.5f} s^-1, T½ = {math.log10(2) / -p[0]:.0f} s")
