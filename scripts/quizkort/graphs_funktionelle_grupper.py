"""Figurer til siden "Funktionelle grupper" + quiz og byt (Kemi B).
Kør fra crsite-roden:  python3 scripts/quizkort/graphs_funktionelle_grupper.py
Kræver:  pip install rdkit cairosvg

Gemmer .svg (web) og .pdf (print/md2pdf) i
  static/img/funktionelle-grupper/        (teorisiden: grupperne farvet)
  static/img/quiz-funktionelle-grupper/   (quizkort: ingen farver – det er dem, eleven skal finde)
"""
import os
import re
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem.Draw import rdMolDraw2D
import cairosvg

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_T = os.path.join(ROOT, "static", "img", "funktionelle-grupper")
OUT_Q = os.path.join(ROOT, "static", "img", "quiz-funktionelle-grupper")
for d in (OUT_T, OUT_Q):
    os.makedirs(d, exist_ok=True)

FONT = "DejaVu Sans, Helvetica, Arial, sans-serif"


def hx(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


# ---------------------------------------------------------------- grupper
# navn, SMARTS, kerne-atomer (indeks i mønstret), farv også bindinger ud til R?, farve
# Rækkefølgen er prioriteten: et atom farves kun af den første gruppe, der finder det.
GRUPPER = [
    ("carboxylsyre", "[CX3](=O)[OX2H1]", (0, 1, 2), True, "#C39BD3"),
    ("ester", "[#6][CX3](=O)[OX2][#6]", (1, 2, 3), True, "#82E0AA"),
    ("amid", "[NX3][CX3](=O)", (0, 1, 2), True, "#E8C547"),
    ("aldehyd", "[CX3;H1,H2]=O", (0, 1), True, "#F8B26A"),
    ("keton", "[#6][CX3](=O)[#6]", (1, 2), True, "#F1948A"),
    ("phenol", "[OX2H]c", (0,), True, "#5DADE2"),
    ("alkohol", "[OX2H][CX4]", (0,), True, "#A9D4F7"),
    ("ether", "[#6][OD2;!$(O[CX3]=O)][#6]", (1,), True, "#76D7C4"),
    ("amin", "[NX3;!$(N[CX3]=O);!$(N=*);!$(N#*)]", (0,), True, "#F5A9D0"),
    ("alken", "[CX3]=[CX3]", (0, 1), False, "#C8C8C8"),
    ("aromat", "c1ccccc1", (0, 1, 2, 3, 4, 5), False, "#FBEE8C"),
]
FARVE = {g[0]: g[4] for g in GRUPPER}
LABEL = {
    "carboxylsyre": "carboxylsyre", "ester": "ester", "amid": "amid", "aldehyd": "aldehyd",
    "keton": "keton", "phenol": "phenol (OH på ring)", "alkohol": "alkohol", "ether": "ether",
    "amin": "amin", "alken": "alken (C=C)", "aromat": "benzenring",
}


def mol(smi, rlabels=None):
    m = Chem.MolFromSmiles(smi)
    Chem.RemoveStereochemistry(m)
    # aldehyd: skriv H'et på C-atomet (CHO), ellers kan aldehyd og keton ikke skelnes i en stregformel
    for c, _ in m.GetSubstructMatches(Chem.MolFromSmarts("[CX3;H1,H2;!$(C(=O)[O,N])]=O")):
        n = m.GetAtomWithIdx(c).GetTotalNumHs()
        m.GetAtomWithIdx(c).SetProp("atomLabel", "CH" if n == 1 else "CH<sub>2</sub>")
    if rlabels:  # atom-indeks -> "R" / "R'"
        for i, t in rlabels.items():
            m.GetAtomWithIdx(i).SetProp("atomLabel", t)
    AllChem.Compute2DCoords(m)
    return m


def find_grupper(m, vis=None):
    """Returnér (atomfarver, bindingsfarver, fundne grupper i rækkefølge)."""
    af, bf, fundet = {}, {}, []
    for navn, sma, kerne, ydre, farve in GRUPPER:
        if vis is not None and navn not in vis:
            continue
        p = Chem.MolFromSmarts(sma)
        for match in m.GetSubstructMatches(p):
            k = [match[i] for i in kerne]
            if any(a in af for a in k):
                continue
            c = hx(farve)
            for a in k:
                af[a] = c
            for b in m.GetBonds():
                i, j = b.GetBeginAtomIdx(), b.GetEndAtomIdx()
                if (i in k and j in k) or (ydre and (i in k) != (j in k)):
                    if b.GetIdx() not in bf:
                        bf[b.GetIdx()] = c
            if navn not in fundet:
                fundet.append(navn)
    return af, bf, fundet


def _opts(o, scale=60):
    o.scalingFactor = scale
    o.bondLineWidth = 2.2
    o.padding = 0.10
    o.baseFontSize = 0.75
    o.minFontSize = 17
    o.maxFontSize = 40
    o.multipleBondOffset = 0.18
    o.highlightRadius = 0.42
    o.fillHighlights = True
    o.continuousHighlight = True
    o.setBackgroundColour((1, 1, 1, 0))


def tegn(m, farv=True, vis=None, scale=60):
    """Tegn ét molekyle -> (svg-indhold uden <svg>-ramme, bredde, højde, grupper)."""
    d = rdMolDraw2D.MolDraw2DSVG(-1, -1)
    _opts(d.drawOptions(), scale)
    if farv:
        d.drawOptions().useBWAtomPalette()  # sort tekst – så er farven forbeholdt grupperne
        af, bf, fundet = find_grupper(m, vis)
        rdMolDraw2D.PrepareAndDrawMolecule(
            d, m, highlightAtoms=list(af), highlightAtomColors=af,
            highlightBonds=list(bf), highlightBondColors=bf)
    else:
        fundet = []
        rdMolDraw2D.PrepareAndDrawMolecule(d, m)
    d.FinishDrawing()
    svg = re.sub(r"<\?xml[^>]*\?>", "", d.GetDrawingText()).strip()
    mm = re.search(r"width='([\d.]+)px' height='([\d.]+)px'", svg)
    w, h = float(mm.group(1)), float(mm.group(2))
    # fjern RDKit's hvide baggrundsrektangel
    svg = re.sub(r"<rect style='opacity:1\.0;fill:#FFFFFF[^>]*>\s*</rect>", "", svg)
    return svg, w, h, fundet


def placer(svg, w, h, x, y, bw, bh, f=None):
    """Placér en RDKit-svg centreret i boksen (x, y, bw, bh) – formindskes kun, aldrig forstørres."""
    if f is None:
        f = min(1.0, bw / w, bh / h)
    nw, nh = w * f, h * f
    px, py = x + (bw - nw) / 2, y + (bh - nh) / 2
    mm = re.search(r"width='([\d.]+)px' height='([\d.]+)px'", svg)
    return svg.replace(mm.group(0), f"x='{px:.1f}' y='{py:.1f}' width='{nw:.1f}' height='{nh:.1f}'", 1)


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tekst(x, y, t, size=20, weight="normal", fill="#222", anchor="middle", style="normal"):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-family='{FONT}' font-size='{size}' "
            f"font-weight='{weight}' font-style='{style}' fill='{fill}' text-anchor='{anchor}'>{esc(t)}</text>")


def chips(grupper, cx, y, size=17):
    """Farvede 'mærkater' for de fundne grupper, centreret om cx."""
    bredder = [len(LABEL[g]) * size * 0.62 + 26 for g in grupper]
    total = sum(bredder) + 10 * (len(grupper) - 1)
    x = cx - total / 2
    ud = []
    for g, b in zip(grupper, bredder):
        ud.append(f"<rect x='{x:.1f}' y='{y:.1f}' width='{b:.1f}' height='{size + 12}' rx='{(size + 12) / 2:.1f}' "
                  f"fill='{FARVE[g]}' stroke='#555' stroke-width='0.8'/>")
        ud.append(tekst(x + b / 2, y + size + 2, LABEL[g], size=size))
        x += b + 10
    return "".join(ud)


def gem(svg, mappe, navn):
    p = os.path.join(mappe, navn)
    open(p + ".svg", "w", encoding="utf-8").write(svg)
    cairosvg.svg2pdf(bytestring=svg.encode("utf-8"), write_to=p + ".pdf")


def ark(W, H, indhold):
    return (f"<?xml version='1.0' encoding='utf-8'?>\n<svg xmlns='http://www.w3.org/2000/svg' "
            f"width='{W}px' height='{H}px' viewBox='0 0 {W} {H}'>"
            f"<rect width='{W}' height='{H}' fill='white'/>{indhold}</svg>")


# ---------------------------------------------------------------- teorisiden
def raekke(navn, mols, vis=None, celle=(330, 250), scale=55, chip=False, titel=None):
    """En række molekyler side om side. mols = [(smiles, navn, undertekst, rlabels)]"""
    cw, ch = celle
    top = 46 if titel else 10
    tekst_h = 62 + (44 if chip else 0)
    W, H = cw * len(mols), top + ch + tekst_h
    ud = [tekst(W / 2, 32, titel, 24, "bold")] if titel else []
    tegninger = [tegn(mol(smi, rl), True, vis, scale) for smi, _, _, rl in mols]
    f = min([1.0] + [min((cw - 16) / w, ch / h) for _, w, h, _ in tegninger])  # samme målestok i hele rækken
    if f < 1:  # tegn igen i mindre målestok, så skriften ikke krymper med
        tegninger = [tegn(mol(smi, rl), True, vis, scale * f * 0.97) for smi, _, _, rl in mols]
        f = None
    for i, ((smi, nv, under, rl), (s, w, h, fundet)) in enumerate(zip(mols, tegninger)):
        ud.append(placer(s, w, h, i * cw + 8, top, cw - 16, ch, f))
        ud.append(tekst(i * cw + cw / 2, top + ch + 26, nv, 21, "bold"))
        if under:
            ud.append(tekst(i * cw + cw / 2, top + ch + 52, under, 17, fill="#555", style="italic"))
        if chip:
            ud.append(chips(fundet, i * cw + cw / 2, top + ch + 66, 15))
    gem(ark(W, H, "".join(ud)), OUT_T, navn)


def eksempel(navn, smi, titel, celle=(760, 380), scale=60):
    """Ét stort molekyle med alle grupper farvet + farveforklaring nedenunder."""
    cw, ch = celle
    m = mol(smi)
    s, w, h, fundet = tegn(m, True, None, scale)
    W, H = cw, ch + 110
    ud = [placer(s, w, h, 10, 10, cw - 20, ch), tekst(W / 2, ch + 42, titel, 24, "bold"),
          chips(fundet, W / 2, ch + 62, 17)]
    gem(ark(W, H, "".join(ud)), OUT_T, navn)
    return fundet


def oversigt():
    """3×3-oversigt med den generelle struktur for hver gruppe (R = resten af molekylet)."""
    R = {0: "R"}
    skabeloner = [
        ("CO", "alkohol", "R–OH", "-ol", R),
        ("CC=O", "aldehyd", "R–CHO", "-al", R),
        ("CC(=O)C", "keton", "R–CO–R'", "-on", {0: "R", 3: "R'"}),
        ("CC(=O)O", "carboxylsyre", "R–COOH", "-syre", R),
        ("CC(=O)OC", "ester", "R–COO–R'", "-oat", {0: "R", 4: "R'"}),
        ("COC", "ether", "R–O–R'", "ether", {0: "R", 2: "R'"}),
        ("CN", "amin", "R–NH₂", "-amin", R),
        ("CC(N)=O", "amid", "R–CONH₂", "-amid", R),
        ("c1ccccc1", "aromat", "C₆H₆-ring", "benzen-", None),
    ]
    cw, ch, th = 300, 175, 78
    W, H = cw * 3, (ch + th) * 3
    ud = []
    for n, (smi, g, formel, endelse, rl) in enumerate(skabeloner):
        x, y = (n % 3) * cw, (n // 3) * (ch + th)
        m = mol(smi, rl)
        s, w, h, _ = tegn(m, True, [g], 58)
        ud.append(f"<rect x='{x + 6}' y='{y + 6}' width='{cw - 12}' height='{ch + th - 12}' rx='14' "
                  f"fill='none' stroke='{FARVE[g]}' stroke-width='4'/>")
        ud.append(placer(s, w, h, x + 14, y + 10, cw - 28, ch - 6))
        ud.append(tekst(x + cw / 2, y + ch + 22, LABEL[g].split(" ")[0].capitalize() if g != "aromat" else "Aromat", 22, "bold"))
        ud.append(tekst(x + cw / 2, y + ch + 50, f"{formel}   ·   {endelse}", 17, fill="#444"))
    gem(ark(W, H, "".join(ud)), OUT_T, "oversigt")


oversigt()

raekke("intro-c2", [
    ("CC", "ethan", "gas i naturgas", None),
    ("CCO", "ethanol", "alkohol i øl og vin", None),
    ("CC(=O)O", "ethansyre", "eddikesyre i eddike", None),
], celle=(300, 200), scale=70)

raekke("g-alkohol", [
    ("CCO", "ethanol", "sprit", None),
    ("CC(C)O", "propan-2-ol", "isopropanol, desinfektion", None),
    ("OCC(O)CO", "propan-1,2,3-triol", "glycerol, i sæbe og creme", None),
    ("CC(C)C1CCC(C)CC1O", "mentol", "pebermynte", None),
], celle=(300, 240))

raekke("g-aldehyd", [
    ("C=O", "methanal", "formaldehyd, konservering", None),
    ("CC=O", "ethanal", "dannes af ethanol i leveren", None),
    ("O=Cc1ccccc1", "benzaldehyd", "duft af marcipan", None),
], vis=["aldehyd"], celle=(330, 220), scale=60)

raekke("g-keton", [
    ("CC(C)=O", "propanon", "acetone, neglelakfjerner", None),
    ("CCC(C)=O", "butanon", "opløsningsmiddel", None),
    ("CC1=CCC(CC1=O)C(=C)C", "carvon", "duft af kommen og grøn mynte", None),
], vis=["keton"], celle=(330, 220), scale=60)

raekke("g-carboxylsyre", [
    ("OC=O", "methansyre", "myresyre, i myrer", None),
    ("CC(=O)O", "ethansyre", "eddikesyre", None),
    ("CCCC(=O)O", "butansyre", "lugt af harsk smør", None),
], celle=(330, 200), scale=60)

raekke("g-ester", [
    ("CCOC(C)=O", "ethylethanoat", "opløsningsmiddel i lim", None),
    ("CC(C)CCOC(C)=O", "3-methylbutylethanoat", "duft af banan", None),
    ("CCCC(=O)OCC", "ethylbutanoat", "duft af ananas", None),
], celle=(330, 200), scale=55)

raekke("g-ether", [
    ("COC", "dimethylether", "drivgas i spraydåser", None),
    ("CCOCC", "diethylether", "tidligere brugt til bedøvelse", None),
    ("COC(C)(C)C", "MTBE", "tilsat benzin", None),
], celle=(330, 200), scale=60)

raekke("g-amin", [
    ("CN", "methylamin", "", None),
    ("CN(C)C", "trimethylamin", "lugt af rådden fisk", None),
    ("NCCCCCN", "pentan-1,5-diamin", "cadaverin, lugt af ådsler", None),
], celle=(330, 200), scale=60)

raekke("g-amid", [
    ("CC(N)=O", "ethanamid", "acetamid", None),
    ("NC(N)=O", "urinstof", "i urin og kunstgødning", None),
    ("NCC(=O)NCC(=O)O", "peptidbinding", "to aminosyrer koblet sammen", None),
], vis=["amid"], celle=(330, 200), scale=60)

raekke("g-aromat", [
    ("c1ccccc1", "benzen", "", None),
    ("Cc1ccccc1", "methylbenzen", "toluen, i maling", None),
    ("Oc1ccccc1", "phenol", "OH direkte på ringen", None),
], celle=(330, 210), scale=60)

raekke("ester-dannelse", [
    ("CC(=O)O", "ethansyre", "carboxylsyre", None),
    ("CCO", "ethanol", "alkohol", None),
    ("CCOC(C)=O", "ethylethanoat", "ester", None),
], celle=(300, 190), scale=62)

FUND = {}
FUND["aspirin"] = eksempel("eks-aspirin", "CC(=O)Oc1ccccc1C(=O)O", "aspirin (acetylsalicylsyre)")
FUND["paracetamol"] = eksempel("eks-paracetamol", "CC(=O)Nc1ccc(O)cc1", "paracetamol (Panodil, Pamol)")
FUND["testosteron"] = eksempel("eks-testosteron", "CC12CCC3C(CCC4=CC(=O)CCC34C)C1CCC2O", "testosteron (mandligt kønshormon)")
FUND["oestradiol"] = eksempel("eks-oestradiol", "CC12CCC3C(CCc4cc(O)ccc34)C1CCC2O", "østradiol (det vigtigste østrogen)")

# ---------------------------------------------------------------- quizkort (uden farver)
RW, RH = 640, 370


def quiz(navn, smi, scale=55):
    m = mol(smi)
    s, w, h, _ = tegn(m, False, None, scale)
    f = min(1.0, (RW - 20) / w, (RH - 20) / h)
    if f < 1:  # tegn igen i mindre målestok, så skriften ikke krymper med
        s, w, h, _ = tegn(m, False, None, scale * f * 0.97)
    gem(ark(RW, RH, placer(s, w, h, 10, 10, RW - 20, RH - 20)), OUT_Q, navn)
    _, _, fundet = find_grupper(m)
    return fundet


QUIZ = [
    # Del 1 – én gruppe
    ("q01", "CCO"), ("q02", "CC=O"), ("q03", "CC(C)=O"), ("q04", "CC(=O)O"),
    ("q05", "CCN"), ("q06", "CC(N)=O"), ("q07", "CCOCC"), ("q08", "CCOC(C)=O"),
    ("q09", "c1ccccc1"), ("q10", "CCCC=O"), ("q11", "CCC(C)=O"), ("q12", "CCCC(=O)O"),
    ("q13", "CCCC(=O)OCC"), ("q14", "NC(N)=O"),
    # Del 2 – kendte molekyler
    ("q15", "CC(O)C(=O)O"), ("q16", "NCC(=O)O"), ("q17", "O=Cc1ccccc1"),
    ("q18", "CC(C)C1CCC(C)CC1O"), ("q19", "CC1=CCC(CC1=O)C(=C)C"),
    ("q20", "COc1cc(C=O)ccc1O"), ("q21", "CC(=O)Oc1ccccc1C(=O)O"), ("q22", "CC(=O)Nc1ccc(O)cc1"),
    ("q23", "CC(C)Cc1ccc(cc1)C(C)C(=O)O"), ("q24", "CC12CCC3C(CCC4=CC(=O)CCC34C)C1CCC2O"),
    ("q25", "CC12CCC3C(CCc4cc(O)ccc34)C1CCC2O"), ("q26", "CNCC(O)c1ccc(O)c(O)c1"),
    ("q27", "CCOC(=O)c1ccc(N)cc1"), ("q28", "CCN(CC)CC(=O)Nc1c(C)cccc1C"),
    ("q29", "O=CC(O)C(O)C(O)C(O)CO"),
    ("q30", "COC(=O)C(Cc1ccccc1)NC(=O)C(N)CC(=O)O"),
]
for n, smi in QUIZ:
    FUND[n] = quiz(n, smi)

for k, v in FUND.items():
    print(f"{k:12s} {len(v)}: {', '.join(v)}")
print("Skrevet til", OUT_T, "og", OUT_Q)
