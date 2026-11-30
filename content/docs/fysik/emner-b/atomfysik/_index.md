---
title: "Atomfysik"
weight: 2
bookCollapseSection: true
---

**Niveau: Fysik B** · **Emne: Lys, atomer og spektre**

Næsten alt, hvad vi ved om stjerner og planeter, ved vi, fordi vi kan **analysere
deres lys**. Hvert grundstof sender lys ud og opsluger lys ved helt bestemte
bølgelængder, ligesom et fingeraftryk. For at forstå hvorfor, skal vi se på, hvad lys
er, og hvordan atomer er bygget op.

## Lys som en bølge

Lys er en **elektromagnetisk bølge**. Som alle bølger har lys en **bølgelængde** $\lambda$
og en **frekvens** $f$, og de hænger sammen med bølgens fart:

$$c = \lambda \cdot f$$

hvor

- $c = 3{,}00 \cdot 10^8\ \text{m/s}$ er lysets fart i vakuum
- $\lambda$ er bølgelængden i meter, $[\text{m}]$. Synligt lys angives ofte i nanometer: $1\text{ nm} = 10^{-9}\text{ m}$
- $f$ er frekvensen i hertz, $[\text{Hz}] = [\text{s}^{-1}]$

Lang bølgelængde betyder lav frekvens, og kort bølgelængde betyder høj frekvens.

## Det elektromagnetiske spektrum

Synligt lys er kun en lille del af en meget større familie. Alle typerne er den samme
slags bølge, de har bare forskellig bølgelængde.

![Det elektromagnetiske spektrum fra gammastråling til radiobølger, med zoom på det synlige lys fra 380 til 750 nm](/img/atomfysik/em-spektrum.svg)

| Område | Bølgelængde (ca.) | Eksempel |
|---|---|---|
| Gammastråling | under $0{,}01\text{ nm}$ | Radioaktive stoffer, strålebehandling |
| Røntgenstråling | $0{,}01$ – $10\text{ nm}$ | Røntgenbilleder hos lægen og tandlægen |
| Ultraviolet (UV) | $10$ – $380\text{ nm}$ | Solens UV giver solskoldning |
| **Synligt lys** | $380$ – $750\text{ nm}$ | Violet, blå, grøn, gul, orange, rød |
| Infrarød (IR) | $750\text{ nm}$ – $1\text{ mm}$ | Varmestråling, fjernbetjening, varmekamera |
| Mikrobølger | $1\text{ mm}$ – $10\text{ cm}$ | Mikrobølgeovn, wifi, mobilnet |
| Radiobølger | over $10\text{ cm}$ | Radio, tv, radioteleskoper |

Grænserne mellem områderne er glidende.

## Lys som partikler: fotoner

Lys opfører sig ikke kun som en bølge. Det kommer også i små energipakker, **fotoner**.
Energien af én foton afhænger af frekvensen:

$$E_{\text{foton}} = h \cdot f = \frac{h \cdot c}{\lambda}$$

hvor $h = 6{,}626 \cdot 10^{-34}\ \text{J·s}$ er **Plancks konstant**.

Fotonenergier er så små, at man normalt angiver dem i [elektronvolt]({{< relref "elektronvolt" >}}).
Så er der en nyttig genvej:

$$E_{\text{foton}} \approx \frac{1240\ \text{eV·nm}}{\lambda}$$

> **Eksempel:** Rødt lys med $\lambda = 650\text{ nm}$ har fotonenergien
> $E = \dfrac{1240\ \text{eV·nm}}{650\text{ nm}} = 1{,}91\ \text{eV}$.
> Blåt lys med $\lambda = 450\text{ nm}$ har $E = 2{,}76\ \text{eV}$.
> Jo kortere bølgelængde, jo mere energi pr. foton. Derfor er UV og røntgen farligere end synligt lys.

## Atomets opbygning

Et atom består af en lille, tung **kerne** og **elektroner** omkring den.

| Partikel | Ladning | Masse | Hvor? |
|---|---|---|---|
| Proton | $+e$ | $1{,}673 \cdot 10^{-27}\text{ kg}$ | I kernen |
| Neutron | $0$ | $1{,}675 \cdot 10^{-27}\text{ kg}$ | I kernen |
| Elektron | $-e$ | $9{,}109 \cdot 10^{-31}\text{ kg}$ | Omkring kernen |

- **Atomnummeret** $Z$ er antallet af protoner. Det bestemmer, hvilket grundstof det er.
- **Nukleontallet** $A$ er antallet af protoner plus neutroner.
- Et neutralt atom har lige så mange elektroner som protoner.
- Atomer af samme grundstof med forskelligt antal neutroner kaldes **isotoper**, fx
  $^{12}_{\ 6}\text{C}$ og $^{14}_{\ 6}\text{C}$.

Kernen fylder næsten ingenting: Hvis atomet var en fodboldbane, ville kernen være en
ært på midten. Til gengæld rummer kernen næsten hele massen.

## Bohrs atommodel

I 1913 foreslog den danske fysiker **Niels Bohr** en model, der kunne forklare, hvorfor
atomer kun udsender lys med bestemte bølgelængder. Modellen bygger på to antagelser:

1. **Elektronen kan kun være i bestemte tilstande** med bestemte energier, kaldet
   **energiniveauer**. Så længe den bliver i et niveau, udsender den ikke lys.
2. **Når elektronen springer mellem to niveauer**, udsendes eller opsluges en foton.
   Fotonens energi er præcis forskellen mellem de to niveauer:

$$E_{\text{foton}} = E_n - E_m \qquad (n > m)$$

Lidt begreber:

- **Grundtilstanden** er det laveste energiniveau, $n = 1$. Her er atomet normalt.
- En **exciteret tilstand** er et højere niveau, $n = 2, 3, 4, \ldots$
- **Ionisering:** Får elektronen så meget energi, at den rives helt løs, er atomet ioniseret. Det svarer til $n = \infty$ og energien $0$.

Energierne er **negative**, fordi elektronen er bundet til kernen: Man skal *tilføre*
energi for at få den fri.

### Hydrogenatomets energiniveauer

For hydrogen, som kun har én elektron, kunne Bohr regne energiniveauerne ud:

$$E_n = -\frac{13{,}6\ \text{eV}}{n^2}, \qquad n = 1, 2, 3, \ldots$$

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | $\infty$ |
|---|---|---|---|---|---|---|---|
| $E_n$ / eV | $-13{,}6$ | $-3{,}40$ | $-1{,}51$ | $-0{,}85$ | $-0{,}54$ | $-0{,}38$ | $0$ |

Niveauerne ligger tættere og tættere, jo højere man kommer op. Det kræver $13{,}6\ \text{eV}$ at ionisere et hydrogenatom i grundtilstanden.

## Emission og absorption

Et atom kan skifte niveau på to måder:

| | **Emission** | **Absorption** |
|---|---|---|
| Hvad sker der? | Elektronen falder fra et højt til et lavt niveau | Elektronen løftes fra et lavt til et højt niveau |
| Fotonen | **udsendes** | **opsluges** |
| Kræver | at atomet først er exciteret, fx ved opvarmning eller en elektrisk udladning | en foton med **præcis** den rigtige energi |
| Giver i spektret | **Lyse linjer** på mørk baggrund | **Mørke linjer** i et ellers kontinuert spektrum |

### Tre slags spektre

| Spektrum | Hvor kommer det fra? | Hvordan ser det ud? |
|---|---|---|
| **Kontinuert spektrum** | Et varmt, fast stof eller en tæt gas, fx en glødetråd eller stjernens indre | Alle farver, en hel regnbue |
| **Emissionsspektrum (linjespektrum)** | En varm, tynd gas, fx en natriumlampe eller et neonrør | Enkelte lyse linjer på sort baggrund |
| **Absorptionsspektrum** | Hvidt lys sendes gennem en koldere, tynd gas | Regnbue med mørke linjer |

**Det smarte:** Et stof absorberer præcis de samme bølgelængder, som det selv udsender,
når det er varmt. Linjerne er derfor stoffets fingeraftryk.

- Allerede omkring 1814 kortlagde Joseph von Fraunhofer hundredvis af mørke linjer i
  Solens spektrum. De kaldes stadig **Fraunhoferlinjer**.
- I 1868 fandt man en gul linje ved $587{,}6\text{ nm}$ i Solens spektrum, som ikke
  passede til noget kendt stof. Det nye grundstof blev kaldt **helium** efter det
  græske *helios*, sol. Det blev først fundet på Jorden 27 år senere.

### Kendte linjer for nogle grundstoffer

| Grundstof | Stærke linjer i eller tæt ved det synlige område |
|---|---|
| Hydrogen (H) | $410{,}2$; $434{,}0$; $486{,}1$; $656{,}3\text{ nm}$ |
| Helium (He) | $587{,}6\text{ nm}$ (gul) |
| Natrium (Na) | $589{,}0$ og $589{,}6\text{ nm}$ (gul, gadelamper) |
| Kalium (K) | $766{,}5$ og $769{,}9\text{ nm}$ (dybrød) |
| Calcium (Ca⁺) | $393{,}4$ og $396{,}8\text{ nm}$ (violet) |

### Simulering: hvad er der i planetens atmosfære?

Astronomer bruger absorptionslinjer til at finde ud af, hvad atmosfæren på planeter om
andre stjerner består af. Når planeten passerer foran sin stjerne, går lidt af
stjernelyset gennem planetens atmosfære, og stofferne dér tilføjer deres egne mørke linjer.

Prøv knappen **Gæt stoffet**, og brug tabellen ovenfor.

{{< sim transit-spektrum.html 640 >}}

## Rydbergformlen

Kombinerer du Bohrs to formler, kan du regne fotonens energi ud direkte for et spring
fra niveau $n$ ned til niveau $m$:

$$E_{\text{foton}} = E_n - E_m = -\frac{13{,}6\ \text{eV}}{n^2} - \left(-\frac{13{,}6\ \text{eV}}{m^2}\right) = 13{,}6\ \text{eV} \cdot \left(\frac{1}{m^2} - \frac{1}{n^2}\right)$$

Sætter du $E_{\text{foton}} = \dfrac{h \cdot c}{\lambda}$, får du **Rydbergformlen** for bølgelængden:

$$\frac{1}{\lambda} = R_H \cdot \left(\frac{1}{m^2} - \frac{1}{n^2}\right), \qquad n > m$$

hvor $R_H = 1{,}097 \cdot 10^{7}\ \text{m}^{-1}$ er **Rydbergkonstanten** for hydrogen.

Den svenske fysiker Johannes Rydberg fandt formlen allerede i 1888 ved at kigge på
målte bølgelængder. Han vidste ikke, *hvorfor* den virkede. Det forklarede Bohr 25 år senere.

> **Eksempel: den røde hydrogenlinje.** Elektronen springer fra $n = 3$ til $m = 2$.
>
> **Med energiniveauerne:**
> $$E_{\text{foton}} = E_3 - E_2 = -1{,}51\ \text{eV} - (-3{,}40\ \text{eV}) = 1{,}89\ \text{eV}$$
> $$\lambda = \frac{1240\ \text{eV·nm}}{1{,}89\ \text{eV}} = 656\text{ nm}$$
>
> **Med Rydbergformlen:**
> $$\frac{1}{\lambda} = 1{,}097 \cdot 10^7\ \text{m}^{-1} \cdot \left(\frac{1}{2^2} - \frac{1}{3^2}\right) = 1{,}524 \cdot 10^{6}\ \text{m}^{-1}$$
> $$\lambda = \frac{1}{1{,}524 \cdot 10^{6}\ \text{m}^{-1}} = 6{,}56 \cdot 10^{-7}\text{ m} = 656\text{ nm}$$
>
> Det er den røde linje, $\text{H}_\alpha$, som giver mange stjernetåger deres rødlige farve.

## Lyman-, Balmer- og Paschen-serien

Alle spring, der ender i **samme nederste niveau** $m$, danner en **serie**:

| Serie | Ender i | Område | Bølgelængder | Opdaget |
|---|---|---|---|---|
| **Lyman** | $m = 1$ | Ultraviolet | $91$ – $122\text{ nm}$ | 1906 |
| **Balmer** | $m = 2$ | Synligt (og nær-UV) | $365$ – $656\text{ nm}$ | 1885 |
| **Paschen** | $m = 3$ | Infrarødt | $820$ – $1875\text{ nm}$ | 1908 |

Balmerserien blev fundet først, fordi den er den eneste, man kan se med øjnene:

| Spring | Navn | $E_{\text{foton}}$ | $\lambda$ | Farve |
|---|---|---|---|---|
| $3 \to 2$ | $\text{H}_\alpha$ | $1{,}89\ \text{eV}$ | $656\text{ nm}$ | rød |
| $4 \to 2$ | $\text{H}_\beta$ | $2{,}55\ \text{eV}$ | $486\text{ nm}$ | blågrøn |
| $5 \to 2$ | $\text{H}_\gamma$ | $2{,}86\ \text{eV}$ | $434\text{ nm}$ | blå |
| $6 \to 2$ | $\text{H}_\delta$ | $3{,}02\ \text{eV}$ | $410\text{ nm}$ | violet |

### Simulering: energidiagram og spektrallinjer

Vælg et spring, eller afspil en hel serie. Skift mellem emission og absorption.

{{< sim brint-energiniveauer.html 640 >}}

## Modellens gyldighed

Bohrs model er en **model**, ikke hele sandheden:

- **Den virker** for hydrogen og andre atomer med kun én elektron, fx He⁺. Den forklarer
  linjespektre og giver præcise bølgelængder.
- **Den virker ikke** for atomer med flere elektroner. Den kan heller ikke forklare,
  hvorfor nogle linjer er stærkere end andre.
- **Billedet af elektroner i baner** som små planeter er forkert. I dag beskrives
  elektroner med **kvantemekanik**, hvor man kun kan angive, hvor elektronen sandsynligvis er.
- **Ideen om energiniveauer** og $E_{\text{foton}} = E_n - E_m$ holder stadig. Det er
  den, vi bruger.

## Opgaver

Brug $h = 6{,}626 \cdot 10^{-34}\ \text{J·s}$, $c = 3{,}00 \cdot 10^8\ \text{m/s}$,
$1\text{ eV} = 1{,}602 \cdot 10^{-19}\text{ J}$ og $E_n = -\dfrac{13{,}6\ \text{eV}}{n^2}$ for hydrogen.

**Opgave 1.** En grøn laserpointer udsender lys med bølgelængden $532\text{ nm}$.

a) Beregn lysets frekvens.

b) Beregn energien af én foton i joule og i eV.

**Opgave 2.** Hvilket område af det elektromagnetiske spektrum hører disse fotoner til?

a) En foton med energien $0{,}10\text{ eV}$.

b) En foton med energien $50\text{ keV}$.

**Opgave 3.** Beregn energierne $E_1$, $E_2$, $E_3$ og $E_4$ for hydrogenatomet, og tegn
dem i et energidiagram.

**Opgave 4.** En elektron i et hydrogenatom springer fra $n = 4$ til $m = 2$.

a) Beregn fotonens energi og bølgelængde.

b) Kontrollér bølgelængden med Rydbergformlen.

c) Hvilken serie hører linjen til, og hvilken farve har den?

**Opgave 5.** I spektret fra en gas af hydrogen måles en infrarød linje ved $1875\text{ nm}$.
Hvilket spring kommer den fra?

**Opgave 6.** Hvidt lys sendes gennem en kold hydrogengas, hvor alle atomerne er i grundtilstanden.

a) Hvilken serie af absorptionslinjer opstår?

b) Kan man se nogen mørke linjer i det synlige område? Forklar.

c) I stjerner ser man alligevel mørke Balmerlinjer. Hvad fortæller det om gassen i stjernens atmosfære?

**Opgave 7.** Et hydrogenatom i grundtilstanden rammes af fotoner.

a) Hvad er den mindste energi, der kan ionisere atomet? Hvilken bølgelængde svarer det til?

b) Kan atomet absorbere en foton med energien $12{,}0\text{ eV}$? Hvad med $12{,}09\text{ eV}$?

<details>
<summary><strong>Hints</strong></summary>

**Hint 1.** a) Isolér $f$ i $c = \lambda \cdot f$, og husk at omregne nm til m. b) Brug $E = h \cdot f$, og divider med $1{,}602 \cdot 10^{-19}$ for at få eV.

**Hint 2.** Brug $\lambda = \dfrac{1240\ \text{eV·nm}}{E}$, og sammenlign med tabellen over det elektromagnetiske spektrum. Husk $1\text{ keV} = 1000\text{ eV}$.

**Hint 3.** Sæt $n = 1, 2, 3, 4$ ind i $E_n = -\dfrac{13{,}6\ \text{eV}}{n^2}$.

**Hint 4.** a) $E_{\text{foton}} = E_4 - E_2$. c) Se på, hvilket niveau springet ender i.

**Hint 5.** Regn bølgelængden om til en energi. Prøv derefter forskellige spring, fx dem der ender i $m = 3$.

**Hint 6.** Atomerne kan kun absorbere fotoner, der løfter elektronen **fra** $n = 1$. Hvor ligger de linjer i spektret?

**Hint 7.** a) Fra $n = 1$ til $n = \infty$. b) Beregn $E_2 - E_1$ og $E_3 - E_1$.

</details>

<details>
<summary><strong>Løsninger</strong></summary>

**Løsning 1.**
a) $f = \dfrac{c}{\lambda} = \dfrac{3{,}00 \cdot 10^8\ \text{m/s}}{532 \cdot 10^{-9}\text{ m}} = 5{,}64 \cdot 10^{14}\text{ Hz}$
b) $E = h \cdot f = 6{,}626 \cdot 10^{-34}\ \text{J·s} \cdot 5{,}64 \cdot 10^{14}\text{ Hz} = 3{,}74 \cdot 10^{-19}\text{ J}$. I eV: $\dfrac{3{,}74 \cdot 10^{-19}}{1{,}602 \cdot 10^{-19}} = 2{,}33\ \text{eV}$

**Løsning 2.**
a) $\lambda = \dfrac{1240\ \text{eV·nm}}{0{,}10\ \text{eV}} = 12\,400\text{ nm} = 12\ \mu\text{m}$: **infrarødt**. Det er den slags varmestråling, din krop udsender.
b) $\lambda = \dfrac{1240\ \text{eV·nm}}{50\,000\ \text{eV}} = 0{,}025\text{ nm}$: **røntgenstråling**.

**Løsning 3.** $E_1 = -13{,}6\ \text{eV}$, $E_2 = -3{,}40\ \text{eV}$, $E_3 = -1{,}51\ \text{eV}$, $E_4 = -0{,}85\ \text{eV}$.
I diagrammet ligger niveauerne tættere og tættere opad.

**Løsning 4.**
a) $E_{\text{foton}} = -0{,}85\ \text{eV} - (-3{,}40\ \text{eV}) = 2{,}55\ \text{eV}$ og $\lambda = \dfrac{1240\ \text{eV·nm}}{2{,}55\ \text{eV}} = 486\text{ nm}$
b) $\dfrac{1}{\lambda} = 1{,}097 \cdot 10^7\ \text{m}^{-1} \cdot \left(\dfrac{1}{4} - \dfrac{1}{16}\right) = 2{,}057 \cdot 10^6\ \text{m}^{-1}$, så $\lambda = 486\text{ nm}$
c) Springet ender i $m = 2$, så det er **Balmerserien** ($\text{H}_\beta$). Farven er blågrøn.

**Løsning 5.** $E_{\text{foton}} = \dfrac{1240\ \text{eV·nm}}{1875\text{ nm}} = 0{,}661\ \text{eV}$.
Springet $4 \to 3$ giver $E_4 - E_3 = -0{,}85\ \text{eV} - (-1{,}51\ \text{eV}) = 0{,}66\ \text{eV}$. Linjen kommer fra **$n = 4$ til $m = 3$** (Paschenserien).

**Løsning 6.**
a) Alle atomerne starter i $n = 1$, så kun **Lymanserien** kan absorberes.
b) **Nej.** Lymanlinjerne ligger alle i ultraviolet, mellem $91$ og $122\text{ nm}$. Det synlige spektrum er ubrudt.
c) For at absorbere Balmerlinjer skal atomerne starte i $n = 2$. Gassen i stjernens atmosfære må altså være så **varm**, at mange atomer allerede er exciteret til $n = 2$.

**Løsning 7.**
a) $E = 0 - (-13{,}6\ \text{eV}) = 13{,}6\ \text{eV}$, som svarer til $\lambda = \dfrac{1240\ \text{eV·nm}}{13{,}6\ \text{eV}} = 91{,}2\text{ nm}$ (UV). Fotoner med mere energi kan også ionisere – det overskydende bliver til elektronens bevægelsesenergi.
b) $E_2 - E_1 = 10{,}20\ \text{eV}$ og $E_3 - E_1 = 12{,}09\ \text{eV}$. En foton på $12{,}0\ \text{eV}$ passer ikke til noget spring og kan **ikke** absorberes. En foton på $12{,}09\ \text{eV}$ passer præcis til $1 \to 3$ og **kan** absorberes.

</details>

## Eksperimenter

- [Gitterligningen]({{< relref "/docs/fysik/C-Eksp/gitterligningen" >}}): Mål bølgelængden af laserlys med et optisk gitter. Samme metode bruges til at måle linjerne fra en hydrogen- eller heliumlampe.

## Sider om atomfysik

| Side | Indhold |
|---|---|
| [Elektronvolt]({{< relref "elektronvolt" >}}) | Energienheden eV, omregning til joule, masse i MeV/$c^2$ (**simulering**) |
