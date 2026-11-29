"""crsite-side (.md) -> PDF med blå bjælke, som de andre PDF'er.
Kør fra crsite-roden:
    python3 scripts/pdf/md2pdf.py content/docs/mat/integration-i-fysik.md
Undertitlen i bjælken tages fra linjen '**Niveau: ...** · **Emne: ...**' (eller angiv selv: --sub "tekst").
PDF-navnet tages fra 'pdf:' i front matter (ellers static/pdfs/<filnavn>.pdf)."""
import os, re, sys, subprocess, tempfile, argparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ap = argparse.ArgumentParser(); ap.add_argument("md"); ap.add_argument("--sub", default=None)
a = ap.parse_args()
src = open(a.md, encoding="utf-8").read()

fm = re.match(r"^---\n(.*?)\n---\n", src, re.S)
front, body = (fm.group(1), src[fm.end():]) if fm else ("", src)
title = (re.search(r'^title:\s*"?(.*?)"?\s*$', front, re.M) or [None, "Uden titel"])[1]
pdfm = re.search(r'^pdf:\s*"?(.*?)"?\s*$', front, re.M)
out = os.path.join(ROOT, "static", pdfm.group(1) if pdfm else f"pdfs/{os.path.splitext(os.path.basename(a.md))[0]}.pdf")

# Mangler 'pdf:' i front matter? Så skriv den ind i .md-filen, så siden får den blå PDF-bjælke på hjemmesiden
if fm and not pdfm:
    rel = os.path.relpath(out, os.path.join(ROOT, "static")).replace(os.sep, "/")
    ny_front = front.rstrip("\n") + f'\npdf: "{rel}"\npdf_ny_fane: true'
    open(a.md, "w", encoding="utf-8").write(f"---\n{ny_front}\n---\n" + src[fm.end():])
    print(f"Tilføjede 'pdf: \"{rel}\"' og 'pdf_ny_fane: true' til {a.md}")

# Undertitel fra Niveau/Emne-linjen (fjernes fra brødteksten)
sub = a.sub
m = re.search(r"^\*\*Niveau:.*$", body, re.M)
if m:
    if sub is None:
        sub = re.sub(r"\*\*", "", m.group(0)).replace(" · ", r" \quad ")
    body = body[:m.start()] + body[m.end():]
sub = sub or ""

# Græske bogstaver i titel/undertitel: bjælkens sans-serif-skrift har dem ikke -> brug matematik
GRAESK = {"α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "Δ": "Delta", "ε": "varepsilon",
          "θ": "theta", "λ": "lambda", "μ": "mu", "ν": "nu", "π": "pi", "ρ": "rho", "σ": "sigma",
          "τ": "tau", "φ": "varphi", "ω": "omega", "Ω": "Omega"}
for g, navn in GRAESK.items():
    sub = sub.replace(g, "\\ensuremath{\\" + navn + "}")
    title = title.replace(g, "$\\\\" + navn + "$")   # i YAML-strengen bliver \\\\ til \\

# Hugo -> pandoc: shortcodes væk, relref-links til tekst, blanke linjer før overskrifter/lister
body = re.sub(r"\[([^\]]+)\]\(\{\{<\s*relref[^>]*>\}\}\)", r"\1", body)
# Interaktive gaskamre bliver til almindelige billeder i PDF'en; overskrift, formler og figur holdes på samme side
BREDDE_GASKAMMER = {"hi": "62%"}
body = re.sub(r"^(## [^\n]*\n(?:(?!#)[^\n]*\n)*?\{\{<\s*gaskammer)", lambda m: "\\needspace{0.85\\textheight}\n\n" + m.group(1), body, flags=re.M)
body = re.sub(r'\{\{<\s*gaskammer\s+"(\w+)"\s*>\}\}',
              lambda m: f"![](/img/gasligevaegte/{m.group(1)}.svg){{width={BREDDE_GASKAMMER.get(m.group(1), '100%')}}}", body)
# Simuleringer kan ikke printes: har static/img/sim/<navn>.svg en figur, bruges den i stedet
def sim_figur(m):
    return f"![](/img/sim/{m.group(1)}.svg){{width=95%}}" if os.path.exists(os.path.join(ROOT, "static", "img", "sim", m.group(1) + ".svg")) else ""
body = re.sub(r"\{\{<\s*sim\s+([\w-]+)\.html[^>]*>\}\}", sim_figur, body)
# Andre shortcodes: findes static/img/shortcodes/<navn>.svg, bruges den som billede (+ evt. <navn>.md med tekst under)
def shortcode_figur(m):
    base = os.path.join(ROOT, "static", "img", "shortcodes", m.group(1))
    ud = ""
    if os.path.exists(base + ".svg"): ud += f"![](/img/shortcodes/{m.group(1)}.svg){{width=100%}}\n\n"
    if os.path.exists(base + ".md"): ud += open(base + ".md", encoding="utf-8").read()
    return ud
body = re.sub(r"\{\{<\s*([\w-]+)\s*>\}\}", shortcode_figur, body)
body = re.sub(r"\{\{[<%].*?[>%]\}\}", "", body)
# <div style="font-size:1.5em"> (stor formel på nettet) -> \Large / \large i PDF'en
def stor_skrift(m):
    em = float(m.group(1))
    str_ = "\\Large" if em >= 1.4 else "\\large"
    return f"\n```{{=latex}}\n\\begingroup{str_}\n```\n{m.group(2)}\n```{{=latex}}\n\\endgroup\n```\n"
body = re.sub(r'<div style="font-size:\s*([\d.]+)em">(.*?)</div>', stor_skrift, body, flags=re.S)
# <details>: overskriften (summary) bliver fed tekst. Løsninger og facit sættes på hovedet med paahovedet.lua
def details(m):
    s = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    indhold = m.group(2).strip("\n")
    if re.search(r"løsning|facit", s, re.I):
        return f"\n**{s}** *(står på hovedet – vend papiret)*\n\n::: paahovedet\n{indhold}\n:::\n"
    return f"\n**{s}**\n\n{indhold}\n"
body = re.sub(r"<details>\s*<summary>(.*?)</summary>(.*?)</details>", details, body, flags=re.S)
tmp = tempfile.mkdtemp()
def billede(m):
    """/img/x.svg -> PDF (LaTeX kan ikke læse SVG). Bruger x.pdf hvis den findes, ellers rsvg-convert eller cairosvg."""
    alt, sti = m.group(1), os.path.join(ROOT, "static", m.group(2).lstrip("/"))
    if sti.endswith(".svg"):
        pdf = sti[:-4] + ".pdf"
        if not os.path.exists(pdf):
            pdf = os.path.join(tmp, os.path.basename(sti)[:-4] + ".pdf")
            if subprocess.run(["which", "rsvg-convert"], capture_output=True).returncode == 0:
                subprocess.run(["rsvg-convert", "-f", "pdf", "-o", pdf, sti], check=True)
            else:
                import cairosvg  # pip install cairosvg
                cairosvg.svg2pdf(url=sti, write_to=pdf)
        sti = pdf
    return f"![{alt}]({sti})"
# <img src="/img/..." alt="..." width="70%"> -> markdown-billede (pandoc smider rå HTML væk i PDF)
def img_tag(m):
    t = m.group(0)
    src = re.search(r'src="([^"]+)"', t); alt = re.search(r'alt="([^"]*)"', t); w = re.search(r'width="([^"]+)"', t)
    if not src: return t
    bredde = "{width=" + w.group(1) + "}" if w else ""
    return f"![]({src.group(1)}){bredde}"
# <figure style="float:right; width:36%"> (billede med tekst omkring på nettet) -> wrapfigure i PDF'en
def flyd_figur(m):
    t = m.group(0)
    src = re.search(r'src="([^"]+)"', t)
    if not src: return t
    w = re.search(r'width:\s*([\d.]+)%', t)
    bredde = min(float(w.group(1)) if w else 35, 45) / 100 * 0.9   # lidt smallere på papir
    sti = os.path.join(ROOT, "static", src.group(1).lstrip("/"))
    cap = re.search(r"<figcaption[^>]*>(.*?)</figcaption>", t, re.S)
    cap = re.sub(r"<[^>]+>", "", cap.group(1)).strip() if cap else ""
    for a_, b_ in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_")]:
        cap = cap.replace(a_, b_)
    if not os.path.exists(sti):
        print(f"ADVARSEL: {sti} findes ikke - billedet springes over i PDF'en", file=sys.stderr)
        return ""
    ud = (f"\n```{{=latex}}\n\\begin{{wrapfigure}}{{r}}{{{bredde+0.02:.3f}\\textwidth}}\n\\vspace{{-1.2\\baselineskip}}\\centering\n"
          f"\\includegraphics[width={bredde:.3f}\\textwidth]{{{sti}}}\n")
    if cap: ud += f"\\par\\vspace{{2pt}}{{\\scriptsize\\color{{gray}}{cap}\\par}}\n"
    ud += "\\vspace{-0.6\\baselineskip}\n\\end{wrapfigure}\n```\n"
    return ud
body = re.sub(r"<figure\b[^>]*float:\s*right[^>]*>.*?</figure>", flyd_figur, body, flags=re.S)
body = re.sub(r"<img\b[^>]*>", img_tag, body)
body = re.sub(r"!\[([^\]]*)\]\((/img/[^)\s]+)\)", billede, body)
lines, fixed = body.splitlines(), []
islist = lambda l: re.match(r"\s*([-*]|\d+\.)\s", l)
infence = False
for l in lines:
    if l.startswith("```"): infence = not infence
    # Vandrette streger (---, ***, ___) mellem afsnit droppes i PDF'en (de bliver på hjemmesiden)
    if not infence and re.match(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$", l): continue
    if not infence and fixed and fixed[-1].strip():
        if l.startswith("#") or (islist(l) and not islist(fixed[-1])): fixed.append("")
    fixed.append(l)
    if not infence and l.startswith("#"): fixed.append("")
body = "\n".join(fixed)
# Unicode-sænket skrift (CO₂) -> pandoc-subscript
for k, v in {"₀":"0","₁":"1","₂":"2","₃":"3","₄":"4","₅":"5","₆":"6","₇":"7","₈":"8","₉":"9"}.items():
    body = body.replace(k, "~" + v + "~")
body = body.replace("~~", "")

# mhchem: brug pakken hvis TeX har den; ellers advar og lav simple \ce{} om til \mathrm med subscripts
har_mhchem = subprocess.run(["kpsewhich", "mhchem.sty"], capture_output=True, text=True).stdout.strip() != ""
if not har_mhchem and r"\ce{" in body:
    # Stop hellere end at lave en PDF, hvor +, −, ladninger, pile og parenteser forsvinder
    sys.exit("FEJL: Siden bruger \\ce{}, men mhchem.sty mangler i din TeX.\n"
             "      Installér med:  sudo tlmgr install mhchem   og kør igen.")
    print("", file=sys.stderr)
    def ce2mathrm(m):
        f = re.sub(r"(?<=[A-Za-z)\]])(\d+)", r"_{\1}", m.group(1))
        return r"\mathrm{" + f + "}"
    body = re.sub(r"\\ce\{([^{}]*)\}", ce2mathrm, body)

header = r"""\usepackage{xcolor}\definecolor{barblue}{HTML}{3498DB}\definecolor{headblue}{HTML}{2471A3}
MHCHEM\usepackage{rotating}\usepackage{needspace}\usepackage{tikz}\usepackage{titlesec}\usepackage{float}\usepackage{booktabs}\usepackage{wrapfig}
\titleformat*{\section}{\Large\bfseries\sffamily\color{headblue}}
\titleformat*{\subsection}{\large\bfseries\sffamily\color{headblue}}
\titleformat*{\subsubsection}{\normalsize\bfseries\sffamily\color{headblue}}
\AtBeginDocument{\hypersetup{colorlinks=true,urlcolor=headblue,linkcolor=headblue}}% nyere pandoc indlæser hyperref efter -H
\makeatletter\renewcommand{\maketitle}{%
\begin{tikzpicture}[remember picture,overlay]
\fill[barblue] (current page.north west) rectangle ([yshift=-24mm]current page.north east);
\node[anchor=north west,text=white,font=\sffamily\bfseries\LARGE] at ([xshift=12mm,yshift=-5mm]current page.north west) {\@title};
\node[anchor=north west,text=white,font=\sffamily\small] at ([xshift=12mm,yshift=-15mm]current page.north west) {SUBTITLE};
\end{tikzpicture}\vspace*{8mm}}\makeatother
""".replace("SUBTITLE", sub).replace("MHCHEM", r"\usepackage[version=4]{mhchem}" if har_mhchem else r"\providecommand{\ce}[1]{\mathrm{#1}}")

# Overskrifter må ikke stå alene nederst på en side
body = re.sub(r"^(#{2,4} )", lambda m: "\\needspace{8\\baselineskip}\n\n" + m.group(1), body, flags=re.M)
open(os.path.join(tmp, "h.tex"), "w").write(header)
open(os.path.join(tmp, "in.md"), "w").write(f'---\ntitle: "{title}"\n---\n' + body)
r = subprocess.run(["pandoc", "in.md", "-f", "markdown-auto_identifiers", "-o", out, "--pdf-engine=xelatex",
                    "-H", "h.tex", "--lua-filter", os.path.join(os.path.dirname(os.path.abspath(__file__)), "paahovedet.lua"), "-V", "lang=da", "-V", "fontsize=11pt",
                    "-V", "geometry:top=30mm,bottom=22mm,left=22mm,right=22mm", "-V", "papersize=a4"], cwd=tmp, capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from printsikker import printsikker
printsikker(out)  # tekst -> kurver, så print ikke taber tegn
print("Skrevet:", out)
