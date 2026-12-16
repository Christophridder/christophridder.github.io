"""Laver data/quiz/swahili-negation.yaml ud fra saetninger.py (ta / li / na).
Kør fra crsite-roden:
    python3 scripts/quizkort/lav_negation.py
    python3 scripts/quizkort/build_pdf.py swahili-negation
Ret sætningerne i scripts/quizkort/saetninger.py: én linje = subjekt|verbum|resten
(u = du, Wewe = du med wewe foran; flertal: Watoto, Vijana, Wazee eller to navne med "na")."""
import os, sys, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import saetninger as S
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def sp(c, t): return f'<span style="color:#{c};font-weight:600">{t}</span>'
SUBJ = lambda t: sp("2747d6", t); TID = lambda t: sp("d62f2f", t); KU = lambda t: sp("2f8a2f", t)
NEG = lambda t: sp("a04000", t); LOC = lambda t: sp("9b2fd6", t)
STEDER = {"sokoni", "nyumbani", "shuleni", "kanisani", "mjini", "dukani", "kijijini", "kazini"}
MONO = {"la", "nywa", "ja", "wa"}
FLERTAL = {"Watoto", "Vijana", "Wazee"}

def rest_html(r):
    return " ".join(w[:-2] + LOC("ni") if w in STEDER else w for w in r.split())

def stamme(v):  # verbet efter tiden i bekræftende form
    if v == "enda": return "enda"
    return KU("ku") + v if v in MONO else v

def ja(p, t, v, stort=False):
    p2 = p.capitalize() if stort else p
    return SUBJ(p2) + TID(t) + stamme(v)

def nej(p, t, v):
    pre = {"ni": "si", "a": "ha", "wa": "hawa"}[p]
    if t == "ta": return NEG(pre) + TID("ta") + stamme(v)
    if t == "li": return NEG(pre) + TID("ku") + v
    return NEG(pre) + (v[:-1] + "i" if v.endswith("a") else v)   # nutid: na væk, -a -> -i

def kort(linje, t):
    subj, v, rest = linje.split("|")
    if v == "wa" and t == "na":
        raise ValueError("kuwa i nutid bruges ikke her: " + linje)
    if subj in ("u", "Wewe"):
        sp_p, sv_p = "u", "ni"
    elif subj in FLERTAL or " na " in subj:
        sp_p = sv_p = "wa"
    else:
        sp_p = sv_p = "a"
    r = rest_html(rest)
    if subj == "u":
        spm = ja(sp_p, t, v, stort=True)
    else:
        spm = subj + " " + ja(sp_p, t, v)
    spm += (" " + r if r else "") + "?"
    svar = ("Ndiyo, " + ja(sv_p, t, v) + (" " + r if r else "") + ". · Hapana, "
            + nej(sv_p, t, v) + (" " + r if r else "") + ".")
    return spm, svar

HEAD = """# Q&B – Swahili: nægtelser. Print: kun spørgsmålet (farvet). Web: begge modelsvar.
# Laves af scripts/quizkort/lav_negation.py ud fra scripts/quizkort/saetninger.py – ret sætningerne dér.
# Print-PDF: python3 scripts/quizkort/build_pdf.py swahili-negation
"""
data = {"titel": "Q&B – Swahili: nægtelser (ndiyo / hapana)", "print_uden_svar": True, "print_centreret": True,
        "print_kolonner": 3, "print_raekker": 9,
        "print_skrift_trin": [[18, r"\Huge"], [44, r"\huge"], [99, r"\LARGE"]], "kun_hint": False,
        "typer": {"ta": {"label": "Fremtid -ta-", "farve": "C0392B", "baggrund": "FBE3D6"},
                  "li": {"label": "Fortid -li-", "farve": "2471A3", "baggrund": "DCEBF7"},
                  "na": {"label": "Nutid -na-", "farve": "1E8449", "baggrund": "E2F0DC"}},
        "kort": []}
nr = 0
for t, tekst in [("ta", S.TA), ("li", S.LI), ("na", S.NA)]:
    for l in tekst.strip().splitlines():
        if not l.strip(): continue
        nr += 1
        spm, svar = kort(l.strip(), t)
        data["kort"].append({"nr": nr, "type": t, "spm": spm, "svar": svar})
UD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "data", "quiz", "swahili-negation.yaml")
open(UD, "w", encoding="utf-8").write(HEAD + yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=1000))
print(nr, "kort")
