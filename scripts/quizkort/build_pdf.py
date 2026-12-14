"""Laver print-PDF med quiz-og-byt kort (2 x 4 pr. A4) ud fra data/quiz/<navn>.yaml
Kør fra crsite-roden:  python3 scripts/quizkort/build_pdf.py integration
Resultat: static/pdfs/quiz-<navn>.pdf"""
import os, re, sys, subprocess, tempfile, shutil
import yaml

navn = sys.argv[1] if len(sys.argv) > 1 else "integration"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
data = yaml.safe_load(open(os.path.join(ROOT, "data", "quiz", f"{navn}.yaml"), encoding="utf-8"))
IMG = os.path.join(ROOT, "static", "img", f"quiz-{navn}")  # grafer/billeder: <navn>.pdf til print, <navn>.svg til web
OUTPDF = os.path.join(ROOT, "static", "pdfs", f"quiz-{navn}.pdf")

# Kategorier: kan defineres i YAML under "typer" (navn: {label, farve}); ellers bruges standarden
STD_TYPER = {"graf": {"label": "Aflæs grafen", "farve": "2471A3"},
             "begreb": {"label": "Begreb", "farve": "1E8449"},
             "funktion": {"label": "Integrér", "farve": "CA6F1E"}}
TYPER = data.get("typer") or STD_TYPER
ERSTAT = {"·": r"$\cdot$", "→": r"$\rightarrow$", "✓": r"$\checkmark$", "²": r"$^2$", "³": r"$^3$",
          "½": r"$\tfrac{1}{2}$", "–": "--", "…": r"\dots{}", "%": r"\%", "&": r"\&", "#": r"\#"}

def tex(s):
    """Tekst -> LaTeX. Matematik mellem $...$ bevares; resten får specialtegn erstattet.
    <span style="color:#RRGGBB">…</span> og <b>…</b> bliver til farvet/fed tekst."""
    s = str(s)
    s = re.sub(r'<span style="color:#([0-9a-fA-F]{6})[^"]*">(.*?)</span>', r"\\textcolor[HTML]{\1}{\\textbf{\2}}", s)
    s = re.sub(r"<b>(.*?)</b>", r"\\textbf{\1}", s)
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"<[^>]+>", "", s)
    dele = re.split(r"(\$[^$]+\$)", s)
    ud = []
    for d in dele:
        if d.startswith("$") and d.endswith("$") and len(d) > 1:
            ud.append(d)
        else:
            d = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", d)
            d = re.sub(r"(?<![*\w])\*([^*\n]+?)\*(?![*\w])", r"\\emph{\1}", d)  # *kursiv*
            for a, b in ERSTAT.items():
                d = d.replace(a, b)
            ud.append(d)
    return "".join(ud)

KOL = int(data.get("print_kolonner", 2))   # kort pr. række
RK = int(data.get("print_raekker", 4))      # rækker pr. side
W, H = 210.0 / KOL, 297.0 / RK              # kortstørrelse i mm
PR_SIDE = KOL * RK
KUN_HINT = bool(data.get("print_kun_hint"))  # print: intet svar, kun hint (uden ordet "Hint:")
SKRIFT = data.get("print_skrift", r"\Large")            # skriftstørrelse til spørgsmålet
SKRIFT_LANG = data.get("print_skrift_lang", SKRIFT)     # ... når spørgsmålet er langt
LANG_GRAENSE = int(data.get("print_lang_graense", 10**6))  # antal tegn før SKRIFT_LANG bruges
STRIBE = 9.0 if KUN_HINT else 16.0          # højde på feltet nederst (mm)
SVAR_KANT = bool(data.get("print_svar_kant"))  # print: hint lidt oppe, svaret helt ude i kanten (kan dækkes med en finger)
SK = float(data.get("print_svar_hoejde", 8.0)) if SVAR_KANT else 0.0   # højde på svar-kanten (mm)
if SVAR_KANT:
    STRIBE = float(data.get("print_hint_hoejde", 8.0))
KANT_SKRIFT = data.get("print_kant_skrift", r"\small")   # skrift i hint og svar (svar-kant-layout)
CENTRER = bool(data.get("print_centreret"))   # print: spørgsmålet midt på kortet uden bjælke
TRIN = [tuple(x) for x in data.get("print_skrift_trin", [[999, r"\LARGE"]])]  # [maks antal tegn, skrift]
pages = []
kort = sorted(data["kort"], key=lambda k: k["nr"])
for i in range(0, len(kort), PR_SIDE):
    pages.append(kort[i:i + PR_SIDE])

def card(k, col, row):
    x0, y0 = col * W, row * H           # øverste venstre hjørne (y nedad)
    typ = TYPER.get(k["type"], {}).get("label", k["type"])
    farve = "type" + re.sub(r"[^a-zA-Z]", "", k["type"])
    badge = rf"\colorbox{{{farve}}}{{\color{{white}}\sffamily\bfseries\footnotesize\,{k['nr']}\ \ {typ}\,}}"
    maerke = None if data.get("print_skjul_maerke") else (k.get("maerke") or ("enhed" if k.get("enhed") else None))
    if maerke:
        badge += rf"\ \colorbox{{enhed}}{{\sffamily\bfseries\footnotesize\,{tex(maerke)}\,}}"
    har_bill = bool(k.get("billede"))
    uden_svar = bool(data.get("print_uden_svar"))  # kun spørgsmål på printet – svar/hint står på hjemmesiden
    spm_str = r"\small" if har_bill else (SKRIFT_LANG if len(re.sub(r"<[^>]+>", "", str(k["spm"]))) > LANG_GRAENSE else SKRIFT)
    bill = ""
    if har_bill:
        bh = float(data.get("print_billede_hoejde", 52 if uden_svar else 37))
        bill = rf"\par\vspace{{1mm}}\centering\includegraphics[height={bh}mm,width=90mm,keepaspectratio]{{{os.path.join(IMG, k['billede'])}.pdf}}"
    body = (rf"\begin{{minipage}}[t][{H-(10 if uden_svar else STRIBE+SK+8):.1f}mm][t]{{{W-10:.1f}mm}}{badge}\par\vspace{{{1.5 if har_bill else (0.8 if SVAR_KANT else (2 if KUN_HINT else 4))}mm}}"
            rf"{{{spm_str}\raggedright {tex(k['spm'])}\par}}{bill}\end{{minipage}}")
    if SVAR_KANT and har_bill:   # billede til højre, tekst til venstre (svar-kant-layout)
        bh = float(data.get("print_billede_hoejde", 24))
        venstre = rf"\begin{{minipage}}[t]{{{W-10-bh-4:.1f}mm}}{badge}\par\vspace{{2mm}}{{{SKRIFT}\raggedright {tex(k['spm'])}\par}}\end{{minipage}}"
        hoejre = rf"\begin{{minipage}}[t]{{{bh+2:.1f}mm}}\vspace{{0pt}}\includegraphics[height={bh}mm]{{{os.path.join(IMG, k['billede'])}.pdf}}\end{{minipage}}"
        body = rf"\begin{{minipage}}[t]{{{W-10:.1f}mm}}{venstre}\hfill{hoejre}\end{{minipage}}"
    if uden_svar and CENTRER:   # kun spørgsmål, midt på kortet, størst mulige skrift
        rent = re.sub(r"<[^>]+>", "", str(k["spm"]))
        str_ = next((st for graense, st in TRIN if len(rent) <= graense), TRIN[-1][1])
        indhold = rf"\begin{{minipage}}{{{W-8:.1f}mm}}\centering{{{str_} {tex(k['spm'])}\par}}\end{{minipage}}"
        return rf"""
\node[anchor=center,inner sep=0] at ([xshift={x0+W/2}mm,yshift=-{y0+H/2}mm]current page.north west) {{{indhold}}};
"""
    if uden_svar:
        return rf"""
\node[anchor=north west,inner sep=0] at ([xshift={x0+5}mm,yshift=-{y0+4}mm]current page.north west) {{{body}}};
"""
    if KUN_HINT:
        indhold = rf"\small {tex(k.get('hint', ''))}"
    elif k.get("svar"):
        indhold = (rf"\textbf{{Svar:}} {tex(k['svar'])}"
                   + (rf"\par\vspace{{0.6mm}}{{\scriptsize\color{{black!65}}\textbf{{Hint:}} {tex(k['hint'])}}}" if k.get('hint') else ""))
    else:  # kun hint (fx flashcards uden svar)
        indhold = rf"\textbf{{Hint:}} {tex(k.get('hint', ''))}"
    if SVAR_KANT:
        rå = re.sub(r"<[^>]+>", "", str(k.get("svar", "")).split("<br>")[0]).strip()
        hint_box = (rf"\rotatebox{{180}}{{\begin{{minipage}}[c][{STRIBE-2:.0f}mm][c]{{{W-14:.1f}mm}}" + KANT_SKRIFT + r"\raggedright "
                    + tex(k.get("hint", "")) + r"\end{minipage}}")
        svar_box = (rf"\rotatebox{{180}}{{\begin{{minipage}}[c][{SK-1:.0f}mm][c]{{{W-14:.1f}mm}}" + KANT_SKRIFT + r"\raggedright\color{black!80} "
                    + tex(rå) + r"\end{minipage}}")
        top = y0 + H - 2 - SK          # overkant af svar-kanten
        return rf"""
\node[anchor=north west,inner sep=0] at ([xshift={x0+5}mm,yshift=-{y0+3}mm]current page.north west) {{{body}}};
\fill[svarbg] ([xshift={x0+3}mm,yshift=-{top-1}mm]current page.north west) rectangle ([xshift={x0+W-3}mm,yshift=-{top-1-STRIBE}mm]current page.north west);
\node[anchor=center,inner sep=0] at ([xshift={x0+W/2}mm,yshift=-{top-1-STRIBE/2}mm]current page.north west) {{{hint_box}}};
\draw[black!25,line width=0.3pt] ([xshift={x0+3}mm,yshift=-{top}mm]current page.north west) -- ([xshift={x0+W-3}mm,yshift=-{top}mm]current page.north west);
\node[anchor=center,inner sep=0] at ([xshift={x0+W/2}mm,yshift=-{top+SK/2}mm]current page.north west) {{{svar_box}}};
"""
    svar = (rf"\rotatebox{{180}}{{\begin{{minipage}}[c][{STRIBE-2:.0f}mm][c]{{{W-14:.1f}mm}}\footnotesize\raggedright"
            + indhold + r"\end{minipage}}")
    return rf"""
\node[anchor=north west,inner sep=0] at ([xshift={x0+5}mm,yshift=-{y0+4}mm]current page.north west) {{{body}}};
\fill[svarbg] ([xshift={x0+3}mm,yshift=-{y0+H-3}mm]current page.north west) rectangle ([xshift={x0+W-3}mm,yshift=-{y0+H-3-STRIBE}mm]current page.north west);
\node[anchor=center,inner sep=0] at ([xshift={x0+W/2}mm,yshift=-{y0+H-3-STRIBE/2}mm]current page.north west) {{{svar}}};
"""

def bg_af(k):
    b = k.get("baggrund") or TYPER.get(k["type"], {}).get("baggrund")
    return str(b).lstrip("#").upper() if b else None

doc = [r"""\documentclass[a4paper]{article}
\usepackage[margin=0mm]{geometry}
\usepackage{fontspec}
\usepackage{amsmath,amssymb,graphicx,tikz,xcolor}
\usepackage[version=4]{mhchem}
""" + "".join(rf"\definecolor{{type{re.sub(r'[^a-zA-Z]', '', n)}}}{{HTML}}{{{str(t.get('farve','2471A3')).lstrip('#')}}}" for n, t in TYPER.items())
+ "".join(rf"\definecolor{{bg{h}}}{{HTML}}{{{h}}}" for h in sorted({bg_af(k) for k in kort if bg_af(k)})) + r"""
\definecolor{enhed}{HTML}{F9E79F}\definecolor{svarbg}{HTML}{EAF2F8}
\pagestyle{empty}\setlength{\parindent}{0pt}
\begin{document}"""]
for p in pages:
    doc.append(r"\null\begin{tikzpicture}[remember picture,overlay]")
    # klippelinjer
    for c in range(1, KOL):
        doc.append(rf"\draw[black!35,dashed,line width=0.3pt] ([xshift={c*W}mm]current page.north west) -- ([xshift={c*W}mm]current page.south west);")
    for r in range(1, RK):
        doc.append(rf"\draw[black!35,dashed,line width=0.3pt] ([yshift=-{r*H}mm]current page.north west) -- ([yshift=-{r*H}mm]current page.north east);")
    for j, k in enumerate(p):
        if bg_af(k):   # svag baggrundsfarve på hele kortet (pr. kort eller pr. type)
            c, r = j % KOL, j // KOL
            doc.append(rf"\fill[bg{bg_af(k)}] ([xshift={c*W}mm,yshift=-{r*H}mm]current page.north west) rectangle ([xshift={(c+1)*W}mm,yshift=-{(r+1)*H}mm]current page.north west);")
        doc.append(card(k, j % KOL, j // KOL))
    if any(bg_af(k) for k in p):   # klippelinjer oven på baggrundene
        for c in range(1, KOL):
            doc.append(rf"\draw[black!35,dashed,line width=0.3pt] ([xshift={c*W}mm]current page.north west) -- ([xshift={c*W}mm]current page.south west);")
        for r in range(1, RK):
            doc.append(rf"\draw[black!35,dashed,line width=0.3pt] ([yshift=-{r*H}mm]current page.north west) -- ([yshift=-{r*H}mm]current page.north east);")
    doc.append(rf"\node[anchor=south,font=\tiny\sffamily,text=black!40] at ([yshift=1mm]current page.south) {{{tex(data['titel'])}}};")
    doc.append(r"\end{tikzpicture}\newpage")
doc.append(r"\end{document}")

tmp = tempfile.mkdtemp()
with open(os.path.join(tmp, "kort.tex"), "w", encoding="utf-8") as f:
    f.write("\n".join(doc))
for _ in range(2):  # to gennemløb, så tikz kan placere kortene på siden
    r = subprocess.run(["xelatex", "-interaction=nonstopmode", "kort.tex"], cwd=tmp, capture_output=True, text=True)
if r.returncode != 0 or not os.path.exists(os.path.join(tmp, "kort.pdf")):
    print(r.stdout[-3000:]); sys.exit(f"Fejl – se {tmp}/kort.log")
shutil.copy(os.path.join(tmp, "kort.pdf"), OUTPDF)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pdf"))
from printsikker import printsikker
printsikker(OUTPDF)  # tekst -> kurver, så print ikke taber tegn
print("Skrevet:", OUTPDF)
