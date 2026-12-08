"""Præsentation (.odp): Litteratursøgning til SRP i fysik og kemi.
Layout og typografi fra KE-organisk-kemi-navngivning-reaktioner.odp (skabelon); hjælpefunktioner
kopieret fra crsite/scripts/fordampningsvarme/byg_praesentation.py.

Kør:  python3 byg_praesentation.py <skabelon.odp> <ud.odp>
"""
import os, re, sys, zipfile, hashlib, struct
from xml.sax.saxutils import escape

HER = os.path.dirname(os.path.abspath(__file__))
skabelon, ud = sys.argv[1], sys.argv[2]

SORT, NY, BLAA, GRAA = "#222222", "#c2410c", "#1d4ed8", "#6b7280"
DPI, FS = 200, 30          # alle formler i samme skala -> samme skriftstørrelse på slides
CM_PR_PX = 2.54 / DPI      # 1 px = 2.54/DPI cm ved 100 %
SKALA = 0.5                # formler vises i halv størrelse -> FS 30 bliver ca. 15 pt... justeres herunder
SKALA = 1.0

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


CRSITE = "christophridder.github.io/docs/srp/"

def punkter(liste):
    """liste af str (punkt) eller ("sub", str) for et mindre underpunkt"""
    ud = ""
    for x in liste:
        if isinstance(x, tuple):
            ud += p("   – " + x[1], "T7", "T6")
        else:
            ud += p("• " + x)
    return ud

def std(titel, venstre, note, hoejre=None, sp=None, svar=None):
    """Standardslide: punkter til venstre; evt. højre kolonne; evt. klik-spørgsmål (grøn) + klik-svar."""
    ind = overskrift(titel)
    bred = 25.6 if hoejre is None and sp is None else 15.4
    ind += tekstboks(1.2, 2.6, bred, 12.6, punkter(venstre))
    trin = []
    if hoejre is not None:
        ind += tekstboks(17.2, 2.6, 10.0, 12.6, hoejre)
    if sp is not None:
        q = nid(); ind += tekstboks(17.2, 2.8, 10.0, 3.6, p(sp, "T7", "T6"), "gr5", "P6", q); trin.append([q])
        if svar is not None:
            a = nid(); ind += tekstboks(17.2, 6.8, 10.0, 7.8, p(svar, "T7", "T6"), "gr5", "P6", a); trin.append([a])
    side(ind, note, trin or None)

# 1 titel
side(tekstboks(2, 3.6, 24, 3.6, '<text:p text:style-name="P1"><text:span text:style-name="T1">Litteratursøgning til SRP</text:span></text:p>')
     + tekstboks(2, 8.4, 24, 2.4, '<text:p text:style-name="P1"><text:span text:style-name="T2">Find, vurdér og henvis til kilder i fysik og kemi</text:span></text:p>'
                 f'<text:p text:style-name="P1"><text:span text:style-name="T2">Se også {CRSITE}</text:span></text:p>'),
     "Oplæg om litteratursøgning. Videoerne om opgaveskrivning, kildehenvisninger og fodnoter ligger på crsite under SRP > Akademisk opgave.", titel=True)

# 2 søgeprocessen
std("Søgeprocessen i 6 trin",
    ["**1.** Start med emnet og et **foreløbigt** spørgsmål",
     "**2.** Lav en liste med **søgeord** på dansk og engelsk",
     "**3.** Søg **bredt** først: leksikon, Faktalink, lærebøger",
     "**4.** Søg **smalt** bagefter: bøger, artikler, videnskabelige kilder",
     "**5.** **Vurdér** hver kilde (kildekritik)",
     "**6.** **Notér kilden med det samme** (forfatter, år, titel, link, dato)",
     ("sub", "Søgningen ændrer ofte problemformuleringen, og det er helt i orden")],
    "Pointe: søgning er en løkke, ikke en lige linje. Video om den videnskabelige basismodel og problemformulering ligger på crsite (SRP > Akademisk opgave).")

# 3 søgeord og teknik
std("Søgeord og søgeteknik",
    ["Find **synonymer** og **engelske** fagord",
     ("sub", "solcelle · solar cell · photovoltaic"),
     ("sub", "katalysator · catalyst · enzyme kinetics"),
     "**AND** / **OR** / **NOT** kombinerer søgeord",
     "**\"citationstegn\"** søger på en hel frase",
     "**Trunkering** med * : radioaktiv* finder radioaktivitet, radioaktive …",
     "Brug **filtre**: år, sprog, materialetype",
     "Lærebogens **stikordsregister** er også en søgemaskine"],
    "Lad eleverne lave en søgeordsliste til deres eget emne. Mange databaser bruger AND/OR/NOT og *, også bibliotek.dk (avanceret søgning).",
    sp="**Prøv:** Skriv 5 søgeord til dit emne, mindst 2 på engelsk.",
    svar="**Eksempel, emne: lyn**  lyn · lightning · atmospheric electricity · \"elektrisk udladning\" · plasma*")

# 4 biblioteket
std("Brug biblioteket",
    ["**Skolebiblioteket:** spørg bibliotekaren, de er eksperter i søgning",
     "**Folkebiblioteket:** bliv låner (gratis)",
     ("sub", "over 18 år: opret dig hjemmefra med MitID"),
     ("sub", "ellers: mød op på biblioteket"),
     "Med **bibliotekslogin** får du adgang til betalte databaser hjemmefra",
     "Biblioteket hjælper også med **opgavesøgning** og litteraturliste",
     "**Bestil i god tid**: fjernlån kan tage 1-2 uger"],
    "Tjek hvilke databaser skolen selv har licens til (fx via Lectio/skolens bibliotek). Adgang hjemmefra til folkebibliotekets databaser kræver typisk at man er låner i kommunen.")

# 5 bibliotek.dk
std("bibliotek.dk",
    ["Søger i **alle danske biblioteker** på én gang",
     "**Bestil** bogen hjem til dit eget bibliotek",
     "**Avanceret søgning:** AND/OR/NOT, filtre for type, sprog og år",
     "Log ind med dit **bibliotekslogin**",
     ("sub", "så kan du også bruge dit biblioteks digitale abonnementer"),
     "Find også **artikler** fra tidsskrifter, ikke kun bøger"],
    "bibliotek.dk drives af DBC. Bøger kan bestilles fra andre biblioteker og hentes på eget bibliotek. Vis evt. live: søg på eget SRP-emne.",
    sp="**Live-demo:** Søg på \"kvantemekanik\" og bestil en bog til dit bibliotek.")

# 6 databaser via biblioteket
std("Databaser via biblioteket",
    ["**Infomedia:** danske avis- og tidsskriftsartikler",
     ("sub", "godt til samfundsvinklen: debat, aktuelle sager"),
     "**Faktalink:** baggrundsartikler med litteraturliste",
     ("sub", "virker også med UNI-login"),
     "**eReolen:** e-bøger og lydbøger (gratis med bibliotekslogin)",
     "**Mediestream:** gamle aviser (fx historiske opdagelser)",
     "**PressReader:** udenlandske aviser"],
    "Kilde til listen: folkebibliotekernes vejledninger (fx Slagelse Bibliotekerne, 'Skal du skrive opgave?'). Hvad man har adgang til afhænger af kommune og skole: tjek lokalt.")

# 7 gratis opslag
std("Gratis og troværdigt at starte med",
    ["**lex.dk:** Danmarks Nationalleksikon, skrevet af fagfolk",
     "**videnskab.dk:** forskning formidlet på dansk",
     "**Danmarks Statistik (dst.dk):** data og tabeller",
     "**Wikipedia:** godt **springbræt**, men ikke en kilde",
     ("sub", "brug kildelisten nederst på siden"),
     "**Universiteternes SRP-sider:** forsøg og baggrund",
     ("sub", "se Idébank SRP med fysik og kemi på crsite")],
    "Idébanken på crsite har links til AU, AAU, SDU, KU, DTU og RUC's SRP-forløb.")

# 8 fysik og kemi
std("Særligt for fysik og kemi",
    ["**Databog fysik kemi** og jeres **grundbøger**",
     "**PubChem** og **NIST Chemistry WebBook:** stofdata",
     "**Google Scholar:** videnskabelige artikler",
     "**arXiv:** fysik-artikler før peer review",
     ("sub", "pas på: ikke fagfællebedømt endnu"),
     "**Ingeniøren**, **Aktuel Naturvidenskab**, **KVANT**",
     "**NASA**, **ESA**, **CERN:** data og billeder"],
    "Tabelværdier skal også have en kildehenvisning (fx Databog fysik kemi, eller NIST med tilgået dato).",
    sp="**Spørgsmål:** Hvilken kilde vil du bruge til smeltepunktet for ethanol?",
    svar="**Databog** eller **PubChem/NIST**, ikke en tilfældig hjemmeside. Skriv kilden ved tabellen.")

# 9 Google Scholar
std("Google Scholar: tips",
    ["Søg på **engelsk**: der er langt flere artikler",
     "Kig efter **review**-artikler: de giver overblik",
     "**[PDF]** i højre side: gratis fuldtekst",
     "**\"Cited by\"**: hvem har brugt artiklen siden?",
     "**Sneboldmetoden:** brug referencelisten i en god kilde",
     "Læs **abstract** og **konklusion** først",
     ("sub", "du behøver ikke forstå alt, men det du bruger")],
    "Gymnasieelever kan sjældent læse hele videnskabelige artikler. Pointen er at kunne citere en enkelt figur, et resultat eller en konstant og forstå konteksten.")

# 10 AI
std("AI som søgehjælp",
    ["AI kan hjælpe med **søgeord**, overblik og forklaringer",
     "AI kan **opfinde kilder**, der ikke findes",
     ("sub", "tjek altid at artiklen/bogen findes, og læs den selv"),
     "En AI-chat er **ikke en kilde** i sig selv",
     "Følg **skolens regler** for brug af AI i SRP",
     "Skriv i metodeafsnittet **hvordan** du har brugt AI"],
    "Tilpas efter skolens gældende regler for generativ AI. Kort demo: bed en AI om 3 kilder til emnet og tjek dem i Google Scholar.",
    sp="**Test:** Bed en AI om 3 kilder til dit emne. Findes de alle?")

# 11 kildekritik
std("Kildekritik",
    ["**Hvem** er afsender? Fagperson, firma, interesseorganisation?",
     "**Hvornår?** Er den aktuel nok?",
     "**Hvorfor?** Informere, sælge, overbevise?",
     "**Hvordan?** Data, metode, referencer?",
     "Er den **fagfællebedømt** (peer reviewed)?",
     "**Primær** (forsøg, data) · **sekundær** (lærebog) · **tertiær** (leksikon)"],
    "Rangeringsøvelse: lærebog, videnskabelig artikel, Wikipedia, firmaets reklameside, avisartikel. Der er ikke ét rigtigt svar: det afhænger af hvad kilden skal bruges til.",
    sp="**Rangér:** lærebog · Wikipedia · videnskabelig artikel · firmahjemmeside · avisartikel",
    svar="Det afhænger af **brugen**: fakta og teori → lærebog/artikel. Debat og holdninger → avis. Firmaets egen side kan være god kilde til **firmaets holdning**.")

# 12 kildehenvisning
std("Kildehenvisning og litteraturliste",
    ["Brug **én** stil hele vejen, fx **APA 7**",
     "Henvisning i teksten: (Forfatter, år)",
     "Litteraturliste til sidst, i **alfabetisk** rækkefølge",
     "Hjemmesider: husk **tilgået dato**",
     "Figurer, tabeller og data skal også have kilde",
     "Brug Words **Referencer** eller **Zotero**",
     ("sub", "video om litteraturliste og fodnoter: crsite > SRP > Akademisk opgave")],
    "Følg skolens retningslinjer for henvisningsstil, hvis der er en fælles standard.",
    hoejre=p("**Eksempler (APA 7)**") + p(" ")
           + p("Bog:", "T7", "T6") + p("Efternavn, F. (år). Titel. Forlag.", "T6", "T6") + p(" ")
           + p("Artikel:", "T7", "T6") + p("Efternavn, F. (år). Titel. Tidsskrift, bind(nr), sider.", "T6", "T6") + p(" ")
           + p("Hjemmeside:", "T7", "T6") + p("Afsender. (år). Titel. Tilgået dato, fra URL", "T6", "T6"))

# 13 øvelse
std("Øvelse: 20 minutter",
    ["Find til **dit** SRP-emne:",
     ("sub", "1 bog via **bibliotek.dk**"),
     ("sub", "1 artikel fra **Infomedia** eller **videnskab.dk**"),
     ("sub", "1 videnskabelig kilde via **Google Scholar**"),
     ("sub", "1 tabelværdi eller datasæt med kilde"),
     "Skriv kort: **hvorfor** er kilden troværdig?",
     "Sæt alle 4 ind i litteraturlisten i **APA**"],
    "Kan bruges som afslutning på oplægget. Bibliotekaren kan evt. inviteres med.")

# 14 opsummering
std("Husk",
    ["Søg **bredt → smalt**, på dansk **og** engelsk",
     "**Bibliotekaren** og **bibliotek.dk** er gratis hjælp",
     "Vurdér **hver** kilde",
     "Notér kilden **med det samme**",
     "AI er hjælp, **ikke kilde**",
     f"Mere på **{CRSITE}**"],
    "Afrunding.")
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
