"""Figurer til siden "Alkohol" (Kemi B, Organisk).
Kør fra crsite-roden:  python3 scripts/quizkort/graphs_alkohol.py
Kræver:  pip install rdkit cairosvg
Samme tegnestil og farver som graphs_funktionelle_grupper.py (alkohol = lyseblå, aldehyd = orange,
keton = rød, carboxylsyre = lilla). Gemmer .svg (web) og .pdf (print) i static/img/alkohol/
"""
import os
import re
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem.Draw import rdMolDraw2D
import cairosvg

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_T = os.path.join(ROOT, "static", "img", "alkohol")
for d in (OUT_T,):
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
    o.annotationFontScale = 0.9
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




# ---------------------------------------------------------------- særlige til alkoholsiden
def molnr(smi, noter=None):
    """mol() + små numre ved C-atomerne i hovedkæden (atom-indeks -> "1", "2" ...)."""
    m = mol(smi)
    for i, t in (noter or {}).items():
        m.GetAtomWithIdx(i).SetProp("atomNote", t)
    return m


def molz(smi):
    """mol() men behold cis/trans (fx bladalkohol, der er cis = Z)."""
    m = Chem.MolFromSmiles(smi)
    AllChem.Compute2DCoords(m)
    return m


def raekke2(navn, items, vis=None, celle=(300, 230), scale=55):
    """Som raekke(), men tager færdige Mol-objekter: items = [(Mol, navn, undertekst)]."""
    cw, ch = celle
    top, tekst_h = 10, 62
    W, H = cw * len(items), top + ch + tekst_h
    tegninger = [tegn(m, True, vis, scale) for m, _, _ in items]
    f = min([1.0] + [min((cw - 16) / w, ch / h) for _, w, h, _ in tegninger])
    if f < 1:
        tegninger = [tegn(m, True, vis, scale * f * 0.97) for m, _, _ in items]
        f = None
    ud = []
    for i, ((m, nv, under), (s, w, h, _)) in enumerate(zip(items, tegninger)):
        ud.append(placer(s, w, h, i * cw + 8, top, cw - 16, ch, f))
        ud.append(tekst(i * cw + cw / 2, top + ch + 26, nv, 21, "bold"))
        if under:
            ud.append(tekst(i * cw + cw / 2, top + ch + 52, under, 17, fill="#555", style="italic"))
    gem(ark(W, H, "".join(ud)), OUT_T, navn)


C_OH = "#2E86C1"     # C-atomet med OH
C_NABO = "#F5B041"   # C-naboerne


def tegn_klasse(smi, scale=60):
    """Farv OH (lyseblå), C-atomet med OH (mørkeblå) og dets C-naboer (orange)."""
    m = mol(smi)
    o = [a for a in m.GetAtoms() if a.GetSymbol() == "O"][0]
    c = o.GetNeighbors()[0]
    naboer = [a.GetIdx() for a in c.GetNeighbors() if a.GetSymbol() == "C"]
    af = {o.GetIdx(): hx(FARVE["alkohol"]), c.GetIdx(): hx(C_OH)}
    af.update({i: hx(C_NABO) for i in naboer})
    bf = {m.GetBondBetweenAtoms(o.GetIdx(), c.GetIdx()).GetIdx(): hx(FARVE["alkohol"])}
    d = rdMolDraw2D.MolDraw2DSVG(-1, -1)
    _opts(d.drawOptions(), scale)
    d.drawOptions().useBWAtomPalette()
    rdMolDraw2D.PrepareAndDrawMolecule(d, m, highlightAtoms=list(af), highlightAtomColors=af,
                                       highlightBonds=list(bf), highlightBondColors=bf)
    d.FinishDrawing()
    svg = re.sub(r"<\?xml[^>]*\?>", "", d.GetDrawingText()).strip()
    mm = re.search(r"width='([\d.]+)px' height='([\d.]+)px'", svg)
    svg = re.sub(r"<rect style='opacity:1\.0;fill:#FFFFFF[^>]*>\s*</rect>", "", svg)
    return svg, float(mm.group(1)), float(mm.group(2)), len(naboer)


def klasser():
    data = [("CCCO", "primær", "propan-1-ol"),
            ("CC(C)O", "sekundær", "propan-2-ol"),
            ("CC(C)(C)O", "tertiær", "2-methylpropan-2-ol")]
    cw, ch = 320, 220
    W, H = cw * 3, ch + 150
    ud = []
    for i, (smi, klasse, navn) in enumerate(data):
        s, w, h, n = tegn_klasse(smi)
        ud.append(placer(s, w, h, i * cw + 10, 10, cw - 20, ch))
        ud.append(tekst(i * cw + cw / 2, ch + 36, klasse.capitalize() + " alkohol", 23, "bold"))
        ud.append(tekst(i * cw + cw / 2, ch + 64, navn, 18, fill="#555", style="italic"))
        ud.append(tekst(i * cw + cw / 2, ch + 94, f"C-atomet med OH har {n} C-nabo" + ("er" if n > 1 else ""), 17))
    # farveforklaring
    y = ch + 118
    forkl = [(FARVE["alkohol"], "OH-gruppen"), (C_OH, "C-atomet med OH"), (C_NABO, "C-naboer")]
    x = W / 2 - 330
    for farve, t in forkl:
        ud.append(f"<circle cx='{x:.1f}' cy='{y + 10}' r='10' fill='{farve}' stroke='#555' stroke-width='0.8'/>")
        ud.append(tekst(x + 18, y + 16, t, 17, anchor="start"))
        x += 230
    gem(ark(W, H, "".join(ud)), OUT_T, "klasser")


def pil(x, y, bredde, label, ok=True):
    """Reaktionspil fra (x, y) med tekst over. ok=False: rød pil med kryds."""
    farve = "#333" if ok else "#C0392B"
    x2 = x + bredde
    ud = [f"<line x1='{x:.1f}' y1='{y:.1f}' x2='{x2 - 12:.1f}' y2='{y:.1f}' stroke='{farve}' stroke-width='3'"
          + ("" if ok else " stroke-dasharray='7,5'") + "/>",
          f"<polygon points='{x2:.1f},{y:.1f} {x2 - 16:.1f},{y - 8:.1f} {x2 - 16:.1f},{y + 8:.1f}' fill='{farve}'/>",
          tekst(x + bredde / 2, y - 14, label, 18, "bold", fill=farve)]
    if not ok:
        cx = x + bredde / 2
        ud.append(f"<path d='M{cx - 11},{y - 11} L{cx + 11},{y + 11} M{cx - 11},{y + 11} L{cx + 11},{y - 11}' "
                  f"stroke='#C0392B' stroke-width='4'/>")
    return "".join(ud)


def reaktion(navn, raekker, celle=(250, 190), pilb=130, labelb=150, scale=58):
    """raekker = [(etiket, [(smiles, navn, under), (piltekst, ok), (smiles, ...), ...])].
    smiles=None giver et tomt felt med teksten i 'navn'."""
    cw, ch = celle
    rh = ch + 70
    ncols = max(len(r[1]) for r in raekker)
    nmol = (ncols + 1) // 2
    W = labelb + nmol * cw + (ncols // 2) * pilb
    H = rh * len(raekker) + 10
    ud = []
    for r, (etiket, ting) in enumerate(raekker):
        y0 = 10 + r * rh
        if r:
            ud.append(f"<line x1='20' y1='{y0 - 6}' x2='{W - 20}' y2='{y0 - 6}' stroke='#ddd' stroke-width='1.5'/>")
        ud.append(tekst(labelb / 2, y0 + ch / 2 + 8, etiket, 22, "bold", fill="#2E4053"))
        x = labelb
        for t in ting:
            if len(t) == 2:  # pil
                ud.append(pil(x + 8, y0 + ch / 2, pilb - 16, t[0], t[1]))
                x += pilb
                continue
            smi, nv, under = t
            if smi:
                s, w, h, _ = tegn(mol(smi), True, None, scale)
                ud.append(placer(s, w, h, x + 6, y0, cw - 12, ch - 10))
            ud.append(tekst(x + cw / 2, y0 + ch + 18, nv, 20, "bold" if smi else "normal",
                            fill="#222" if smi else "#C0392B"))
            if under:
                ud.append(tekst(x + cw / 2, y0 + ch + 44, under, 16, fill="#555", style="italic"))
            x += cw
    gem(ark(W, H, "".join(ud)), OUT_T, navn)


# ---------------------------------------------------------------- figurerne
raekke("kendte", [
    ("CO", "methanol", "trædsprit – meget giftig", None),
    ("CCO", "ethanol", "i øl, vin og spiritus", None),
    ("CC(C)O", "propan-2-ol", "isopropanol, hospitalssprit", None),
    ("OCCO", "ethan-1,2-diol", "glycol, i kølervæske", None),
], celle=(290, 200), scale=62)

klasser()

raekke2("navne-c4", [
    (molnr("OCCCC", {1: "1", 2: "2", 3: "3", 4: "4"}), "butan-1-ol", "primær"),
    (molnr("CC(O)CC", {0: "1", 1: "2", 3: "3", 4: "4"}), "butan-2-ol", "sekundær"),
    (molnr("OCC(C)C", {1: "1", 2: "2", 4: "3"}), "2-methylpropan-1-ol", "primær"),
    (molnr("CC(C)(C)O", {0: "1", 1: "2", 3: "3"}), "2-methylpropan-2-ol", "tertiær"),
], celle=(290, 210), scale=60)

raekke2("navne-flere", [
    (molnr("OCCC(C)C", {1: "1", 2: "2", 3: "3", 5: "4"}), "3-methylbutan-1-ol", "fuselalkohol – lugter skarpt"),
    (molnr("OC1CCCCC1", {1: "1"}), "cyclohexanol", "OH på en ring af 6 C"),
    (molnr("OCCO", {1: "1", 2: "2"}), "ethan-1,2-diol", "to OH-grupper: -diol"),
    (molnr("OCC(O)CO", {1: "1", 2: "2", 4: "3"}), "propan-1,2,3-triol", "glycerol: -triol"),
], celle=(290, 210), scale=60)

reaktion("oxidation", [
    ("primær", [("CCO", "ethanol", "alkohol"), ("[O]", True),
                ("CC=O", "ethanal", "aldehyd"), ("[O]", True),
                ("CC(=O)O", "ethansyre", "carboxylsyre")]),
    ("sekundær", [("CC(C)O", "propan-2-ol", "alkohol"), ("[O]", True),
                  ("CC(C)=O", "propanon", "keton"), ("[O]", False),
                  (None, "ingen reaktion", "")]),
    ("tertiær", [("CC(C)(C)O", "2-methylpropan-2-ol", "alkohol"), ("[O]", False),
                 (None, "ingen reaktion", "")]),
])

reaktion("kroppen", [
    ("ethanol", [("CCO", "ethanol", "gør os fulde"), ("ADH", True),
                 ("CC=O", "ethanal", "acetaldehyd – giftig"), ("ALDH", True),
                 ("CC(=O)O", "ethansyre", "eddikesyre – nedbrydes videre")]),
    ("methanol", [("CO", "methanol", "trædsprit"), ("ADH", True),
                  ("C=O", "methanal", "formaldehyd"), ("ALDH", True),
                  ("OC=O", "methansyre", "myresyre – skader synsnerven")]),
], celle=(270, 170))

raekke("mynte", [
    ("CC(C)C1CCC(C)CC1O", "mentol", "pebermynte – alkohol", None),
    ("CC(C)C1CCC(C)CC1=O", "menthon", "også i pebermynte – keton", None),
    ("CC1=CCC(CC1=O)C(=C)C", "carvon", "grøn mynte og kommen – keton", None),
], vis=["alkohol", "keton"], celle=(330, 230), scale=58)

raekke("duft-1", [
    ("CC(C)=CCCC(C)(O)C=C", "linalool", "lavendel og koriander", None),
    ("CC(C)=CCCC(C)=CCO", "geraniol", "rose og geranium", None),
    ("OCCc1ccccc1", "2-phenylethanol", "duften af rose", None),
], vis=["alkohol"], celle=(330, 230), scale=55)

raekke2("duft-2", [
    (molz("CC/C=C\\CCO"), "(Z)-hex-3-en-1-ol", "nyslået græs"),
    (mol("CCCCCC(O)C=C"), "oct-1-en-3-ol", "champignon og skovbund"),
    (mol("CC1CCCC2(C)CCCCC12O"), "geosmin", "jord efter regn"),
], vis=["alkohol"], celle=(330, 230), scale=55)

print("Skrevet til", OUT_T)
