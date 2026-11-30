---
title: "Kræfter"
weight: 1
bookCollapseSection: true
---

**Niveau: Fysik B** · **Emne: Kræfter og Newtons love**

## Hvad er en kraft?

En **kraft** er et skub eller et træk. Kræfter kan sætte ting i gang, bremse dem,
dreje dem eller trykke dem sammen. Du kan ikke se en kraft, men du kan se, hvad den gør.

Kræfter måles i **newton**, $[\text{N}]$. En kraft på $1\text{ N}$ er ikke ret meget:
Det svarer omtrent til tyngdekraften på et lille æble på $100\text{ g}$.

### Kraft er en vektor

For at beskrive en kraft er det ikke nok at sige, hvor stor den er. Du skal også
vide, **hvilken retning** den virker i. En størrelse med både størrelse og retning
kaldes en **vektor**. Vi tegner en kraft som en **pil**:

- Pilens **længde** viser kraftens størrelse.
- Pilens **retning** viser kraftens retning.
- Pilen starter dér, hvor kraften **angriber** legemet.

Når man vil understrege, at det er en vektor, skriver man $\vec{F}$ med en pil over.
Når vi kun taler om størrelsen, skriver vi bare $F$.

> **Tip:** Vælg altid en **positiv retning**, før du regner, fx "mod højre er positiv".
> Kræfter mod venstre får så et minus.

### At lægge kræfter sammen

Virker der flere kræfter på det samme legeme, kan du lægge dem sammen til én kraft,
den **resulterende kraft** $F_{\text{res}}$. På en ret linje er det simpelt:

| Situation | Kræfter (højre er positiv) | Resulterende kraft |
|---|---|---|
| To personer skubber en bil i samme retning | $+300\text{ N}$ og $+250\text{ N}$ | $F_{\text{res}} = 550\text{ N}$ mod højre |
| Tovtrækning | $+300\text{ N}$ og $-250\text{ N}$ | $F_{\text{res}} = 50\text{ N}$ mod højre |
| Lige stærke hold i tovtrækning | $+300\text{ N}$ og $-300\text{ N}$ | $F_{\text{res}} = 0\text{ N}$ – tovet står stille |

Læg mærke til den sidste linje: Der virker store kræfter på tovet, men de **ophæver
hinanden**. Det er den resulterende kraft, der bestemmer, hvad der sker.

## Kræfter i hverdagen

| Kraft | Symbol | Hvad gør den? | Eksempel |
|---|---|---|---|
| Tyngdekraft | $F_{\text{tyngde}} = m \cdot g$ | Trækker alt med masse ned mod Jorden | En person på $60\text{ kg}$: $589\text{ N}$ |
| Normalkraft | $F_N$ | Underlaget skubber vinkelret op på det, der ligger på det | Gulvet bærer dig |
| Gnidning | $F_{\text{gnid}}$ | Modvirker, at to flader glider mod hinanden | Bremser en kasse på gulvet. Se [Gnidning]({{< relref "gnidning" >}}) |
| Luftmodstand | $F_{\text{luft}}$ | Bremser ting, der bevæger sig gennem luft | Faldskærmen. Se [Faldskærm]({{< relref "fald-opgave" >}}) |
| Snorkraft | $F_{\text{snor}}$ | Et stramt tov eller en snor trækker | Slæbebåd, kran |
| Fjederkraft | $F_{\text{fjeder}}$ | En strakt eller trykket fjeder vil tilbage | Newtonmeter, trampolin |

**Typiske størrelser:**

| Situation | Kraft |
|---|---|
| Tyngdekraften på en myg | ca. $0{,}00002\text{ N}$ |
| Tyngdekraften på et æble ($100\text{ g}$) | ca. $1\text{ N}$ |
| Du trykker på en elevatorknap | ca. $5\text{ N}$ |
| Tyngdekraften på en voksen ($75\text{ kg}$) | ca. $740\text{ N}$ |
| En personbils motor, når den accelererer kraftigt | ca. $5000\text{ N}$ |
| En Falcon 9-raket ved opsendelse | ca. $7{,}6 \cdot 10^6\text{ N}$ |

## Newtons tre love

Isaac Newton samlede i 1687 hele mekanikken i tre love. De gælder alt fra en
indkøbsvogn til planeternes baner, så længe farten er lille i forhold til lysets fart.

### Newtons 1. lov – inertiens lov

> **Hvis den resulterende kraft på et legeme er nul, ligger det stille eller bevæger
> sig med konstant fart i en ret linje.**

$$F_{\text{res}} = 0 \quad \Leftrightarrow \quad v \text{ er konstant}$$

Legemer er "dovne". De fortsætter bare med det, de er i gang med. Det kaldes
**inerti**. Det er ikke farten, der kræver en kraft. Det er **ændringen** af farten.

**Eksempler:**

- **Selen i bilen:** Bremser bilen pludseligt, fortsætter din krop fremad med samme
  fart. Selen leverer den kraft, der bremser dig.
- **Dugtricket:** Trækker man hurtigt dugen væk, bliver tallerknerne stående. Kraften
  fra dugen virker så kort tid, at de næsten ikke når at få fart.
- **Ishockeypuck:** På glat is glider pucken langt med næsten konstant fart, fordi
  gnidningen er meget lille.
- **Rumsonden Voyager 1** har ikke haft en motor tændt til at give fart i over 40 år.
  Den fortsætter alligevel ud af solsystemet med ca. $17\text{ km/s}$.

### Newtons 2. lov – kraft giver acceleration

> **Den resulterende kraft på et legeme er lig med massen gange accelerationen.**

$$F_{\text{res}} = m \cdot a$$

hvor

- $F_{\text{res}}$ er den resulterende kraft i newton, $[\text{N}]$
- $m$ er massen i kilogram, $[\text{kg}]$
- $a$ er accelerationen i $[\text{m/s}^2]$

Det er også her, enheden kommer fra: $1\text{ N} = 1\text{ kg} \cdot \text{m/s}^2$.

Loven siger to ting:

- **Større kraft → større acceleration.** Skubber du dobbelt så hårdt, accelererer
  indkøbsvognen dobbelt så meget.
- **Større masse → mindre acceleration.** En fyldt indkøbsvogn er sværere at sætte i
  gang end en tom.

> **Eksempel:** En bil på $1200\text{ kg}$ accelererer. Motoren giver en fremadrettet
> kraft på $3600\text{ N}$, og luftmodstand og gnidning giver tilsammen $600\text{ N}$
> bagud. Med fremad som positiv retning:
> $$F_{\text{res}} = 3600\text{ N} - 600\text{ N} = 3000\text{ N}$$
> $$a = \frac{F_{\text{res}}}{m} = \frac{3000\text{ N}}{1200\text{ kg}} = 2{,}5\ \text{m/s}^2$$
> Bilen øger altså farten med $2{,}5\ \text{m/s}$ hvert sekund.

Newtons 1. lov er et specialtilfælde af 2. lov: Er $F_{\text{res}} = 0$, er $a = 0$,
og så ændrer farten sig ikke.

#### Simulering: skub til vognen

{{< sim newton12.html 600 >}}

### Newtons 3. lov – kraft og reaktion

> **Når legeme A påvirker legeme B med en kraft, påvirker B samtidig A med en lige så
> stor kraft i modsat retning.**

$$\vec{F}_{A \to B} = -\vec{F}_{B \to A}$$

Kræfter kommer altid i **par**. De to kræfter i et par virker på **hver sit legeme**,
og derfor ophæver de ikke hinanden.

**Eksempler:**

- **Når du går**, skubber du bagud på jorden med foden. Jorden skubber dig fremad. Prøv
  at gå på glat is, hvor du ikke kan skubbe bagud: Så kommer du heller ikke fremad.
- **En raket** skubber den brændte gas bagud. Gassen skubber raketten fremad. Raketten
  behøver ikke noget at "skubbe fra" – det virker også i det tomme rum.
- **Rekyl:** Når en kanon skyder en kugle fremad, skubber kuglen kanonen bagud.
- **Jorden og æblet:** Jorden trækker i æblet med tyngdekraften. Æblet trækker lige så
  hårdt i Jorden! Men Jordens masse er så enorm, at dens acceleration er umålelig lille.

> **Pas på:** En bog ligger på et bord. Tyngdekraften trækker bogen ned, og normalkraften
> skubber bogen op. De to kræfter er lige store, men de er **ikke** et kraftpar efter
> 3. lov – de virker jo begge på bogen. Reaktionen til tyngdekraften er bogens træk i
> Jorden. Reaktionen til normalkraften er bogens tryk på bordet.

#### Simulering: to skøjteløbere

{{< sim newton3.html 520 >}}

## Masse og vægt

I hverdagen siger vi "jeg vejer 60 kg". I fysik skelner vi mellem to ting:

| | **Masse** $m$ | **Tyngdekraft** $F_{\text{tyngde}}$ |
|---|---|---|
| Hvad er det? | Hvor meget stof der er, og hvor svært det er at ændre bevægelsen | Den kraft, Jorden (eller Månen) trækker med |
| Enhed | kilogram, $[\text{kg}]$ | newton, $[\text{N}]$ |
| Afhænger af stedet? | **Nej** – det samme overalt | **Ja** – $F_{\text{tyngde}} = m \cdot g$ |
| $60\text{ kg}$ på Jorden ($g = 9{,}82\ \text{N/kg}$) | $60\text{ kg}$ | $589\text{ N}$ |
| $60\text{ kg}$ på Månen ($g = 1{,}62\ \text{N/kg}$) | $60\text{ kg}$ | $97\text{ N}$ |
| $60\text{ kg}$ i vægtløs tilstand på ISS | $60\text{ kg}$ | Du svæver – du trykker ikke på noget |

Når fysikere siger **vægt**, mener de den kraft, et legeme trykker på sit underlag
med. Står du stille på gulvet, er den lige så stor som tyngdekraften. Men den kan
ændre sig, som du ser nedenfor. Massen ændrer sig derimod aldrig, uanset hvor du er.

$g$ kan både skrives $9{,}82\ \text{m/s}^2$ og $9{,}82\ \text{N/kg}$. Det er det samme,
fordi $1\text{ N} = 1\text{ kg} \cdot \text{m/s}^2$.

### Sådan virker en badevægt

En badevægt kan faktisk ikke måle masse. Indeni sidder en fjeder eller en
**trykføler**, der bliver trykket lidt sammen, når du står på den. Vægten måler altså
**hvor hårdt du trykker** på den, dvs. en kraft i newton.

Efter Newtons 3. lov trykker du lige så hårdt ned på vægten, som vægten skubber op
på dig (normalkraften $F_N$). Vægten regner så baglæns:

$$\text{visning} = \frac{F_N}{9{,}82\ \text{N/kg}}$$

Det giver den rigtige masse, **når du står stille** – for så er $F_N = m \cdot g$.

Men hvis du står i en elevator, der accelererer, er det anderledes. Med op som positiv
retning giver Newtons 2. lov

$$F_N - m \cdot g = m \cdot a \quad \Rightarrow \quad F_N = m \cdot (g + a)$$

| Elevatoren … | Acceleration | Badevægten viser ($60\text{ kg}$, $a = 2{,}0\ \text{m/s}^2$) |
|---|---|---|
| står stille eller kører med konstant fart | $a = 0$ | $60{,}0\text{ kg}$ |
| sætter i gang opad eller bremser på vej ned | $a > 0$ (opad) | $\dfrac{60 \cdot 11{,}82}{9{,}82} = 72{,}2\text{ kg}$ |
| sætter i gang nedad eller bremser på vej op | $a < 0$ (nedad) | $\dfrac{60 \cdot 7{,}82}{9{,}82} = 47{,}8\text{ kg}$ |
| falder frit (snoren er knækket) | $a = -g$ | $0\text{ kg}$ – du er vægtløs |

Det er det samme, der sker i en rutsjebane: I bunden af et dyk føler du dig tung, og
over toppen af en bakke føler du dig let.

{{< sim badevaegt-elevator.html 600 >}}

## Perspektiv: træg masse og tung masse

Læg mærke til, at massen dukker op to helt forskellige steder:

| | Formel | Massen beskriver … |
|---|---|---|
| **Træg masse** | $F_{\text{res}} = m \cdot a$ | hvor **svært** det er at ændre legemets bevægelse (inertien) |
| **Tung masse** | $F_{\text{tyngde}} = m \cdot g$ | hvor **kraftigt** tyngdekraften trækker i legemet |

Der er ingen indlysende grund til, at det skal være det samme tal. Det kunne godt være,
at en blykugle blev trukket hårdere af Jorden, end dens træghed passede til.

Men alle målinger viser, at træg og tung masse er **præcis ens**. Derfor falder alt
lige hurtigt, når der ikke er luftmodstand: En dobbelt så tung kugle bliver trukket
dobbelt så hårdt, men er også dobbelt så svær at accelerere. Kræfterne går ud med
hinanden:

$$a = \frac{F_{\text{tyngde}}}{m} = \frac{m \cdot g}{m} = g$$

- Galilei viste det med kugler på skråplaner omkring år 1600.
- Astronauten David Scott tabte en hammer og en fjer på Månen i 1971 (Apollo 15). De
  ramte jorden samtidig.
- Satellitten MICROSCOPE har vist, at de to masser er ens med en nøjagtighed på ca.
  $10^{-15}$.

Einstein tog det som udgangspunkt for sin **almene relativitetsteori** fra 1915: Hvis
alt falder ens, er tyngdekraft måske slet ikke en kraft, men en krumning af rum og tid.
Det kan du læse mere om under Fysik A.

## Opgaver

Brug $g = 9{,}82\ \text{N/kg}$, vælg en positiv retning, og husk enheden i dit svar.

**Opgave 1.** Ved en tovtrækning trækker hold A med $820\text{ N}$ mod venstre, og
hold B trækker med $760\text{ N}$ mod højre. Find den resulterende kraft på tovet.
Husk både størrelse og retning.

**Opgave 2.** Beregn tyngdekraften på en indkøbspose med massen $2{,}5\text{ kg}$.

**Opgave 3.** Du skubber en indkøbsvogn på $30\text{ kg}$ med en kraft på $45\text{ N}$.
Gnidningen er $15\text{ N}$. Beregn vognens acceleration.

**Opgave 4.** En bil på $1500\text{ kg}$ går fra $0$ til $27\ \text{m/s}$ (ca. $100\text{ km/h}$)
på $9{,}0\text{ s}$.

a) Beregn bilens acceleration.

b) Beregn den resulterende kraft på bilen.

**Opgave 5.** En bog ligger stille på et bord.

a) Tegn kræfterne på bogen.

b) Hvad er den resulterende kraft på bogen?

c) Hvilken kraft er reaktionen (efter Newtons 3. lov) til tyngdekraften på bogen?

**Opgave 6.** En astronaut har massen $75\text{ kg}$.

a) Hvad er astronautens masse og tyngdekraft på Jorden?

b) Hvad er astronautens masse og tyngdekraft på Månen, hvor $g = 1{,}62\ \text{N/kg}$?

c) Hvad viser en almindelig badevægt fra Jorden, hvis astronauten står på den på Månen?

**Opgave 7.** En elev på $50\text{ kg}$ står på en badevægt i en elevator. Vægten viser
$56\text{ kg}$. Hvor stor er elevatorens acceleration, og hvilken vej peger den?
Hvad kan elevatoren være i gang med?

<details>
<summary><strong>Hints</strong></summary>

**Hint 1.** Vælg fx højre som positiv. Så er de to kræfter $+760\text{ N}$ og $-820\text{ N}$.

**Hint 2.** Brug $F_{\text{tyngde}} = m \cdot g$.

**Hint 3.** Find først $F_{\text{res}}$. Gnidningen peger modsat din kraft. Brug så $a = \dfrac{F_{\text{res}}}{m}$.

**Hint 4.** a) $a = \dfrac{\Delta v}{\Delta t}$. b) Brug Newtons 2. lov.

**Hint 5.** Bogen ligger stille, så hvad siger Newtons 1. lov? Ved c): Reaktionen virker altid på det **andet** legeme.

**Hint 6.** Massen ændrer sig ikke. Badevægten måler kraften og dividerer med $9{,}82\ \text{N/kg}$.

**Hint 7.** Regn den viste værdi om til normalkraften: $F_N = 56\text{ kg} \cdot 9{,}82\ \text{N/kg}$. Brug så $F_N - m \cdot g = m \cdot a$.

</details>

<details>
<summary><strong>Løsninger</strong></summary>

**Løsning 1.** $F_{\text{res}} = 760\text{ N} - 820\text{ N} = -60\text{ N}$, altså $60\text{ N}$ **mod venstre**. Hold A vinder.

**Løsning 2.** $F_{\text{tyngde}} = 2{,}5\text{ kg} \cdot 9{,}82\ \text{N/kg} = 24{,}6\text{ N} \approx 25\text{ N}$

**Løsning 3.** $F_{\text{res}} = 45\text{ N} - 15\text{ N} = 30\text{ N}$, så $a = \dfrac{30\text{ N}}{30\text{ kg}} = 1{,}0\ \text{m/s}^2$

**Løsning 4.**
a) $a = \dfrac{27\ \text{m/s} - 0\ \text{m/s}}{9{,}0\text{ s}} = 3{,}0\ \text{m/s}^2$
b) $F_{\text{res}} = 1500\text{ kg} \cdot 3{,}0\ \text{m/s}^2 = 4500\text{ N}$ fremad

**Løsning 5.**
a) Tyngdekraften peger ned, normalkraften fra bordet peger op. De to pile er lige lange.
b) Bogen ligger stille, så efter Newtons 1. lov er $F_{\text{res}} = 0\text{ N}$.
c) Bogens tiltrækning af **Jorden** – en lige så stor kraft, der virker opad på Jorden. Det er **ikke** normalkraften, for den virker på bogen.

**Løsning 6.**
a) $m = 75\text{ kg}$, $F_{\text{tyngde}} = 75\text{ kg} \cdot 9{,}82\ \text{N/kg} = 737\text{ N}$
b) $m = 75\text{ kg}$ (uændret), $F_{\text{tyngde}} = 75\text{ kg} \cdot 1{,}62\ \text{N/kg} = 122\text{ N}$
c) Vægten viser $\dfrac{122\text{ N}}{9{,}82\ \text{N/kg}} = 12{,}4\text{ kg}$. Massen er stadig $75\text{ kg}$ – vægten er bare indstillet til Jordens $g$.

**Løsning 7.** $F_N = 56\text{ kg} \cdot 9{,}82\ \text{N/kg} = 550\text{ N}$ og $m \cdot g = 50\text{ kg} \cdot 9{,}82\ \text{N/kg} = 491\text{ N}$.
$$a = \frac{F_N - m \cdot g}{m} = \frac{550\text{ N} - 491\text{ N}}{50\text{ kg}} = 1{,}2\ \text{m/s}^2$$
Accelerationen peger **opad**. Elevatoren sætter enten i gang på vej op, eller den bremser på vej ned.

</details>

## Sider om kræfter

| Side | Indhold |
|---|---|
| [Gnidning]({{< relref "gnidning" >}}) | Normalkraft, statisk og dynamisk gnidning, gnidningskoefficient (**simulering** og forsøg) |
| [Faldskærm]({{< relref "fald-opgave" >}}) | Kræfter og acceleration gennem et faldskærmsudspring |
