"""Strukturformler til quiz og byt – Basic organisk (Kemi B).
Kør fra crsite-roden:  python3 scripts/quizkort/graphs_basic_organisk.py
Gemmer .svg (web) og .pdf (print) i static/img/quiz-basic-organisk/
Kræver:  pip install rdkit cairosvg

Tre tegnestile:
  skelet  – stregformel uden C og H (kun OH skrives)
  clabel  – kæden tegnes, men hvert C skrives som CH3, CH2, CH ...
  lewis   – alle atomer og alle H skrives (kun til små molekyler)
"""
import os
from rdkit import Chem
from rdkit.Chem import AllChem, Draw
from rdkit.Chem.Draw import rdMolDraw2D
import cairosvg

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "static", "img", "quiz-basic-organisk")
os.makedirs(OUT, exist_ok=True)

SUB = str.maketrans("", "")


def _mol(smi, stil):
    m = Chem.MolFromSmiles(smi)
    if stil == "lewis":
        m = Chem.AddHs(m)
    if stil == "clabel":
        for a in m.GetAtoms():
            if a.GetSymbol() == "C":
                n = a.GetTotalNumHs()
                a.SetProp("atomLabel", "C" if n == 0 else ("CH" if n == 1 else f"CH<sub>{n}</sub>"))
    AllChem.Compute2DCoords(m)
    return m


def _opts(o):
    o.scalingFactor = 85
    o.bondLineWidth = 2.5
    o.padding = 0.12
    o.baseFontSize = 0.8
    o.maxFontSize = 60
    o.minFontSize = 14
    o.multipleBondOffset = 0.18
    o.legendFontSize = 26
    o.legendFraction = 0.16
    o.setBackgroundColour((1, 1, 1, 1))


RW, RH = 640, 370   # fast ramme (px) -> samme målestok på alle kort


def ramme(svg):
    """Læg tegningen midt i en fast ramme, så små molekyler ikke blæses op."""
    import re
    svg = re.sub(r"<\?xml[^>]*\?>", "", svg).strip()
    m = re.search(r"width='([\d.]+)px' height='([\d.]+)px'", svg)
    w, h = float(m.group(1)), float(m.group(2))
    f = min(1.0, RW / w, RH / h)
    nw, nh = w * f, h * f
    x, y = (RW - nw) / 2, (RH - nh) / 2
    inner = svg.replace(m.group(0), f"x='{x:.1f}' y='{y:.1f}' width='{nw:.1f}' height='{nh:.1f}'", 1)
    return (f"<?xml version='1.0' encoding='utf-8'?>\n<svg xmlns='http://www.w3.org/2000/svg' "
            f"width='{RW}px' height='{RH}px' viewBox='0 0 {RW} {RH}'>"
            f"<rect width='{RW}' height='{RH}' fill='white'/>{inner}</svg>")


def gem(svg, navn, fast=True):
    if fast:
        svg = ramme(svg)
    open(os.path.join(OUT, navn + ".svg"), "w", encoding="utf-8").write(svg)
    cairosvg.svg2pdf(bytestring=svg.encode("utf-8"), write_to=os.path.join(OUT, navn + ".pdf"))


def et(navn, smi, stil="skelet"):
    m = _mol(smi, stil)
    d = rdMolDraw2D.MolDraw2DSVG(-1, -1)
    _opts(d.drawOptions())
    if stil == "clabel":
        d.drawOptions().baseFontSize = 0.55
        d.drawOptions().scalingFactor = 100
    rdMolDraw2D.PrepareAndDrawMolecule(d, m)
    d.FinishDrawing()
    gem(d.GetDrawingText(), navn)


def to(navn, a, b, stil="skelet"):
    """To stoffer side om side med etiket (A og B) – til kogepunkt-kort."""
    ms = [_mol(s, stil) for s, _ in (a, b)]
    d = rdMolDraw2D.MolDraw2DSVG(720, 300, 360, 300)
    _opts(d.drawOptions())
    d.drawOptions().scalingFactor = 45
    d.drawOptions().bondLineWidth = 3
    d.DrawMolecules(ms, legends=[a[1], b[1]])
    d.FinishDrawing()
    gem(d.GetDrawingText(), navn, fast=False)


# ---------------- navngiv
et("n01", "CCC", "lewis")
et("n02", "CCCC")
et("n03", "CCCCCC")
et("n04", "CC(C)C", "clabel")
et("n05", "CC(C)CCCCC")
et("n06", "CCC(C)CC", "clabel")
et("n07", "CC(C)C(C)C")
et("n08", "CCC(CC)CCC")
et("n09", "CC(C)(C)C")
et("n10", "C=C", "lewis")
et("n11", "C=CC", "clabel")
et("n12", "C/C=C/C")
et("n13", "C=CCCC")
et("n14", "CC=C(C)C")
et("n15", "CC/C=C/CC", "clabel")
et("n16", "C#C", "lewis")
et("n17", "C#CC", "clabel")
et("n18", "CC#CC")
et("n19", "CO", "lewis")
et("n20", "CCCO")
et("n21", "CC(O)C", "clabel")
et("n22", "CCC(C)(C)O")
et("n23", "CCC(O)CC")
et("n24", "OCCO", "clabel")
et("n25", "OCC(O)CO")
# ---------------- tæl
et("t03", "CC(C)CCC")
et("t06", "C/C=C/C")
et("t07", "CCO", "lewis")
# ---------------- egenskaber
to("e01", ("CCCCC", "A: pentan"), ("CCCCCC", "B: hexan"))
to("e02", ("CCCCC", "A: pentan"), ("CC(C)(C)C", "B: 2,2-dimethylpropan"))
to("e03", ("CCC", "A: propan"), ("CCO", "B: ethanol"))
to("e04", ("CCCC", "A: butan"), ("CCCCO", "B: butan-1-ol"))
to("e05", ("CCCO", "A: propan-1-ol"), ("OCCO", "B: ethan-1,2-diol"))
et("s01", "CCO")
et("s02", "CCCCCCO")
et("s03", "OCC(O)CO")
et("s04", "CCCCC")
et("s05", "OCCCCCCO")
et("s06", "CO")
print("Skrevet til", OUT)
