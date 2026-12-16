---
title: "Logaritmer-start"
weight: 19
description: "Fra y-akse til log(y)-akse: sådan læser du et log-plot"
---

# Logaritmer-start: fra y til log(y)

**Niveau: 1g, Fysik C/B og Kemi C/B** · **Emne: Matematik – logaritmer og log-plot**

Jeg kan forstå på Sune at I lige har lært hvad en logaritme er. I fysik og kemi bruger vi den
især til én ting: **at gøre en eksponentiel graf til en ret linje.** En ret linje kan vi
nemlig aflæse: **hældning** og **skæring** med y-aksen. 

$$y = a\cdot x + b$$
$$y = hældning\cdot x + skæring$$

Denne her side introducerer *pole pole*, som man siger på swahili – fra en helt almindelig graf til et log-plot, og viser bagefter tre eksempler fra fysik og kemi.

Siden er ikke et opgaveark, men kun forklaringer. Jeg har lavet nogle opgaver [ her: Logaritmer]({{< relref "logaritme.md" >}}).

---

## 1. De regler, du skal bruge

Logaritme har en base i fysik bruger vi kun to $10$ og $e$ 
- titalslogaritmen $\log$ (på lommeregneren: `log`)
- naturlig logaritme $\ln$ (på lommeregneren `ln`)

$$\log(x) = a \iff 10^a = x \qquad\text{fx}\quad \log(1000) = 3 \text{ fordi } 10^3 = 1000$$

| Regel | Formel | Hvad den betyder for grafen |
|---|---|---|
| Produktregel | $\log(a \cdot b) = \log(a) + \log(b)$ | At **gange** bliver til at **lægge til** |
| Potensregel | $\log(a^x) = x \cdot \log(a)$ | Eksponenten $x$ kommer **ned** og bliver en faktor |
| Invers | $10^{\log(x)} = x$ | Sådan kommer du tilbage fra log til tallet |

{{% hint info %}}
**Det hele i én linje**

Tag log på begge sider af en eksponentiel funktion $y = b \cdot a^x$:

$$\log(y) = \log(b \cdot a^x) = \log(b) + \log(a^x) = \log(b) + \log(a)\cdot x$$

Sammenlign med en ret linje $Y = \alpha \cdot x + \beta$ (hældning $\alpha$, skæring $\beta$):

$$\underbrace{\log(y)}_{Y} = \underbrace{\log(a)}_{\text{hældning}} \cdot x + \underbrace{\log(b)}_{\text{skæring}}$$

Resten af siden er bare denne linje, set fra mange sider.
{{% /hint %}}

---

## 2. I matematikken: $y = 3 \cdot 2^x$

### Trin 1: Tabellen og den almindelige graf

Vi starter med en funktion, hvor vi kender svaret: $b = 3$ og $a = 2$.
Hver gang $x$ vokser med 1, **fordobles** $y$.

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $y = 3\cdot 2^x$ | 3 | 6 | 12 | 24 | 48 | 96 | 192 |

![Grafen for y = 3 gange 2 i x'te på en almindelig y-akse fra 0 til 230. Punkterne ved x = 0, 1 og 2 med y = 3, 6 og 12 ligger næsten nede ved x-aksen, mens grafen krummer kraftigt opad og ender i 192 ved x = 6](/img/logaritmer/eksp-normal.svg)

Læg mærke til to ting:

- Grafen **krummer**. Vi kan ikke lægge en lineal på den og aflæse en hældning –
  hældningen er forskellig alle steder.
- De små tal (3, 6, 12) bliver **klemt sammen** i bunden, fordi aksen skal have
  plads til 192. Vi kan næsten ikke se forskel på deres forskel på y-aksen

### Trin 2: Regn log(y) ud for hvert punkt

Nu laver vi en ny række i tabellen. Vi gør ikke andet end at trykke `log` på
lommeregneren for hvert $y$:

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $y$ | 3 | 6 | 12 | 24 | 48 | 96 | 192 |
| $\log(y)$ | 0,477 | 0,778 | 1,079 | 1,380 | 1,681 | 1,982 | 2,283 |
| skridt i $\log(y)$ | | +0,301 | +0,301 | +0,301 | +0,301 | +0,301 | +0,301 |

Se på den nederste række: **skridtet er det samme hele vejen.** Hvorfor?
Når $y$ ganges med 2, siger produktreglen

$$\log(2y) = \log(2) + \log(y) = \log(y) + 0{,}301$$

At **gange** med 2 på y-aksen er det samme som at **lægge** 0,301 til på log(y)-aksen.

### Trin 3: To akser ved siden af hinanden

Her er de samme syv punkter sat på to lodrette akser. Til venstre en almindelig
y-akse, til højre en log(y)-akse.

![To lodrette akser side om side. Til venstre en almindelig y-akse fra 0 til 200, hvor punkterne 3, 6, 12, 24, 48, 96 og 192 ligger tæt i bunden og spredt foroven: hvert skridt er dobbelt så langt som det forrige. Til højre en log(y)-akse fra 0 til 2,4, hvor de samme punkter ligger med præcis samme afstand, 0,301, mellem hvert](/img/logaritmer/trappe.svg)

- **Venstre:** lige store skridt på aksen betyder *læg 25 til*. Fordoblingerne
  bliver længere og længere.
- **Højre:** lige store skridt på aksen betyder *gang med det samme tal*. Alle
  fordoblinger er lige lange.

Det er hele idéen med en log-akse: **den måler gange-skridt, ikke plus-skridt.**

### Trin 4: Tegn log(y) op ad aksen og x hen ad aksen

Når hvert skridt på 1 i $x$ giver det samme skridt på 0,301 i $\log(y)$, så
ligger punkterne på en **ret linje**:

![Punkterne fra tabellen med log(y) op ad aksen og x hen ad aksen ligger på en ret linje. En rød hældningstrekant fra x = 1 til x = 4 har Δx = 3 og Δlog(y) = 1,681 minus 0,778 = 0,903, så hældningen er 0,301 = log(2). Linjen skærer log(y)-aksen i log(3) = 0,477](/img/logaritmer/logy-linje.svg)

### Trin 5: Aflæs hældningen og skæringen

Vi aflæser præcis som ved enhver ret linje. Vælg to punkter **langt fra hinanden**
(så bliver aflæsningen mest præcis):

$$\text{hældning} = \frac{\Delta \log(y)}{\Delta x} = \frac{1{,}681 - 0{,}778}{4 - 1} = \frac{0{,}903}{3} = 0{,}301$$

$$\text{skæring} = 0{,}477$$

### Trin 6: Hvad betyder tallene? Gå tilbage  til den oprindelige version uden log

Fra den grå boks ved vi, at hældningen er $\log(a)$ og skæringen er $\log(b)$.
Så vi bruger den inverse regel $10^{\log(x)} = x$:

$$a = 10^{\text{hældning}} = 10^{0{,}301} = 2{,}00 \qquad b = 10^{\text{skæring}} = 10^{0{,}477} = 3{,}00$$

Vi har fundet forskriften $y = 3 \cdot 2^x$ **kun ved at aflæse en ret linje.**

{{% hint warning %}}
**Huskeregel for log(y)-plot**

| Du aflæser | Det betyder | Sådan får du det rigtige tal |
|---|---|---|
| hældning | $\log(a)$ | $a = 10^{\text{hældning}}$ |
| skæring med log(y)-aksen | $\log(b)$ | $b = 10^{\text{skæring}}$ |
| hældning **positiv** | $a > 1$: vækst | fordoblingstid $T_2 = \dfrac{\log 2}{\text{hældning}}$ |
| hældning **negativ** | $0 < a < 1$: henfald | halveringstid $T_{1/2} = \dfrac{-\log 2}{\text{hældning}}$ |

Hvorfor $T_2 = \dfrac{\log 2}{\text{hældning}}$? Fordi en fordobling er et skridt
på $\log 2 = 0{,}301$ op ad log(y)-aksen. Hvor langt skal man gå hen ad x-aksen
for at stige 0,301? Netop $0{,}301/\text{hældning}$.
{{% /hint %}}

### Trin 7: To måder at tegne det samme log-plot på

Du vil møde log-plot på to måder. **Det er den samme graf** – kun tallene på
y-aksen er forskellige.

![To grafer side om side med samme rette linje. Graf A har log(y) op ad aksen med tallene 0; 0,5; 1; 1,5 og 2. Graf B har en logaritmisk y-akse med tallene 1, 10 og 100, og tætte hjælpelinjer imellem. Hvor graf A siger 1, siger graf B 10, og hvor A siger 2, siger B 100](/img/logaritmer/to-akser.svg)

- **A: Du har selv regnet $\log(y)$ ud** og plottet tallene. Hældningen aflæser du
  direkte som ovenfor.
- **B: Programmet har sat y-aksen til logaritmisk** (i Excel: *Formatér akse →
  Logaritmisk skala*, i Python `plt.yscale("log")`). Aksen viser de **rigtige**
  y-værdier 1, 10, 100, men afstanden mellem dem er lige stor. Hvert stort tern
  er en **10-gang** (en *dekade*).

På en akse af type B må du **ikke** aflæse hældningen som $\dfrac{100-10}{\Delta x}$.
Du skal enten tage log af de to aflæste y-værdier først, eller bruge dette trick:

> Find hvor langt $\Delta x$ man skal gå, før $y$ er blevet **10 gange** større.
> Så er hældningen $\dfrac{1}{\Delta x}$, og $a = 10^{1/\Delta x}$.

I graf B går $y$ fra 10 til 100, mens $x$ går fra ca. 1,7 til ca. 5,0, altså
$\Delta x \approx 3{,}3$. Så er $a = 10^{1/3{,}3} \approx 2$. Det passer.

{{% hint info %}}
**Og hvis I bruger ln?**

Alt ovenfor virker også med den naturlige logaritme $\ln$. Så er hældningen $\ln(a)$
og skæringen $\ln(b)$, og man kommer tilbage med $a = e^{\text{hældning}}$.
Med $y = b \cdot e^{kx}$ bliver hældningen i et $\ln(y)$-plot simpelthen $k$.
Det bruger vi i kemi længere nede.
{{% /hint %}}

---

## 3. Fysik: Kulstof-14 og Grauballemanden

### Historien

Den 26. april 1952 fandt tørvegravere et lig i Nebelgård Mose ved Grauballe, ikke langt
fra Silkeborg. Det var **Grauballemanden**, som i dag ligger på Moesgaard Museum ved Aarhus.
Hvor gammel er han? Vi måler aktiviteten af kulstof-14 i hans væv.

Så længe man lever, optager man kulstof fra maden, og forholdet mellem C-14 og
almindeligt kulstof er det samme som i luften. Når man dør, stopper optaget, og
C-14 henfalder med halveringstiden

$$T_{1/2} = 5730 \text{ år}$$

I levende væv er aktiviteten ca. **0,226 Bq pr. gram kulstof** (0,226 henfald pr. sekund
for hvert gram kulstof). Aktiviteten efter tiden $t$ er

$$A(t) = A_0 \cdot \left(\tfrac12\right)^{t/T_{1/2}} = 0{,}226\ \tfrac{\text{Bq}}{\text{g}} \cdot \left(\tfrac12\right)^{t/5730\ \text{år}}$$

**Måling:** Vi forestiller os, at laboratoriet måler $A = 0{,}170$ Bq pr. gram kulstof i
en prøve fra Grauballemanden. Hvor gammel er han ? Eller bedre hvornår døde han?

### Måde 1: Aflæs direkte på A(t)-grafen

![Aktiviteten af C-14 som funktion af tiden fra 0 til 30.000 år. Kurven starter i 0,226 Bq pr. gram og halveres for hver 5730 år, vist med stiplede linjer ved 1, 2, 3 og 4 halveringstider. Grauballemanden er markeret med en rød prik ved 0,17 Bq pr. gram og cirka 2350 år](/img/logaritmer/c14-normal.svg)

Howto aflæse :-) prøv og giv dig tid: find 0,170 på y-aksen, gå vandret ind til kurven og lodret ned.
Man får ca. 2350 år. Men kurven er krum, og den er flad ude til højre, så en lille
fejl i aflæsningen giver en stor fejl i tiden. Og man kan ikke se halveringstiden
uden at lede efter "hvor er den halveret". (**gør det lige:** aflæs halveringstiden, altså hvor langt er der gået (på $x-aksen$ for at den oprindelige aktivitet på ca 0,226Bq er halveret))

### Måde 2: Tag log af aktiviteten

Vi bruger huskereglen. Her er $b = A_0 = 0{,}226$, $a = \tfrac12$ pr. halveringstid,
og $x = t/T_{1/2}$:

$$\log(A) = \log(A_0) + \frac{\log\left(\tfrac12\right)}{T_{1/2}} \cdot t = -0{,}646 + \left(-5{,}25 \cdot 10^{-5}\ \tfrac{1}{\text{år}}\right) \cdot t$$

![log(A) som funktion af tiden er en ret linje, der starter i log(0,226) = −0,646. En orange hældningstrekant har Δt = 5730 år og Δlog(A) = −0,301, så hældningen er −0,301 / 5730 år = −5,25 · 10⁻⁵ pr. år. Grauballemanden er markeret ved log(0,170) = −0,770, og en stiplet linje ned til tidsaksen viser cirka 2350 år](/img/logaritmer/c14-log.svg)

**Hvad fortæller linjen?**

- **Skæringen** $-0{,}646 = \log(0{,}226)$: aktiviteten i levende væv.
- **Hældningen** $-5{,}25\cdot 10^{-5}$ pr. år er negativ, fordi det er et henfald.
  Hver gang der går 5730 år, falder $\log(A)$ med 0,301, dvs. $A$ halveres.
  Omvendt: hvis du ikke kendte halveringstiden, kunne du finde den fra hældningen:

$$T_{1/2} = \frac{-\log 2}{\text{hældning}} = \frac{-0{,}301}{-5{,}25\cdot 10^{-5}\ \tfrac{1}{\text{år}}} = 5730 \text{ år}$$

- **Grauballemanden:** $\log(0{,}170) = -0{,}770$. Det er $0{,}124$ under startværdien.
  Med en kendt hældning er der kun én ting at regne ud:

$$t = \frac{\Delta \log(A)}{\text{hældning}} = \frac{-0{,}770 - (-0{,}646)}{-5{,}25\cdot 10^{-5}\ \tfrac{1}{\text{år}}} \approx 2350 \text{ år}$$

### Giver det mening?

2350 år før i dag er omkring **330 f.Kr.**, altså **jernalderen**. Moesgaard Museum
skriver, at Grauballemanden levede **mellem ca. 400 og 200 f.Kr.** Så ja – en måling
på 0,170 Bq pr. gram kulstof passer fint.

{{% hint warning %}}
**Værd at vide**

- **Hvor lille er det?** 0,170 Bq pr. gram er ca. 10 henfald i minuttet. Derfor tæller
  man længe, eller man tæller C-14-atomerne direkte i en massespektrometer (AMS).
- **Kalibrering:** Mængden af C-14 i luften har ikke været helt konstant gennem tiden.
  Rigtige dateringer bliver derfor rettet med en kalibreringskurve. Vores regning
  giver "C-14-år", som er tæt på, men ikke præcis det samme som kalenderår.
- **Historisk:** Den første C-14-måling af Grauballemanden (offentliggjort 1956) gav
  81,5 % af den moderne aktivitet og dermed en alder på ca. 1640 år – omkring 300
  **e.**Kr. Senere målinger har flyttet ham til omkring 300 **f.**Kr. Prøv selv at
  regne på 81,5 %: det er en god påmindelse om, at målinger har usikkerhed.
{{% /hint %}}

---

## 4. Fysik: Trompeter og decibel

### Spørgsmålet

Én trompet spiller, og du hører, lad os sige, **90 dB**. Hvor mange trompeter skal der
til, før det lyder **dobbelt så højt**?

Det fristende svar er "2". Det er forkert, og log-plottet viser hvorfor.

### Lydniveau er allerede en logaritme

Lydniveauet i decibel er

$$L = 10 \cdot \log\left(\frac{I}{I_0}\right), \qquad I_0 = 10^{-12}\ \tfrac{\text{W}}{\text{m}^2}$$

Her er $I$ **intensiteten** – den energi, der rammer hver kvadratmeter pr. sekund.
Trompeter, der spiller samtidig (men ikke i takt bølge for bølge), lægger deres
intensiteter sammen: $n$ trompeter giver $n \cdot I_1$. Med produktreglen:

$$L_n = 10 \cdot \log\left(\frac{n \cdot I_1}{I_0}\right) = \underbrace{10 \cdot \log\left(\frac{I_1}{I_0}\right)}_{L_1 = 90\ \text{dB}} + 10\cdot\log(n)$$

| Antal trompeter $n$ | 1 | 2 | 10 | 100 | 1000 |
|---|---|---|---|---|---|
| Intensitet | $I_1$ | $2I_1$ | $10I_1$ | $100I_1$ | $1000I_1$ |
| $10\cdot\log(n)$ | 0 dB | +3 dB | +10 dB | +20 dB | +30 dB |
| Lydniveau $L$ | 90 dB | 93 dB | 100 dB | 110 dB | 120 dB |
| **Oplevet** lydstyrke | 1× | ca. 1,2× | **ca. 2×** | ca. 4× | ca. 8× |

![To grafer af lydniveauet for 1 til 100 trompeter. Til venstre med almindelig akse for antal trompeter: kurven stiger stejlt fra 90 dB ved 1 trompet til 100 dB ved 10 og flader så ud mod 110 dB ved 100. Til højre med logaritmisk akse for antal trompeter: punkterne 1, 2, 10 og 100 trompeter ligger på en ret linje, og 10 trompeter er markeret som dobbelt så højt og 100 trompeter som fire gange så højt](/img/logaritmer/trompeter.svg)

Bemærk: her er det **x-aksen** (antal trompeter), der er logaritmisk. Lydniveauet $L$
er allerede en log-størrelse, så decibel-aksen *er* en log(intensitet)-akse, bare
ganget med 10. Linjen til højre har hældningen **10 dB pr. 10-gang** i antal trompeter.

### Intensitet er ikke det samme som oplevet lydstyrke

Pas på med ordet "dobbelt":

- **Dobbelt intensitet** (2 trompeter) giver +3 dB. Det kan du høre, men det lyder
  kun lidt højere.
- **Dobbelt så højt for øret** kræver ca. **+10 dB**, altså **10 gange** intensiteten.
  Det er en tommelfingerregel fra hørelsesforskningen (lydstyrke i *sone* fordobles
  for hver 10 *phon*). Den passer bedst ved mellemhøje lyde og mellemtoner.

**Svar:** Ca. **10 trompeter** lyder dobbelt så højt som én. Og 100 trompeter lyder
kun ca. 4 gange så højt. Øret er selv "logaritmisk" – det er derfor, vi bruger decibel.

---

## 5. Kemi: En første ordens reaktion

Reaktioner kan være langsom (en cykel der ruster) eller hurtige (et hekshyl nytårsaften). Den fysiske størrelse der beskriver dette er **reaktionshastighed** altså hvor meget af et stof (det kan være koncentration  $\frac{mol}{L}$ eller $\frac{g}{L}$ bliver omdannet per sekund) men det er ikke interessant her. Reaktioner har **ordener** (hellere ikke vigtigt nu) men en **første ordens reaktion** er netop et log-plot! det er derfor den er med her for kemifans 

For en reaktion
$\text{A} \to \text{produkter}$ af første orden er (husk at $[A]$ er den aktuelle koncentration af et stof i $\frac{mol}{L}$) Dette $[A]$ vil blive mindre som tiden går altså $[A](t)$ .

$$[\text{A}](t) = [\text{A}]_0 \cdot e^{-k t}$$

Det er præcis samme form som radioaktivt henfald – bare med $k$ i stedet for $\lambda$.

### Eksemplet: Krystalviolet bliver affarvet

Et klassisk gymnasieforsøg: Det lilla farvestof **krystalviolet** reagerer med
hydroxid-ioner (fra NaOH) og bliver farveløst. Når der er **meget** mere OH⁻ end
krystalviolet, ændrer $[\text{OH}^-]$ sig næsten ikke, og reaktionen opfører sig som
**første orden** i krystalviolet (man siger *pseudo-første orden*).

Vi måler med et spektrofotometer. Absorbansen er proportional med koncentrationen
(Lambert-Beers lov), så vi kan plotte absorbansen direkte. Tallene herunder er et
typisk eksempel, ikke en bestemt måling.

![To grafer for krystalviolet. Til venstre absorbansen som funktion af tiden fra 0 til 600 sekunder: målepunkterne falder krumt fra 0,80 til ca. 0,04. Til højre log(absorbans) som funktion af tiden: målepunkterne ligger på en ret, faldende tendenslinje med forskriften log(Abs) = −0,00217 · t − 0,098](/img/logaritmer/krystalviolet.svg)

### Aflæs og fortolk

Tendenslinjen giver

$$\log(\text{Abs}) = -0{,}00217\ \tfrac{1}{\text{s}} \cdot t - 0{,}098$$

- **Er det første orden?** Ja – punkterne ligger på en ret linje i log-plottet. Det er
  selve testen. (Ved en anden orden ville punkterne krumme i dette plot.)
- **Halveringstiden** følger af huskereglen:

$$T_{1/2} = \frac{-\log 2}{\text{hældning}} = \frac{-0{,}301}{-0{,}00217\ \tfrac{1}{\text{s}}} \approx 139\ \text{s}$$

- **Hastighedskonstanten** $k$: I kemi skriver man med $e$ og $\ln$. Hældningen i et
  $\ln$-plot er $-k$. I et $\log$-plot er alt bare ganget med $\log(e) = 0{,}434$, så

$$k = -\text{hældning} \cdot \ln(10) = 0{,}00217\ \tfrac{1}{\text{s}} \cdot 2{,}303 = 0{,}0050\ \tfrac{1}{\text{s}}$$

Kontrol: $T_{1/2} = \dfrac{\ln 2}{k} = \dfrac{0{,}693}{0{,}0050\ \tfrac{1}{\text{s}}} \approx 139$ s. Det passer.

---

## 6. Sammenligning: Hvornår bruger jeg hvad?

| | Almindelig graf $y(x)$ | log(y)-plot |
|---|---|---|
| Form for eksponentiel funktion | krum | **ret linje** |
| Kan jeg se, om det *er* eksponentielt? | svært | ja: ligger punkterne på en linje? |
| Halveringstid / fordoblingstid | lede efter "hvornår er den halveret?" | $\dfrac{\pm\log 2}{\text{hældning}}$ |
| Små og store værdier på samme graf | små værdier klemmes sammen | alle værdier får lige meget plads |
| Aflæse en værdi direkte | **nemt** | tag $10^{(\ldots)}$ af det, du aflæser |

{{% hint info %}}
**Opskrift: Sådan læser du et log(y)-plot**

1. Tjek aksen: Står der $\log(y)$ (tal som 0; 0,5; 1), eller er aksen logaritmisk (tal som 1, 10, 100)?
2. Ligger punkterne på en ret linje? Så er sammenhængen eksponentiel.
3. Aflæs hældningen med to punkter langt fra hinanden.
4. Oversæt: $a = 10^{\text{hældning}}$, $b = 10^{\text{skæring}}$, og $T_{1/2}$ eller $T_2 = \dfrac{\pm\log 2}{\text{hældning}}$.
5. Husk enheden: hældningen har enheden $\tfrac{1}{\text{enhed på x-aksen}}$, fx $\tfrac{1}{\text{år}}$ eller $\tfrac{1}{\text{s}}$.
{{% /hint %}}

---

*Forsøgene er lavet med fys A holdet i 2026 og kemi B holdet i 2025. Kilder til tallene er napset fra deres afleveringer: halveringstiden 5730 år og aktiviteten 0,226 Bq pr. gram kulstof er standardværdierne i C-14-datering. Fund og alder for Grauballemanden er fra [Moesgaard Museum](https://www.moesgaardmuseum.dk/en/exhibitions/current-exhibitions/iron-age-exhibition/grauballe-man) og H. Tauber, [Tidsfæstelse af Grauballemanden ved kulstof-14 måling](https://tidsskrift.dk/kuml/article/view/97297), Kuml 1956. Tommelfingerreglen om 10 dB er fra [HyperPhysics: Loudness](https://hyperphysics.gsu.edu/hbase/Sound/loud.html). Figurerne er lavet med `scripts/figurer/logaritmer.py`.*
