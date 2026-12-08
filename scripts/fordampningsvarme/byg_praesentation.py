"""Klikbar præsentation (.odp): Smeltevarme og fordampningsvarme – Fysik C.
Layout og typografi fra KE-organisk-kemi-navngivning-reaktioner.odp (skabelon).
Formler tegnes som PNG med matplotlib (mathtext, STIX). Figurerne er PNG'er af crsite-SVG'erne
(static/img/fordampningsvarme/, renderet med Playwright i 3x).

Kør:  python3 byg_praesentation.py [<skabelon.odp> [<ud.odp> [<mappe med figur-PNG'er>]]]

Præsentationerne ligger i crsite/_praesentationer/ (spejler content/docs, gitignoret, synkes via Nextcloud).
Standardstier uden argumenter:
  skabelon: _praesentationer/kemi/emner-b/Organisk/KE-organisk-kemi-navngivning-reaktioner.odp
  ud:       _praesentationer/fysik/C-Eksp/FY-smeltevarme-fordampningsvarme-ny.odp
            (ikke den rigtige fil, så håndrettelser i LibreOffice ikke overskrives)
  figurer:  _praesentationer/fysik/C-Eksp/_byg/figurer/  (PNG'er; lav dem med
            cp static/img/fordampningsvarme/*.svg <mappen> && node scripts/fordampningsvarme/render.js <mappen>/*.svg)
Formel-PNG'er skrives til _praesentationer/fysik/C-Eksp/_byg/formler/.
"""
import os, re, sys, zipfile, hashlib, struct
from xml.sax.saxutils import escape
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["mathtext.fontset"] = "stix"

HER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HER, "..", ".."))
PRAES = os.path.join(REPO, "_praesentationer")
BYG = os.path.join(PRAES, "fysik", "C-Eksp", "_byg")
IMG = os.path.join(BYG, "formler"); os.makedirs(IMG, exist_ok=True)
standard = [os.path.join(PRAES, "kemi", "emner-b", "Organisk", "KE-organisk-kemi-navngivning-reaktioner.odp"),
            os.path.join(PRAES, "fysik", "C-Eksp", "FY-smeltevarme-fordampningsvarme-ny.odp"),
            os.path.join(BYG, "figurer")]
skabelon, ud, FIG = (sys.argv[1:] + standard[len(sys.argv) - 1:])[:3]

SORT, NY, BLAA, GRAA = "#222222", "#c2410c", "#1d4ed8", "#6b7280"
DPI, FS = 200, 30          # alle formler i samme skala -> samme skriftstørrelse på slides
CM_PR_PX = 2.54 / DPI      # 1 px = 2.54/DPI cm ved 100 %
SKALA = 0.5                # formler vises i halv størrelse -> FS 30 bliver ca. 15 pt... justeres herunder
SKALA = 1.0

def formel(navn, dele, fs=FS):
    """dele = [(mathtext, farve), ...] sættes efter hinanden på samme grundlinje."""
    fig = plt.figure(figsize=(30, 3), dpi=DPI)
    r = fig.canvas.get_renderer()
    x = 0.0
    tekster = []
    for s, farve in dele:
        t = fig.text(x, 0.4, s, fontsize=fs, color=farve, va="baseline", ha="left")
        bb = t.get_window_extent(renderer=r)
        x += bb.width / fig.bbox.width
        tekster.append(t)
    sti = os.path.join(IMG, navn + ".png")
    fig.savefig(sti, dpi=DPI, bbox_inches="tight", pad_inches=0.04, transparent=True)
    plt.close(fig)
    return sti

def img_size(sti):
    with open(sti, "rb") as f:
        f.read(16); return struct.unpack(">II", f.read(8))

billeder = {}
def pic(sti):
    if sti not in billeder:
        h = hashlib.md5(open(sti, "rb").read()).hexdigest()[:16].upper()
        billeder[sti] = f"Pictures/fv_{h}.png"
    return billeder[sti]

ID = [0]
def nid():
    ID[0] += 1; return f"fv{ID[0]}"

def spans(t, bold="T4", norm="T5"):
    """**fed** og _{sænket} -> text:span'er (sænket bruger stilen 'S'+navn, se SUBSTILE)"""
    ud = []
    for i, d in enumerate(re.split(r"\*\*", t)):
        st = bold if i % 2 else norm
        for j, e in enumerate(re.split(r"_\{([^}]*)\}", d)):
            if e:
                ud.append(f'<text:span text:style-name="{"S" + st if j % 2 else st}">{escape(e)}</text:span>')
    return "".join(ud)

def p(t, bold="T4", norm="T5", style="P5"):
    return f'<text:p text:style-name="{style}">{spans(t, bold, norm)}</text:p>'

def tekstboks(x, y, w, h, indhold, style="gr1", tstyle="P2", fid=None):
    idattr = f' xml:id="{fid}" draw:id="{fid}"' if fid else ""
    return (f'<draw:frame draw:style-name="{style}" draw:text-style-name="{tstyle}"{idattr} draw:layer="layout" '
            f'svg:width="{w}cm" svg:height="{h}cm" svg:x="{x}cm" svg:y="{y}cm"><draw:text-box>{indhold}</draw:text-box></draw:frame>')

def ramme(x, y, w, h, fid=None, style="gr6"):
    idattr = f' xml:id="{fid}" draw:id="{fid}"' if fid else ""
    return (f'<draw:rect draw:style-name="{style}" draw:text-style-name="P7"{idattr} draw:layer="layout" '
            f'svg:width="{w:.3f}cm" svg:height="{h:.3f}cm" svg:x="{x:.3f}cm" svg:y="{y:.3f}cm"><text:p/></draw:rect>')

def billede(sti, x, y, w, h, fid=None, centrer=True):
    iw, ih = img_size(sti)
    f = min(w / iw, h / ih)
    bw, bh = iw * f, ih * f
    if centrer:
        x, y = x + (w - bw) / 2, y + (h - bh) / 2
    idattr = f' xml:id="{fid}" draw:id="{fid}"' if fid else ""
    return (f'<draw:frame draw:style-name="gr4" draw:text-style-name="P2"{idattr} draw:layer="layout" '
            f'svg:width="{bw:.3f}cm" svg:height="{bh:.3f}cm" svg:x="{x:.3f}cm" svg:y="{y:.3f}cm">'
            f'<draw:image xlink:href="{pic(sti)}" xlink:type="simple" xlink:show="embed" xlink:actuate="onLoad" '
            f'draw:mime-type="image/png"><text:p/></draw:image></draw:frame>')

def fbillede(sti, x, y, fid=None, k=1.0):
    """Formel i fast skala (k ganger). Returnerer (xml, bredde, højde) i cm."""
    iw, ih = img_size(sti)
    w, h = iw * CM_PR_PX * k, ih * CM_PR_PX * k
    return billede(sti, x, y, w, h, fid, centrer=False), w, h

def overskrift(t):
    return (tekstboks(1.2, 0.55, 25.6, 1.4, f'<text:p text:style-name="P1">{spans(t, "T3", "T3")}</text:p>')
            + '<draw:rect draw:style-name="gr3" draw:text-style-name="P4" draw:layer="layout" svg:width="3cm" '
              'svg:height="0.13cm" svg:x="1.3cm" svg:y="2cm"><text:p/></draw:rect>')

def note(n, t):
    return (f'<presentation:notes draw:style-name="dp2"><draw:page-thumbnail draw:style-name="gr2" draw:layer="layout" '
            f'svg:width="19.798cm" svg:height="11.136cm" svg:x="0.6cm" svg:y="2.257cm" draw:page-number="{n}" '
            f'presentation:class="page"/><draw:frame presentation:style-name="pr1" draw:text-style-name="P3" '
            f'draw:layer="layout" svg:width="16.799cm" svg:height="13.364cm" svg:x="2.1cm" svg:y="14.107cm" '
            f'presentation:class="notes"><draw:text-box><text:p>{escape(t)}</text:p></draw:text-box></draw:frame></presentation:notes>')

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

sider = []
def side(indhold, notetekst, trin=None, titel=False):
    n = len(sider) + 1
    stil = 'draw:style-name="dp1" draw:master-page-name="Default" presentation:presentation-page-layout-name="AL1T0"' if titel \
        else 'draw:style-name="dp3" draw:master-page-name="Default"'
    sider.append(f'<draw:page draw:name="page{n}" {stil}>{indhold}{anim(trin) if trin else ""}{note(n, notetekst)}</draw:page>')

fig = lambda n: os.path.join(FIG, n + ".png")

# ---------------------------------------------------------------- formelstykker
def T(s): return r"\mathrm{" + s + "}"
Eaf  = r"$E_{\text{afgivet-vand}}$"
Eop  = r"$E_{\text{optaget-is}}$"
Esm  = r"$E_{\text{smelte}}$"
Eov  = r"$E_{\text{opvarm-smeltevand}}$"
VAND = r"$m_{\text{vand}} \cdot c_{\text{vand}} \cdot \Delta T_{\text{vand}}$"
MIS  = r"$m_{\text{is}} \cdot $"
LS   = r"$\mathbfit{L}_{\mathbfit{s}}$"
SMV  = r"$m_{\text{is}} \cdot c_{\text{vand}} \cdot \Delta T_{\text{smeltevand}}$"
EQ, PL, MI = r"$\ =\ $", r"$\ +\ $", r"$\ -\ $"

# ---------------------------------------------------------------- slides
side(tekstboks(2, 3.6, 24, 3.6, '<text:p text:style-name="P1"><text:span text:style-name="T1">Smeltevarme og fordampningsvarme</text:span></text:p>')
     + tekstboks(2, 8.4, 24, 2.4, '<text:p text:style-name="P1"><text:span text:style-name="T2">Hvor meget energi skal der til at smelte is og koge vand væk?</text:span></text:p>'
                 '<text:p text:style-name="P1"><text:span text:style-name="T2">Fysik C · øvelse</text:span></text:p>'),
     "Intro til øvelsen. Vejledningen ligger på crsite: Fysik C-eksperimenter, Smeltevarme og fordampningsvarme.", titel=True)

# opvarmningskurven
q1, q2 = nid(), nid()
side(overskrift("Opvarmningskurven for vand")
     + billede(fig("opvarmningskurve"), 0.8, 2.4, 18.8, 12.9)
     + tekstboks(19.9, 2.8, 7.4, 1.2, p("**Snak i gruppen:**"))
     + tekstboks(19.9, 4.0, 7.4, 3.2, p("Hvad sker der på de **skrå** og de **vandrette** stykker?", "T7", "T6"), "gr5", "P6", q1)
     + tekstboks(19.9, 7.5, 7.4, 3.2, p("Hvorfor er hældningen forskellig for **is**, **vand** og **damp**?", "T7", "T6"), "gr5", "P6", q2),
     "Ingen tal på akserne med vilje. Skrå stykker: temperaturen stiger (E = m·c·ΔT). Vandrette: faseovergang, temperaturen står stille (E = m·L). "
     "Hældningen er 1/(m·c): c_is ≈ c_damp ≈ 2 kJ/(kg·K) er ca. halvdelen af c_vand = 4,18 kJ/(kg·K), derfor er is og damp stejlere.",
     [[q1], [q2]])

# E = m L (to formler)
fs1 = formel("e-smelte", [(r"$E_{\text{smelte}}$", SORT), (EQ, SORT), (r"$m \cdot $", SORT), (LS, BLAA)], fs=40)
fs2 = formel("e-fordamp", [(r"$E_{\text{fordamp}}$", SORT), (EQ, SORT), (r"$m \cdot $", SORT), (r"$\mathbfit{L}_{\mathbfit{f}}$", BLAA)], fs=40)
_, w1, h1 = fbillede(fs1, 0, 0); _, w2, h2 = fbillede(fs2, 0, 0)
side(overskrift("Energi til en faseovergang")
     + fbillede(fs1, 2.5, 3.0)[0] + fbillede(fs2, 15.0, 3.0)[0]
     + tekstboks(2.5, 3.4 + h1, 11.5, 3, p("**L**_{s} = specifik **smeltevarme**") + p("energi til at smelte 1 kg is", "T7", "T6"))
     + tekstboks(15.0, 3.4 + h2, 11.5, 3, p("**L**_{f} = specifik **fordampningsvarme**") + p("energi til at fordampe 1 kg vand", "T7", "T6"))
     + tekstboks(2.5, 7.6, 23, 2, p("Enhed: J/kg. I dag bestemmer I begge to.")),
     "De to vandrette stykker på grafen. L_f er ca. 6,8 gange større end L_s (2257 vs. 334 kJ/kg).")

# eksperiment 1
idf, idb, idt = nid(), nid(), nid()
fLf = formel("Lf", [(r"$\mathbfit{L}_{\mathbfit{f}}$", BLAA), (EQ, SORT), (r"$\dfrac{\Delta E}{\Delta m}$", SORT)])
_, fw, fh = fbillede(fLf, 0, 0, k=0.85)
side(overskrift("Eksperiment 1: Fordampningsvarme")
     + billede(fig("elkedel-opstilling"), 0.6, 2.5, 15.6, 10.0)
     + tekstboks(16.6, 2.6, 10.8, 6.0,
                 p("Kog vandet, så det koger **kraftigt**")
                 + p("Aflæs vægt **m**_{1} og energi **E**_{1}")
                 + p("Kog **200 g** vand væk")
                 + p("Aflæs **m**_{2} og **E**_{2}")
                 + p("Hold låget åbent", "T7", "T6"))
     + ramme(16.6, 8.9, 10.8, 6.3, idf)
     + fbillede(fLf, 16.6 + (10.8 - fw) / 2, 9.15, idb, k=0.85)[0]
     + tekstboks(16.9, 9.4 + fh, 10.3, 3.6,
                 p("**ΔE** = E_{2} − E_{1}", "T7", "T6") + p("energimåleren ved slut minus ved start", "T6", "T6")
                 + p("**Δm** = m_{1} − m_{2}", "T7", "T6") + p("m_{1} = kedel med vand, når den koger ved start", "T6", "T6"),
                 fid=idt),
     "Start først målingen, når vandet koger: ellers går en del af energien til opvarmning. Δm er massen af det fordampede vand (200 g). 1 kWh = 3600 kJ. Pas på dampen.",
     [[idf, idb, idt]])

# eksperiment 2
iq = nid()
side(overskrift("Eksperiment 2: Smeltevarme")
     + billede(fig("termokop-is"), 0.6, 2.5, 13.6, 10.2)
     + tekstboks(14.8, 2.6, 12.6, 8.0,
                 p("Vej koppen tom og med vand")
                 + p("Varmt vand: **40–60 °C**, mål **T**_{start}")
                 + p("Kom **2 tørre isterninger** i")
                 + p("Rør rundt, aflæs laveste **T**_{slut}")
                 + p("Vej koppen igen"))
     + tekstboks(14.8, 10.9, 12.6, 2.0, p("Hvorfor behøver vi ikke veje isterningerne først?", "T7", "T7"), "gr5", "P6", iq),
     "Isterningerne skal lige være begyndt at smelte (0 °C) og tørres af. Svar: m_is = m_{2} − m_{1} (koppen vejes efter, når isen er smeltet).",
     [[iq]])

# energiregnskab: klik for klik
linjer = [
    ("Varmt vand afgiver energi, isen optager den",
     [(Eaf, SORT), (EQ, SORT), (Eop, SORT)]),
    ("Isen bruger energien to steder",
     [(Eaf, SORT), (EQ, SORT), (Esm, NY), (PL, NY), (Eov, NY)]),
    ("Det varme vand køles ned",
     [(VAND, NY), (EQ, SORT), (Esm, SORT), (PL, SORT), (Eov, SORT)]),
    ("Isen smelter",
     [(VAND, SORT), (EQ, SORT), (MIS, NY), (LS, BLAA), (PL, SORT), (Eov, SORT)]),
    ("Smeltevandet varmes op fra 0 °C",
     [(VAND, SORT), (EQ, SORT), (MIS, SORT), (LS, BLAA), (PL, SORT), (SMV, NY)]),
]
ind, trin, y = overskrift("Energiregnskabet for isen"), [], 2.55
K = 0.95
for i, (forkl, dele) in enumerate(linjer):
    sti = formel(f"regnskab{i+1}", dele)
    fid1, fid2 = nid(), nid()
    xml, w, h = fbillede(sti, 1.4, y + 0.55, fid1, k=K)
    ind += tekstboks(1.3, y, 25, 0.6, p(forkl, "T7", "T6"), fid=fid2) + xml
    if i > 0:
        trin.append([fid2, fid1])
    else:
        ind = ind.replace(f' xml:id="{fid1}" draw:id="{fid1}"', "").replace(f' xml:id="{fid2}" draw:id="{fid2}"', "")
    y += 0.55 + h + 0.35
fdt = formel("delta-T", [(r"$\Delta T_{\text{vand}} = T_{\text{start}} - T_{\text{slut}}$", SORT),
                         (r"$\qquad \Delta T_{\text{smeltevand}} = T_{\text{slut}} - 0\,°\mathrm{C}$", SORT)])
idr, idd = nid(), nid()
xml, w, h = fbillede(fdt, 1.9, y + 0.25, idd, k=0.75)
ind += ramme(1.4, y, w + 1.0, h + 0.5, idr) + xml
trin.append([idr, idd])
side(ind, "Klik for klik: hvert klik erstatter et led (orange). L_s er markeret med blåt, den er det vi vil finde. "
          "Sidste klik: hvordan de to ΔT findes.", trin)

# isolér L_s
lang = formel("lang", [(VAND, SORT), (EQ, SORT), (MIS, SORT), (LS, BLAA), (PL, SORT), (SMV, SORT)])
trinliste = [
    ("Træk  m_{is} · c_{vand} · ΔT_{smeltevand}  fra på begge sider",
     [(VAND, SORT), (MI, NY), (SMV, NY), (EQ, SORT), (MIS, SORT), (LS, BLAA)]),
    ("Divider med  m_{is}  på begge sider",
     [(r"$\dfrac{m_{\text{vand}} \cdot c_{\text{vand}} \cdot \Delta T_{\text{vand}} - m_{\text{is}} \cdot c_{\text{vand}} \cdot \Delta T_{\text{smeltevand}}}{m_{\text{is}}}$", SORT),
      (EQ, SORT), (LS, BLAA)]),
    ("Byt om, så  L_{s}  står alene til venstre",
     [(LS, BLAA), (EQ, SORT),
      (r"$\dfrac{m_{\text{vand}} \cdot c_{\text{vand}} \cdot \Delta T_{\text{vand}} - m_{\text{is}} \cdot c_{\text{vand}} \cdot \Delta T_{\text{smeltevand}}}{m_{\text{is}}}$", SORT)]),
]
ind, trin = overskrift("Isolér L_{s}"), []
xml, w, h = fbillede(lang, 1.4, 2.6, k=K)
ind += xml
y = 2.6 + h + 0.5
for i, (forkl, dele) in enumerate(trinliste):
    sti = formel(f"isoler{i+1}", dele)
    fid1, fid2 = nid(), nid()
    xml, w, h = fbillede(sti, 1.9, y + 0.7, fid1, k=K)
    ids = [fid2, fid1]
    if i == len(trinliste) - 1:
        idr = nid()
        ind += ramme(1.4, y + 0.62, w + 1.0, h + 0.3, idr)
        ids.append(idr)
    ind += tekstboks(1.3, y, 25, 0.6, p(forkl, "T7", "T6"), fid=fid2) + xml
    trin.append(ids)
    y += 0.7 + h + 0.45
side(ind, "Øverst: den lange formel fra energiregnskabet. Hvert klik er ét trin i isoleringen af L_s.", trin)

# til journal
side(overskrift("Til journal")
     + tekstboks(1.2, 2.6, 25.6, 12,
                 p("**Eksperiment 1:** Beregn **L**_{f}, og sammenlign med tabelværdien.")
                 + p("Bliver **L**_{f} for stor eller for lille, når der går varme tabt?", "T7", "T6")
                 + p(" ")
                 + p("**Eksperiment 2:** Beregn **L**_{s}, og sammenlign med tabelværdien.")
                 + p("Hvorfor skal isterningerne være tørre og 0 °C?", "T7", "T6")
                 + p(" ")
                 + p("**Begge:** Hvor mange gange større er **L**_{f} end **L**_{s}? Hvad betyder det for molekylerne?")),
     "Spørgsmålene står også i vejledningen på crsite.")

# ---------------------------------------------------------------- skriv filen
zin = zipfile.ZipFile(skabelon)
c = zin.read("content.xml").decode("utf-8")
hoved = c.split("<office:presentation>")[0] + "<office:presentation>"
SUBSTILE = ""
for n in ("T3", "T4", "T5", "T6", "T7"):
    m = re.search(r'<style:style style:name="' + n + r'".*?</style:style>', hoved, re.S).group(0)
    SUBSTILE += m.replace(f'style:name="{n}"', f'style:name="S{n}"').replace("<style:text-properties ", '<style:text-properties style:text-position="sub 58%" ', 1)
hoved = hoved.replace("</office:automatic-styles>", SUBSTILE + "</office:automatic-styles>", 1)
hale = c[c.rfind("</draw:page>") + len("</draw:page>"):]
ny = hoved + "".join(sider) + hale
man = zin.read("META-INF/manifest.xml").decode("utf-8")
man = re.sub(r'\s*<manifest:file-entry manifest:full-path="(Pictures|Thumbnails)/[^"]+"[^>]*/>', "", man)
man = man.replace("</manifest:manifest>", "".join(
    f' <manifest:file-entry manifest:full-path="{v}" manifest:media-type="image/png"/>\n' for v in billeder.values()) + "</manifest:manifest>")
with zipfile.ZipFile(ud, "w") as z:
    z.writestr(zipfile.ZipInfo("mimetype"), zin.read("mimetype"), compress_type=zipfile.ZIP_STORED)
    for it in zin.infolist():
        n = it.filename
        if n in ("mimetype", "content.xml", "META-INF/manifest.xml") or n.startswith("Pictures/") or n.startswith("Thumbnails/"):
            continue
        z.writestr(n, zin.read(n), compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("content.xml", ny, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("META-INF/manifest.xml", man, compress_type=zipfile.ZIP_DEFLATED)
    for sti, navn in billeder.items():
        z.write(sti, navn, compress_type=zipfile.ZIP_STORED)
print(len(sider), "slides,", len(billeder), "billeder ->", ud)
