"""Gloseliste (cheatsheet på 1 A4) ud fra data/gloser/<navn>.yaml.
Kør fra crsite-roden:
    python3 scripts/gloser/build_gloser.py swahili-1
Laver static/pdfs/gloser-<navn>.pdf (xelatex) og content/docs/swahili/gloser/<navn>-gloser.md.

Markering i YAML (samme som swahili-siderne):
    ^ni^ = hvem (blå)   ~na~ = tid (rød)   _ku_ = infinitiv (grøn)
    |ni| = sted (lilla) +ku+ = objekt (orange)   §ha§ = ikke (lilla)   **po** = fed
Et ord:  [swahili, dansk]  ·  navneord: [swahili, dansk, klasse]
         sted-form på ekstra linje: [swahili, dansk, klasse, stedform, dansk]
"""
import os, re, sys, subprocess, tempfile, shutil
import yaml

navn = sys.argv[1] if len(sys.argv) > 1 else "swahili-1"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
data = yaml.safe_load(open(os.path.join(ROOT, "data", "gloser", f"{navn}.yaml"), encoding="utf-8"))
OUTPDF = os.path.join(ROOT, "static", "pdfs", f"gloser-{navn}.pdf")
OUTMD = os.path.join(ROOT, "content", "docs", "swahili", "gloser", f"{navn}-gloser.md")
nr = re.search(r"(\d+)", navn).group(1)

FARVER = {"subj": "2747D6", "tense": "D62F2F", "ku": "2F8A2F", "loc": "9B2FD6", "obj": "C9772B", "neg": "8E44AD"}
MARK = [(r"\^([^^]+)\^", "subj"), (r"~([^~]+)~", "tense"), (r"_([^_]+)_", "ku"),
        (r"\|([^|]+)\|", "loc"), (r"\+([^+]+)\+", "obj"), (r"§([^§]+)§", "neg")]


def esc(s):
    return (s.replace("\\", r"\textbackslash{}").replace("&", r"\&").replace("%", r"\%")
             .replace("#", r"\#").replace("$", r"\$"))


def tex(s):
    s = esc(str(s)).replace(" + ", "\x00")
    for a, b in [("→", r"$\to$"), ("⚠️", r"\textbf{(!)}"), ("−", r"$-$"), ("≈", r"$\approx$"), ("↔", r"$\leftrightarrow$")]:
        s = s.replace(a, b)
    s = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", s)
    for rx, k in MARK:
        s = re.sub(rx, rf"\\textcolor{{{k}}}{{\\textbf{{\1}}}}", s)
    return s.replace("\x00", " + ")


def html(s):
    s = str(s).replace("&", "&amp;").replace("<", "&lt;").replace(" + ", "\x00")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    for rx, k in MARK:
        s = re.sub(rx, rf'<span style="color:#{FARVER[k]};font-weight:700">\1</span>', s)
    return s.replace("\x00", " + ")


def plain(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", str(s))
    for rx, _ in MARK:
        s = re.sub(rx, r"\1", s)
    return s


# ---------- grammatikboks ----------
def boks_tex(typer):
    if data.get("boks"):
        rows = [tex(r) for r in data["boks"]]
        return (r"\begin{tcolorbox}[colback=black!3,colframe=black!20,boxrule=0.4pt,arc=1.5mm,left=2.5mm,right=2.5mm,top=1.5mm,bottom=1.5mm]"
                + data.get("boks_skrift", r"\small") + " " + r"\par\vspace{0.6mm}".join(rows) + r"\end{tcolorbox}")
    if "verbum" not in typer:
        return ""
    rows = [
        r"{\Large \textcolor{subj}{\textbf{Ni}}\textcolor{tense}{\textbf{na}}penda} \quad = \quad"
        r" \textcolor{subj}{\textbf{jeg}} + \textcolor{tense}{\textbf{nu}} + kan lide \quad $\Rightarrow$ \quad \emph{Jeg kan lide}",
        r"\textbf{Hvem:} \textcolor{subj}{\textbf{ni}} jeg \ \textperiodcentered\ \textcolor{subj}{\textbf{u}} du \ \textperiodcentered\ "
        r"\textcolor{subj}{\textbf{a}} han/hun \ \textperiodcentered\ \textcolor{subj}{\textbf{tu}} vi \ \textperiodcentered\ "
        r"\textcolor{subj}{\textbf{wa}} de \qquad \textbf{Hvornår:} \textcolor{tense}{\textbf{na}} = nu",
        r"\textbf{Verber står under} \textcolor{ku}{\textbf{ku}}: \textcolor{ku}{\textbf{ku}}penda $\to$ "
        r"\textcolor{subj}{\textbf{ni}}\textcolor{tense}{\textbf{na}}penda (ku falder væk). "
        r"Korte verber beholder ku: \textcolor{ku}{\textbf{ku}}la $\to$ \textcolor{subj}{\textbf{ni}}\textcolor{tense}{\textbf{na}}\textcolor{ku}{\textbf{ku}}la. "
        r"\textcolor{ku}{\textbf{kw}}enda $\to$ \textcolor{subj}{\textbf{ni}}\textcolor{tense}{\textbf{na}}enda.",
        r"\textbf{Sted:} shule (skole) $\to$ shule\textcolor{loc}{\textbf{ni}} (i skolen) \qquad"
        r" \textbf{At være:} Mimi \textbf{ni} Ole = Jeg \textbf{er} Ole",
    ]
    if "objekt" in typer:
        rows.append(r"\textbf{Objekt} står lige foran verbet: \textcolor{subj}{\textbf{Ni}}\textcolor{tense}{\textbf{na}}"
                    r"\textcolor{obj}{\textbf{ku}}penda = jeg elsker \textcolor{obj}{\textbf{dig}} \ \textperiodcentered\ "
                    r"\textcolor{obj}{\textbf{ni}} mig \ \textperiodcentered\ \textcolor{obj}{\textbf{ku}} dig \ \textperiodcentered\ "
                    r"\textcolor{obj}{\textbf{m}} ham/hende \ \textperiodcentered\ \textcolor{obj}{\textbf{wa}} dem")
    rows.append(r"\textbf{Klasse} i parentes = flertallets forstavelse: mtoto \kl{wa-} $\to$ watoto \ \textperiodcentered\ "
                r"mji \kl{mi-} $\to$ miji \ \textperiodcentered\ jina \kl{ma-} $\to$ majina \ \textperiodcentered\ "
                r"kitabu \kl{vi-} $\to$ vitabu \ \textperiodcentered\ ndizi \kl{n-} = ens i flertal \ \textperiodcentered\ ugali \kl{u-}")
    return (r"\begin{tcolorbox}[colback=black!3,colframe=black!20,boxrule=0.4pt,arc=1.5mm,left=2.5mm,right=2.5mm,top=1.5mm,bottom=1.5mm]"
            + r"\small " + r"\par\vspace{0.8mm}".join(rows) + r"\end{tcolorbox}")


def boks_md(typer):
    if data.get("boks"):
        return "\n".join("> " + html(r) + "  " for r in data["boks"]) + "\n"
    if "verbum" not in typer:
        return ""
    s = ["> **" + html("^Ni^~na~penda") + "** = " + html("^jeg^") + " + " + html("~nu~") + " + kan lide → *Jeg kan lide*",
         ">",
         "> - **Hvem:** " + " · ".join(html(f"^{a}^") + " " + b for a, b in
                                    [("ni", "jeg"), ("u", "du"), ("a", "han/hun"), ("tu", "vi"), ("wa", "de")])
         + " — **Hvornår:** " + html("~na~") + " = nu",
         "> - **Verber står under " + html("_ku_") + ":** " + html("_ku_penda → ^ni^~na~penda")
         + " (ku falder væk). Korte verber beholder ku: " + html("_ku_la → ^ni^~na~_ku_la") + ".",
         "> - **Sted:** shule (skole) → " + html("shule|ni|") + " (i skolen) — **At være:** Mimi **ni** Ole = Jeg **er** Ole"]
    if "objekt" in typer:
        s.append("> - **Objekt** står lige foran verbet: " + html("^Ni^~na~+ku+penda") + " = jeg elsker dig · "
                 + " · ".join(html(f"+{a}+") + " " + b for a, b in [("ni", "mig"), ("ku", "dig"), ("m", "ham/hende"), ("wa", "dem")]))
    s.append("> - **Klasse** i parentes = flertallets forstavelse: mtoto (wa-) → watoto · mji (mi-) → miji · "
             "jina (ma-) → majina · kitabu (vi-) → vitabu · ndizi (n-) ens i flertal · ugali (u-)")
    return "\n".join(s) + "\n"


typer = data.get("grammatik", "")
typer = [typer] if isinstance(typer, str) else list(typer or [])
if "objekt" in typer and "verbum" not in typer:
    typer.append("verbum")

# ---------- LaTeX ----------
L = [r"""\documentclass[a4paper]{article}
\usepackage[margin=9mm,top=8mm,bottom=8mm]{geometry}
\usepackage{fontspec}\setmainfont{TeX Gyre Heros}
\usepackage{xcolor,multicol,tcolorbox,needspace}
""" + "".join(rf"\definecolor{{{k}}}{{HTML}}{{{v}}}" for k, v in FARVER.items()) + r"""
\definecolor{bar}{HTML}{1F4E79}
\newcommand{\kl}[1]{{\footnotesize\color{black!50}(#1)}}
\newcommand{\sek}[1]{\par\goodbreak\vspace{1.6mm}{\color{bar}\small\bfseries\MakeUppercase{#1}}\par\nobreak\vspace{-0.6mm}\nobreak{\color{bar!40}\rule{\linewidth}{0.4pt}}\par\nobreak\vspace{0.3mm}\nobreak}
\newcommand{\gl}[2]{\par\noindent\parbox[t]{0.5\linewidth}{\raggedright #1\strut}\parbox[t]{0.5\linewidth}{\raggedright #2\strut}\par}
\newcommand{\eks}[2]{\par\noindent{\raggedright #1\par}\nobreak\noindent\hspace*{3mm}{\footnotesize\itshape\color{black!60}\raggedright #2\par}\vspace{0.6mm}}
\newcommand{\glx}[2]{\par\nobreak\noindent\hspace*{3mm}\makebox[\dimexpr0.5\linewidth-3mm][l]{\small$\hookrightarrow$\ #1}{\small #2}}
\setlength{\parindent}{0pt}\setlength{\columnsep}{6mm}\setlength{\columnseprule}{0.3pt}\def\columnseprulecolor{\color{black!15}}
\pagestyle{empty}
\begin{document}
\colorbox{bar}{\makebox[\dimexpr\linewidth-2\fboxsep][l]{\color{white}\Large\bfseries\ Gloser \textperiodcentered\ """ + tex(data["titel"]) + r"""}}
\par\vspace{1.5mm}
"""]
L.append(boks_tex(typer))
L.append(r"\vspace{0.5mm}\begin{multicols}{%d}" % data.get("kolonner", 3) + data.get("skrift", r"\normalsize"))
antal = 0
for sek in data["sektioner"]:
    L.append(rf"\sek{{{tex(sek['navn'])}}}")
    if sek.get("eksempler"):
        for o in sek["ord"]:
            L.append(rf"\eks{{{tex(o[0])}}}{{{tex(o[1])}}}")
        continue
    for o in sek["ord"]:
        sw, da = o[0], o[1]
        kl = rf"\ \kl{{{o[2]}}}" if len(o) > 2 and o[2] else ""
        L.append(rf"\gl{{{tex(sw)}{kl}}}{{{tex(da)}}}")
        if len(o) > 4:
            L.append(rf"\glx{{{tex(o[3])}}}{{{tex(o[4])}}}")
        L.append(r"\vspace{0.25mm}")
        antal += 1
L.append(r"\end{multicols}")
L.append(r"\vfill{\tiny\color{black!40}crsite \textperiodcentered\ Gloser " + tex(data["titel"]) + rf" \textperiodcentered\ {antal} ord}}")
L.append(r"\end{document}")

tmp = tempfile.mkdtemp()
open(os.path.join(tmp, "g.tex"), "w", encoding="utf-8").write("\n".join(L))
r = subprocess.run(["xelatex", "-interaction=nonstopmode", "g.tex"], cwd=tmp, capture_output=True, text=True)
if r.returncode or not os.path.exists(os.path.join(tmp, "g.pdf")):
    print(r.stdout[-3000:]); sys.exit(f"Fejl – se {tmp}/g.log")
sider = int(re.search(r"Output written on g\.pdf \((\d+) page", r.stdout).group(1))
os.makedirs(os.path.dirname(OUTPDF), exist_ok=True)
shutil.copy(os.path.join(tmp, "g.pdf"), OUTPDF)
try:
    sys.path.insert(0, os.path.join(ROOT, "scripts", "pdf"))
    from printsikker import printsikker
    printsikker(OUTPDF)
except ImportError:
    pass

# ---------- webside ----------
md = [f'---\ntitle: "Gloser {nr} – {plain(data["titel"]).split("–", 1)[-1].strip()}"\nweight: {nr}\n'
      f'pdf: "pdfs/gloser-{navn}.pdf"\npdf_ny_fane: true\n---\n',
      f"Gloserne fra **{plain(data['titel'])}** – {antal} ord. Print PDF'en (1 side A4) og brug den som cheatsheet.\n",
      boks_md(typer)]
for sek in data["sektioner"]:
    md.append(f"\n### {sek['navn']}\n\n| Swahili | Dansk |\n|---|---|")
    for o in sek["ord"]:
        if sek.get("eksempler"):
            md.append(f"| {html(o[0])} | *{html(o[1])}* |")
            continue
        kl = f" <small>({o[2]})</small>" if len(o) > 2 and o[2] else ""
        md.append(f"| {html(o[0])}{kl} | {html(o[1])} |")
        if len(o) > 4:
            md.append(f"| ↳ {html(o[3])} | {html(o[4])} |")
os.makedirs(os.path.dirname(OUTMD), exist_ok=True)
open(OUTMD, "w", encoding="utf-8").write("\n".join(md) + "\n")
print(f"Skrevet: {OUTPDF} ({sider} side{'r' if sider > 1 else ''}) og {OUTMD}")
if sider > 1:
    print("ADVARSEL: mere end 1 side – skær ned eller gør skriften mindre.")
