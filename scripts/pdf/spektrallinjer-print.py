# Print-PDF af spektrallinjer: Python-bokse væk, skrivehøjde i tomme skemarækker, kører md2pdf.
# Kør fra crsite-roden:  python3 scripts/pdf/spektrallinjer-print.py
import re, os, subprocess
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
s = open(os.path.join(ROOT, "content/docs/fysik/B-Eksp/spektrallinjer.md"), encoding="utf-8").read()
s = re.sub(r"<details>\s*<summary><strong>Python:.*?</details>\n*", "", s, flags=re.S)
s = s.replace('<div style="clear:both"></div>\n', '')
s = s.replace("## Metode\n\n### Goniometer", "## Metode: goniometeret")
# PDF: de to goniometertegninger efter afsnittet "Nogle af vores ...", så de ikke klemmes af fotoet (wrapfigure)
m = re.search(r'(<img src="/img/spektrallinjer/goniometer-oppefra.svg"[^\n]*)\n\n(\*\*Nogle af vores[^\n]*)\n', s)
if m: s = s.replace(m.group(0), m.group(2) + "\n\n" + m.group(1) + "\n")
# PDF: smal Opgave-kolonne i oversigtstabellen (pandoc bruger antal bindestreger som kolonnebredde)
s = re.sub(r"(\| *Opgave *\| *Indhold *\|[^\n]*\n)\|[-|: ]+\|", lambda m: m.group(1) + "|----|--------------------|----------------------|", s, count=1)
a, b = s.split("## Opgave 1", 1)
R = "`\\rule{0pt}{7mm}`{=latex}"
def skriverum(m):
    celler = m.group(0).strip().strip("|").split("|")
    tomme = all(c.strip() in ("", r"$\quad$") for c in celler[1:])
    if not tomme or "rule{" in celler[0]: return m.group(0)
    celler[0] = " " + celler[0].strip() + " " + R + " "
    return "|" + "|".join(celler) + "|"
b = re.sub(r"^\|.*\|\s*$", skriverum, b, flags=re.M)
p = os.path.expanduser("~/spektral-print.md")
open(p, "w", encoding="utf-8").write(a + "## Opgave 1" + b)
subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "md2pdf.py"), p])
