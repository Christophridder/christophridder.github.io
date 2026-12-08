---
title: "Elektriske felter"
weight: 7
bookCollapseSection: true
aliases:
  - /docs/fysik/emner-a/elektriske-og-magnetiske-felter/
  - /docs/fysik/emner-a/elektriske-og-magnetiske-felter/elektrisk-felt/
---

**Niveau: Fysik A** · **Emne: Elektriske felter** · **Demonstration: pladekondensator**,  **elektrisk felt i kar**

Forløbet starter med punktladninger og Coulombs lov. Derfra indføres det elektriske
felt, feltet om en kuglesymmetrisk ladning og det homogene felt. Undervejs udledes
spændingsforskellen som arbejde pr. ladning – og dermed den centrale sammenhæng
$E = U/d$, der binder feltet sammen med den $U$, du kender fra kredsløb. Til sidst ser vi
på, hvordan ladede partikler bevæger sig i et homogent felt.

## Punktladninger

**Elektrisk ladning** er en egenskab ved stof, ligesom masse. Den måles i **coulomb**, $[\text{C}]$.

- Der findes **positiv** og **negativ** ladning. Protoner er positive, elektroner er negative.
- Den mindste frie ladning er **elementarladningen** $e = 1{,}602 \cdot 10^{-19}\text{ C}$.
  En proton har ladningen $+e$, en elektron har $-e$.
- Ladning kan hverken skabes eller forsvinde. Når du gnider en ballon mod dit hår,
  flyttes der elektroner fra håret til ballonen. Ballonen bliver negativ, og håret positivt.
- $1\text{ C}$ er rigtig meget. En opladet ballon har typisk under $10^{-7}\text{ C}$.

En **punktladning** er en ladning, der er så lille i forhold til afstandene omkring den,
at vi kan regne, som om al ladningen sidder i ét punkt. En elektron, en atomkerne eller
en lille opladet kugle set på afstand er gode eksempler.

> **Kuglesymmetrisk ladning:** En ladning, der er jævnt fordelt over en kugle, virker
> udenfor kuglen præcis som en punktladning i kuglens centrum. Det er det samme som
> for tyngdekraften fra en planet.

To punktladninger påvirker hinanden med kræfter. Kræfterne virker langs linjen mellem
dem og er lige store og modsat rettede (Newtons 3. lov):

![Tre par punktladninger. To positive frastøder hinanden, to negative frastøder hinanden, og en positiv og en negativ tiltrækker hinanden. Afstanden mellem centrene kaldes r](/img/elektriske-felter/punktladninger-kraefter.svg)

## Coulombs lov

Den franske fysiker Charles-Augustin de Coulomb målte i 1785, hvor stor kraften er:

$$F = k_C \cdot \frac{|q_1| \cdot |q_2|}{r^2}$$

hvor

- $F$ er kraften mellem ladningerne i newton, $[\text{N}]$
- $q_1$ og $q_2$ er ladningerne i coulomb, $[\text{C}]$
- $r$ er afstanden mellem centrene i meter, $[\text{m}]$
- $k_C = 8{,}99 \cdot 10^{9}\ \text{N·m}^2/\text{C}^2$ er **Coulombkonstanten**. Den skrives også $k_C = \dfrac{1}{4\pi\varepsilon_0}$, hvor $\varepsilon_0 = 8{,}854 \cdot 10^{-12}\ \text{C}^2/(\text{N·m}^2)$.

Formlen giver størrelsen. **Retningen** finder du ud fra fortegnene: Ens ladninger
frastøder hinanden, og modsatte ladninger tiltrækker hinanden.

**Afstanden betyder meget**, fordi $r$ står i anden:

| Afstanden bliver … | Kraften bliver … |
|---|---|
| dobbelt så stor | $\tfrac{1}{4}$ så stor |
| tre gange så stor | $\tfrac{1}{9}$ så stor |
| halvt så stor | $4$ gange så stor |

Coulombs lov ligner **Newtons gravitationslov**, $F = G \cdot \dfrac{m_1 \cdot m_2}{r^2}$. Forskellen er,
at tyngdekraften altid tiltrækker, mens den elektriske kraft både kan tiltrække og frastøde.

> **Regneeksempel:** To ladninger på hver $1{,}0 \cdot 10^{-9}\text{ C}$ i afstanden
> $0{,}10\text{ m}$ frastøder hinanden med
> $$F = 8{,}99 \cdot 10^{9}\ \tfrac{\text{N·m}^2}{\text{C}^2} \cdot \frac{(1{,}0 \cdot 10^{-9}\text{ C})^2}{(0{,}10\text{ m})^2} = 9{,}0 \cdot 10^{-7}\text{ N}$$

> **Elektrisk kraft mod tyngdekraft i hydrogenatomet:** Elektronen og protonen er
> ca. $r = 5{,}29 \cdot 10^{-11}\text{ m}$ fra hinanden. Den elektriske tiltrækning er
> $$F_e = 8{,}99 \cdot 10^{9} \cdot \frac{(1{,}602 \cdot 10^{-19})^2}{(5{,}29 \cdot 10^{-11})^2}\ \text{N} = 8{,}2 \cdot 10^{-8}\text{ N}$$
> Tyngdekraften mellem dem er kun $3{,}6 \cdot 10^{-47}\text{ N}$. Den elektriske kraft er
> altså ca. $10^{39}$ gange stærkere! I atomer og molekyler er tyngdekraften helt uden betydning.

## Det elektriske felt

Et **elektrisk felt** er det område omkring en ladning, hvor en anden ladning mærker
en kraft. Man måler feltet med en lille **prøveladning** $q$ og definerer feltstyrken som
**kraften pr. ladning**:

$$E = \frac{F}{q} \quad\Longleftrightarrow\quad F = q \cdot E$$

Enheden er N/C, som også kan skrives V/m. Feltet er en **vektor**. Det peger den vej,
en *positiv* prøveladning ville blive skubbet. En negativ ladning, fx en elektron,
skubbes modsat feltet.

Her er 3 film som man kan se omkring emnet. 

1. [Khan academi 1 omkring selve begrebet elektrisk felt](https://www.youtube.com/watch?v=_4VC3IHbuW8)
1. [Khan academi 2 omkring kraft på en ladning i et E-felt](https://www.youtube.com/watch?v=Z_ddImEdmCQ)
1. [Forlæsning med fede forsøg. Start 10:00 min hen i foredraget](https://www.youtube.com/watch?v=x1-SibwIPM4)

### Feltlinjer

Feltet tegnes med **feltlinjer**:

- De starter på positive ladninger og ender på negative.
- Pilen viser feltets retning i hvert punkt.
- Jo tættere linjerne ligger, jo stærkere er feltet.
- Feltlinjer krydser aldrig hinanden.

![Feltlinjer for en positiv punktladning (peger ud), en negativ punktladning (peger ind), to modsatte ladninger (buer fra plus til minus) og et homogent felt mellem to plader (parallelle linjer)](/img/elektriske-felter/feltlinjer.svg)

### Feltet om en kuglesymmetrisk ladning

Sætter du en prøveladning $q$ i afstanden $r$ fra en punktladning $Q$, giver Coulombs
lov kraften $F = k_C \cdot \dfrac{Q \cdot q}{r^2}$. Divider med $q$, så får du feltet:

$$E = \frac{F}{q} = k_C \cdot \frac{Q}{r^2}$$

Feltet afhænger kun af den ladning, der *skaber* det, og af afstanden. Det aftager med
kvadratet på afstanden – ligesom tyngdefeltet.

### Energi omkring en kuglesymmetrisk ladning

En ladning $q$ i afstanden $r$ fra en kuglesymmetrisk ladning $Q$ har den **elektriske
potentielle energi**

$$E_{\text{pot}} = k_C \cdot \frac{q \cdot Q}{r}$$

Her skal fortegnene med: Ens ladninger giver positiv energi, modsatte giver negativ.
Når ladningen bevæger sig frit, er den **mekaniske energi bevaret**:

$$E_{\text{mek}} = \tfrac{1}{2} \cdot m \cdot v^2 + k_C \cdot \frac{q \cdot Q}{r} = \text{konstant}$$

> **Regneeksempel: Rutherfords forsøg.** En alfapartikel ($q = 2e$) med den kinetiske
> energi $5{,}0\text{ MeV}$ skydes direkte mod en guldkerne ($Q = 79e$). Hvor tæt kommer den?
> Langt væk er al energien kinetisk. I det nærmeste punkt står partiklen stille, og al
> energien er potentiel:
> $$E_{\text{kin}} = k_C \cdot \frac{q \cdot Q}{r_{\text{min}}} \quad\Longrightarrow\quad r_{\text{min}} = \frac{k_C \cdot 2e \cdot 79e}{E_{\text{kin}}} = \frac{8{,}99 \cdot 10^9 \cdot 2 \cdot 79 \cdot (1{,}602 \cdot 10^{-19})^2}{5{,}0 \cdot 10^6 \cdot 1{,}602 \cdot 10^{-19}}\ \text{m} = 4{,}6 \cdot 10^{-14}\text{ m}$$
> Det er ca. 1000 gange mindre end selve atomet. Sådan fandt Rutherford ud af, at atomet
> har en meget lille kerne.

## Det homogene felt og spændingsforskellen

Mellem to parallelle, modsat ladede plader er feltet **homogent** – lige stort og
ensrettet overalt (på nær lige ved kanterne).

### Udledning: spændingsforskel som arbejde pr. ladning

En ladning $q$ i feltet mærker kraften $F = q \cdot E$. Flyttes ladningen
stykket $d$ langs feltet, udfører feltet arbejdet

$$A = F \cdot d = q \cdot E \cdot d$$

**Spændingsforskellen** $U$ mellem de to punkter er netop arbejdet pr. ladning –
det er selve definitionen:

$$U = \frac{A}{q}$$

Indsætter du $A = q \cdot E \cdot d$, går ladningen ud:

$$U = \frac{q \cdot E \cdot d}{q} = E \cdot d \quad\Longrightarrow\quad E = \frac{U}{d}$$

Det er den **samme $U$**, du kender fra elektriske kredsløb – nu set fra feltet.
For en **elektron** (ladning $e$), der accelereres gennem spændingsforskellen $U$,
bliver arbejdet til kinetisk energi:

$$e \cdot U = \tfrac{1}{2} \cdot m \cdot v^2 \quad\Longrightarrow\quad v = \sqrt{\frac{2 \cdot e \cdot U}{m}}$$

Det er også her, enheden **elektronvolt** kommer fra: $1\text{ eV}$ er den energi, en
elektron får ved at gennemløbe $1\text{ V}$. Se [Elektronvolt]({{< relref "/docs/fysik/emner-b/atomfysik/elektronvolt" >}}).

> **Regneeksempel:** Plader med $U = 100\text{ V}$ og afstand $d = 5{,}0\text{ cm}$ giver
> $E = \dfrac{U}{d} = \dfrac{100\text{ V}}{0{,}050\text{ m}} = 2000\text{ V/m}$. En elektron, der accelereres gennem de
> $100\text{ V}$, opnår farten
> $v = \sqrt{\dfrac{2 \cdot 1{,}602 \cdot 10^{-19} \cdot 100}{9{,}11 \cdot 10^{-31}}}\ \text{m/s} = 5{,}9 \cdot 10^{6}\text{ m/s}$.

> **Kobling til strømstyrken (for de skarpe):** Feltet i en leder er det, der
> driver elektronerne. I en leder med tværsnitsareal $A_{\text{t}}$ er der $n$
> ladningsbærere pr. volumen, hver med ladning $e$, der driver med farten $v$. På
> tiden $t$ passerer alle bærere inden for afstanden $v \cdot t$ et tværsnit –
> altså $n \cdot A_{\text{t}} \cdot v \cdot t$ bærere med samlet ladning
> $Q = n \cdot e \cdot A_{\text{t}} \cdot v \cdot t$. Strømstyrken bliver
> $$I = \frac{Q}{t} = n \cdot e \cdot A_{\text{t}} \cdot v$$
> Den basale $I = Q/t$ kender du fra kredsløb. Det nye er, at det er **feltet**,
> der sætter driften $v$ – og dermed strømmen – i gang.

## Ladede partikler i et homogent felt

I et homogent felt er kraften $F = q \cdot E$ den samme overalt. Efter Newtons 2. lov
får partiklen derfor en **konstant acceleration**:

$$a = \frac{F}{m} = \frac{q \cdot E}{m}$$

Tyngdekraften kan næsten altid ignoreres: For en elektron i et felt på $2000\text{ V/m}$
er den elektriske kraft $3{,}2 \cdot 10^{-16}\text{ N}$, mens tyngdekraften er $8{,}9 \cdot 10^{-30}\text{ N}$.

| Partiklen starter … | Bevægelse | Ligner |
|---|---|---|
| i hvile eller langs feltlinjerne | ret linje med konstant acceleration | frit fald |
| vinkelret på feltlinjerne | parabelbane | det skrå (vandrette) kast |

Skydes partiklen **vinkelret** ind i feltet med farten $v_0$, er bevægelsen præcis som
et vandret kast: Den fortsætter med konstant fart $v_0$ på tværs af feltet og
accelererer langs feltet. Med $x$ på tværs og $y$ langs feltet:

$$x(t) = v_0 \cdot t \qquad y(t) = \tfrac{1}{2} \cdot a \cdot t^2$$

> **Regneeksempel: afbøjning af en elektronstråle.** En elektron skydes vinkelret ind
> mellem to plader med farten $v_0 = 2{,}0 \cdot 10^7\text{ m/s}$. Pladerne er $5{,}0\text{ cm}$
> lange, og feltet er $E = 2000\text{ V/m}$.
> - Accelerationen: $a = \dfrac{e \cdot E}{m} = \dfrac{1{,}602 \cdot 10^{-19} \cdot 2000}{9{,}109 \cdot 10^{-31}}\ \text{m/s}^2 = 3{,}5 \cdot 10^{14}\text{ m/s}^2$
> - Tiden mellem pladerne: $t = \dfrac{x}{v_0} = \dfrac{0{,}050\text{ m}}{2{,}0 \cdot 10^7\text{ m/s}} = 2{,}5 \cdot 10^{-9}\text{ s}$
> - Afbøjningen: $y = \tfrac{1}{2} \cdot 3{,}5 \cdot 10^{14} \cdot (2{,}5 \cdot 10^{-9})^2\ \text{m} = 1{,}1 \cdot 10^{-3}\text{ m} = 1{,}1\text{ mm}$
>
> Elektronen afbøjes mod den positive plade, fordi den er negativ. Sådan styrede man
> elektronstrålen i gamle tv-skærme og oscilloskoper.

## Modellens gyldighed

- **Punktladning** er en model. Den passer godt, når ladningerne er små i forhold til afstanden mellem dem.
- **Coulombkonstanten** $k$ gælder i vakuum. I luft er kraften næsten den samme, men i fx vand er den ca. 80 gange mindre.
- **Det homogene felt** er kun homogent et godt stykke inde mellem pladerne. Ved kanterne buer feltlinjerne ud.
- Ved farter tæt på lysets fart holder $\tfrac{1}{2} m v^2$ ikke længere. Så skal man bruge relativitetsteori.

## Demonstration: pladekondensator og feltlinjer

Det elektriske felt egner sig især til demonstration.

- **Feltlinjer synliggjort:** Drys små korn (fx semuljegryn) i olie mellem to
  elektroder. Kornene retter sig ind langs feltlinjerne og tegner mønsteret –
  både for to punktladninger og for parallelle plader.
- **Det homogene felt:** Tilslut to parallelle plader en højspændingskilde, og vis,
  at feltet er ensrettet i midten.
- **Kraft på en ladning (kvantitativt):** Hæng en let, ladet kugle i en tråd nær
  en ladet plade. Kuglen trækkes til siden, og af kraftbalancen
  $F_e = m \cdot g \cdot \tan\theta$ kan den vandrette elektriske kraft bestemmes
  ud fra udsvingsvinklen $\theta$ og kuglens masse. (Samme opstilling som i
  eksamensbilaget om elektriske felter.)

## Opgaver

Brug $k_C = 8{,}99 \cdot 10^{9}\ \text{N·m}^2/\text{C}^2$, $e = 1{,}602 \cdot 10^{-19}\text{ C}$ og $m_e = 9{,}109 \cdot 10^{-31}\text{ kg}$.

**Opgave 1.** To punktladninger på $+2{,}0 \cdot 10^{-9}\text{ C}$ og $+3{,}0 \cdot 10^{-9}\text{ C}$ er
$0{,}20\text{ m}$ fra hinanden. Bestem kraften mellem dem. Tiltrækker eller frastøder de hinanden?

**Opgave 2.** To ladninger påvirker hinanden med kraften $F$.

a) Hvad bliver kraften, hvis afstanden halveres?

b) Hvad bliver kraften, hvis den ene ladning fordobles, og afstanden fordobles?

**Opgave 3.** Bestem feltstyrken $0{,}10\text{ m}$ fra en kuglesymmetrisk ladning på
$5{,}0 \cdot 10^{-9}\text{ C}$.

**Opgave 4.** To plader har spændingsforskellen $300\text{ V}$ og afstanden $2{,}0\text{ cm}$. Bestem
feltstyrken, og bestem kraften på en ladning på $4{,}0 \cdot 10^{-9}\text{ C}$ i feltet.

**Opgave 5.** En elektron accelereres fra hvile gennem en spændingsforskel på $250\text{ V}$.
Bestem dens kinetiske energi (i J og eV) og dens slutfart.

**Opgave 6.** En elektron skydes vinkelret ind midt mellem to plader med farten
$1{,}5 \cdot 10^7\text{ m/s}$. Pladerne er $4{,}0\text{ cm}$ lange og $2{,}0\text{ cm}$ fra hinanden, og
spændingsforskellen er $200\text{ V}$.

a) Bestem feltstyrken og elektronens acceleration.

b) Hvor meget afbøjes elektronen, mens den er mellem pladerne?

c) Rammer den pladen, eller slipper den ud?

**Opgave 7.** En alfapartikel med $5{,}0\text{ MeV}$ skydes direkte mod en guldkerne. Vis, at den
kommer ca. $4{,}6 \cdot 10^{-14}\text{ m}$ fra kernens centrum. Hvad sker der med afstanden, hvis
energien fordobles?

<details>
<summary><strong>Hints</strong></summary>

**Hint 1.** Brug Coulombs lov. Husk at $20\text{ cm} = 0{,}20\text{ m}$, og at $r$ skal i anden.

**Hint 2.** Se på, hvordan $F$ afhænger af $q$ og af $r^2$.

**Hint 3.** Brug $E = k \cdot \dfrac{Q}{r^2}$.

**Hint 4.** Brug $E = \dfrac{U}{d}$ og derefter $F = q \cdot E$.

**Hint 5.** $E_{\text{kin}} = e \cdot U$. Isolér $v$ i $E_{\text{kin}} = \tfrac{1}{2} m v^2$.

**Hint 6.** a) $E = \dfrac{U}{d}$ og $a = \dfrac{e \cdot E}{m}$. b) Find tiden med $t = \dfrac{x}{v_0}$, og brug $y = \tfrac{1}{2} a t^2$. c) Elektronen starter midt imellem, så hvor langt er der til pladen?

**Hint 7.** Sæt $E_{\text{kin}} = k \cdot \dfrac{q \cdot Q}{r_{\text{min}}}$, og husk at regne MeV om til J.

</details>

<details>
<summary><strong>Løsninger</strong></summary>

**Løsning 1.** $F = 8{,}99 \cdot 10^9 \cdot \dfrac{2{,}0 \cdot 10^{-9} \cdot 3{,}0 \cdot 10^{-9}}{0{,}20^2}\ \text{N} = 1{,}3 \cdot 10^{-6}\text{ N}$. Begge er positive, så de **frastøder** hinanden.

**Løsning 2.**
a) $r$ halveres, så $r^2$ bliver $\tfrac{1}{4}$, og kraften bliver **$4F$**.
b) Ladningen giver en faktor $2$, afstanden en faktor $\tfrac{1}{4}$. I alt $2 \cdot \tfrac{1}{4} = \tfrac{1}{2}$, så kraften bliver **$\tfrac{1}{2} F$**.

**Løsning 3.** $E = 8{,}99 \cdot 10^9 \cdot \dfrac{5{,}0 \cdot 10^{-9}}{0{,}10^2}\ \text{N/C} = 4{,}5 \cdot 10^{3}\text{ N/C}$

**Løsning 4.** $E = \dfrac{300\text{ V}}{0{,}020\text{ m}} = 1{,}5 \cdot 10^4\text{ V/m}$ og $F = 4{,}0 \cdot 10^{-9}\text{ C} \cdot 1{,}5 \cdot 10^4\text{ V/m} = 6{,}0 \cdot 10^{-5}\text{ N}$

**Løsning 5.** $E_{\text{kin}} = 250\text{ eV} = 250 \cdot 1{,}602 \cdot 10^{-19}\text{ J} = 4{,}0 \cdot 10^{-17}\text{ J}$ og
$v = \sqrt{\dfrac{2 \cdot 4{,}0 \cdot 10^{-17}}{9{,}109 \cdot 10^{-31}}}\ \text{m/s} = 9{,}4 \cdot 10^{6}\text{ m/s}$

**Løsning 6.**
a) $E = \dfrac{200\text{ V}}{0{,}020\text{ m}} = 1{,}0 \cdot 10^4\text{ V/m}$ og $a = \dfrac{1{,}602 \cdot 10^{-19} \cdot 1{,}0 \cdot 10^4}{9{,}109 \cdot 10^{-31}}\ \text{m/s}^2 = 1{,}8 \cdot 10^{15}\text{ m/s}^2$
b) $t = \dfrac{0{,}040}{1{,}5 \cdot 10^7}\ \text{s} = 2{,}7 \cdot 10^{-9}\text{ s}$ og $y = \tfrac{1}{2} \cdot 1{,}76 \cdot 10^{15} \cdot (2{,}67 \cdot 10^{-9})^2\ \text{m} = 6{,}3 \cdot 10^{-3}\text{ m} = 6{,}3\text{ mm}$
c) Der er $10\text{ mm}$ fra midten til pladen. Elektronen afbøjes kun $6{,}3\text{ mm}$, så den **slipper ud**.

**Løsning 7.** $E_{\text{kin}} = 5{,}0 \cdot 10^6 \cdot 1{,}602 \cdot 10^{-19}\text{ J} = 8{,}0 \cdot 10^{-13}\text{ J}$, så
$r_{\text{min}} = \dfrac{8{,}99 \cdot 10^9 \cdot 2 \cdot 79 \cdot (1{,}602 \cdot 10^{-19})^2}{8{,}0 \cdot 10^{-13}}\ \text{m} = 4{,}6 \cdot 10^{-14}\text{ m}$.
Da $r_{\text{min}} = \dfrac{k \cdot q \cdot Q}{E_{\text{kin}}}$, giver dobbelt energi **halv afstand**: $2{,}3 \cdot 10^{-14}\text{ m}$.

</details>

## Det skal du kunne efter forløbet

- Forklare, hvad en punktladning og en kuglesymmetrisk ladning er.
- Anvende Coulombs lov og bestemme kraftens retning.
- Bruge feltdefinitionen $E = F/q$ og tegne og tolke feltlinjer.
- Bruge feltet $E = k \cdot Q/r^2$ om en kuglesymmetrisk ladning og energien $E_{\text{pot}} = k \cdot qQ/r$.
- Udlede $U = E \cdot d$ ud fra arbejde pr. ladning og bruge det på det homogene felt.
- Bestemme den fart, en elektron opnår ved acceleration gennem en spændingsforskel.
- Beregne en ladet partikels bevægelse i et homogent felt – både langs og vinkelret på feltet.

