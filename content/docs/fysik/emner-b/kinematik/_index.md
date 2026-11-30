---
title: "Kinematik"
weight: 2
bookCollapseSection: true
aliases:
  - /docs/fysik/emner-b/mekanik/
  - /docs/fysik/emner-b/mekanik/stedfunktion/
---

**Niveau: Fysik B** · **Emne: Mekanik – kinematik: bevægelse i én dimension**

**Kinematik** handler om at *beskrive* en bevægelse: Hvor er legemet, hvor hurtigt
bevæger det sig, og hvor hurtigt ændrer farten sig? *Hvorfor* det bevæger sig sådan,
handler om kræfter. Det er dynamik, og det står under [Kræfter]({{< relref "/docs/fysik/emner-b/kraefter" >}}).
Kinematik og dynamik er tilsammen **mekanik**.

## Stedfunktionen – led for led

**Stedfunktionen** $s(t)$ fortæller, *hvor* noget er til tiden $t$. Når accelerationen er
konstant, har den altid samme form:

$$s(t) = \tfrac{1}{2} \cdot a \cdot t^2 + v_0 \cdot t + s_0$$

Formlen består af tre led, og hvert led har sin egen betydning:

| Led | Hedder | Fortæller |
|---|---|---|
| $s_0$ | startstedet | **Hvor starter bevægelsen?** Stedet til tiden $t = 0$. |
| $v_0 \cdot t$ | fartleddet | **Hvor langt kommer du med startfarten?** $v_0$ er hastigheden til $t = 0$. |
| $\tfrac{1}{2} \cdot a \cdot t^2$ | accelerationsleddet | **Hvor meget ekstra flytter accelerationen dig?** Det led vokser hurtigt, fordi $t$ er i anden. |

Lad os bygge formlen op ét led ad gangen.

### Kun startstedet s₀: man står stille

En dreng står og venter ved busstoppestedet, $5\text{ m}$ fra origo. Han flytter sig ikke,
så $v_0 = 0$ og $a = 0$:

$$s(t) = \tfrac{1}{2} \cdot 0 \cdot t^2 + 0 \cdot t + 5\text{ m} = 5\text{ m}$$

Grafen er en **vandret linje**. Uanset hvornår du kigger, er han $5\text{ m}$ fra origo.

### Startsted og fart, s₀ + v₀·t: konstant fart

En pige løber med konstant fart $4\ \text{m/s}$ og starter ved origo. Der er ingen
acceleration, så $a = 0$:

$$s(t) = 4\ \tfrac{\text{m}}{\text{s}} \cdot t + 0\text{ m}$$

Efter $3\text{ s}$ er hun nået $s(3\text{ s}) = 4 \cdot 3\text{ m} = 12\text{ m}$. Grafen er en
**ret linje**, og hældningen er farten. Starter hun $10\text{ m}$ fra origo, lægger du bare
$10\text{ m}$ til: $s(t) = 4\ \tfrac{\text{m}}{\text{s}} \cdot t + 10\text{ m}$.

### Hele formlen: acceleration

En bil holder for rødt. Da der bliver grønt, accelererer den med $a = 3{,}0\ \text{m/s}^2$.
Den starter fra hvile ($v_0 = 0$) ved origo ($s_0 = 0$):

$$s(t) = \tfrac{1}{2} \cdot 3{,}0\ \tfrac{\text{m}}{\text{s}^2} \cdot t^2$$

| $t$ | $1\text{ s}$ | $2\text{ s}$ | $3\text{ s}$ | $4\text{ s}$ |
|---|---|---|---|---|
| $s(t)$ | $1{,}5\text{ m}$ | $6\text{ m}$ | $13{,}5\text{ m}$ | $24\text{ m}$ |

Den dobbelte tid giver **fire gange** så langt. Grafen er en **parabel**.

### Simulering: skru på leddene

Vælg en bevægelse, og skru på $s_0$, $v_0$ og $a$. Slå **Vis leddene hver for sig** til,
og se hvordan de tre led lægges sammen til den sorte kurve.

{{< sim stedfunktion-led.html 910 >}}

### Hvor starter bevægelsen? Bolden fra bordet

En bold triller ud over kanten af et bord og falder $1{,}0\text{ m}$ ned på gulvet. Den har
ingen fart lodret til at begynde med, så $v_0 = 0$. Men hvordan stedfunktionen ser ud,
afhænger af, **hvor du sætter origo**, og **hvilken vej du kalder positiv**:

| Origo | Positiv retning | $s_0$ | $a$ | Stedfunktion | Bolden rammer gulvet, når |
|---|---|---|---|---|---|
| ved bordet | opad | $0\text{ m}$ | $-g$ | $s(t) = -\tfrac{1}{2} \cdot g \cdot t^2 + 0\ \tfrac{\text{m}}{\text{s}} \cdot t + 0\text{ m}$ | $s = -1{,}0\text{ m}$ |
| ved bordet | nedad | $0\text{ m}$ | $+g$ | $s(t) = +\tfrac{1}{2} \cdot g \cdot t^2 + 0\ \tfrac{\text{m}}{\text{s}} \cdot t + 0\text{ m}$ | $s = +1{,}0\text{ m}$ |
| ved gulvet | opad | $+1{,}0\text{ m}$ | $-g$ | $s(t) = -\tfrac{1}{2} \cdot g \cdot t^2 + 0\ \tfrac{\text{m}}{\text{s}} \cdot t + 1{,}0\text{ m}$ | $s = 0$ |
| ved gulvet | nedad | $-1{,}0\text{ m}$ | $+g$ | $s(t) = +\tfrac{1}{2} \cdot g \cdot t^2 + 0\ \tfrac{\text{m}}{\text{s}} \cdot t - 1{,}0\text{ m}$ | $s = 0$ |

**Fire forskellige formler – én og samme bevægelse.** Regner du efter, rammer bolden
gulvet efter $t = \sqrt{\dfrac{2 \cdot 1{,}0\text{ m}}{9{,}82\ \text{m/s}^2}} = 0{,}45\text{ s}$ i alle fire tilfælde.

- $s_0$ ændrer sig, når du **flytter origo**.
- Fortegnet på $a$ (og $v_0$) ændrer sig, når du **vender den positive retning**.
- Den sidste linje ser mærkelig ud, men den er rigtig: Når nedad er positiv, ligger
  bordet i den *negative* retning fra gulvet.

Prøv det i simuleringen: Vælg **Fra bord**, og tryk på **Vend positiv retning** og **Flyt origo**.

### Gæt stedfunktionen

Passer situationen til graf A, B eller C? Tænk på de tre led – og på koordinatsystemet.

{{< sim gaet-stedfunktion.html 560 >}}

## Sted, hastighed og acceleration – lidt mere præcist

| Størrelse | Symbol | Enhed | Betyder |
|---|---|---|---|
| Sted | $s$ | m | *Hvor* legemet er, målt fra et valgt origo |
| Hastighed | $v$ | m/s | Hvor hurtigt stedet ændrer sig – og i hvilken retning |
| Acceleration | $a$ | m/s² | Hvor hurtigt hastigheden ændrer sig – og i hvilken retning |

Ud fra stedfunktionen kan du finde alt andet om bevægelsen:

| Størrelse | Gennemsnit over et tidsrum | Til et bestemt tidspunkt | Grafisk |
|---|---|---|---|
| Hastighed | $v = \dfrac{\Delta s}{\Delta t}$ | $v(t) = s'(t)$ | Hældningen af $s(t)$-grafen |
| Acceleration | $a = \dfrac{\Delta v}{\Delta t}$ | $a(t) = v'(t) = s''(t)$ | Hældningen af $v(t)$-grafen |
| Tilbagelagt stykke | | $\Delta s = \displaystyle\int_{t_1}^{t_2} v(t)\,\mathrm{d}t$ | Arealet under $v(t)$-grafen |

Hastighed og acceleration har et **fortegn**. Fortegnet fortæller retningen i forhold
til den retning, du har valgt som positiv. Derfor skal vi have styr på koordinatsystemet.

## Vælg koordinatsystem – det vigtigste skridt

Før du regner på en bevægelse, skal du bestemme to ting og **skrive dem ned**:

1. **Origo:** Hvor er $s = 0$? Fx ved jorden, eller dér hvor bolden slippes.
2. **Positiv retning:** Hvilken vej tæller som plus? Fx opad eller nedad.

Valget er frit, og fysikken bliver den samme. Men **fortegnene** på $s_0$, $v_0$ og $a$
afhænger af valget, og hvis du blander to valg sammen, går det galt.

![To valg af koordinatsystem. Til venstre peger s-aksen opad med origo ved jorden, så a = −g. Til højre peger s-aksen nedad med origo ved altanen, så a = +g](/img/kinematik/koordinatsystem-valg.svg)

| | **Valg 1:** opad er positiv | **Valg 2:** nedad er positiv |
|---|---|---|
| Tyngdeaccelerationen peger nedad, så | $a = -g = -9{,}82\ \text{m/s}^2$ | $a = +g = +9{,}82\ \text{m/s}^2$ |
| En bold, der kastes **op**, har | $v_0 > 0$ | $v_0 < 0$ |
| En bold, der bevæger sig **ned**, har | $v < 0$ | $v > 0$ |
| Godt valg, når … | noget kastes op, eller man vil regne med højder | noget bare falder ned |

> **Tommelfingerregel:** Lad den positive retning pege i den retning, bevægelsen
> **mest** går. Så bliver de fleste tal positive.

## To vigtige bevægelser

| Bevægelse | Acceleration | Hastighed | Stedfunktion | Graf for $s(t)$ |
|---|---|---|---|---|
| **Konstant hastighed** | $a = 0$ | $v$ er konstant | $s(t) = v \cdot t + s_0$ | Ret linje |
| **Konstant acceleration** | $a$ er konstant | $v(t) = a \cdot t + v_0$ | $s(t) = \tfrac{1}{2} \cdot a \cdot t^2 + v_0 \cdot t + s_0$ | Parabel |

Her er $s_0$ stedet og $v_0$ hastigheden til tiden $t = 0$.

Læg mærke til, at hver formel er den afledte af den næste: Differentierer du $s(t)$,
får du $v(t)$, og differentierer du $v(t)$, får du $a$.

### Lodret kast og frit fald

Når kun tyngdekraften virker, er accelerationen konstant og lig med $g = 9{,}82\ \text{m/s}^2$
nedad. Med de to valg af koordinatsystem:

| Valg 1: opad er positiv | Valg 2: nedad er positiv |
|---|---|
| $s(t) = -\tfrac{1}{2} \cdot g \cdot t^2 + v_0 \cdot t + s_0$ | $s(t) = \tfrac{1}{2} \cdot g \cdot t^2 + v_0 \cdot t + s_0$ |
| $v(t) = -g \cdot t + v_0$ | $v(t) = g \cdot t + v_0$ |

Tre ting, der tit giver fejl:

- **I toppunktet er $v = 0$**, men accelerationen er stadig $9{,}82\ \text{m/s}^2$ nedad. Ellers ville bolden blive hængende!
- Bolden bremser op på vej op og øger farten på vej ned. Accelerationen er **den samme** hele tiden.
- Et minus i svaret betyder ikke, at noget er galt. Det fortæller retningen.

## Eksempel: en bold falder – regnet på to måder

En bold slippes fra en altan $5{,}0\text{ m}$ over jorden. Hvor lang tid tager det, før
den rammer jorden, og hvor hurtigt bevæger den sig så? Vi ser bort fra luftmodstand.

| | **Valg 1:** opad er positiv, origo ved jorden | **Valg 2:** nedad er positiv, origo ved altanen |
|---|---|---|
| Startværdier | $s_0 = 5{,}0\text{ m}$, $v_0 = 0$, $a = -9{,}82\ \text{m/s}^2$ | $s_0 = 0$, $v_0 = 0$, $a = +9{,}82\ \text{m/s}^2$ |
| Stedfunktion | $s(t) = -4{,}91\ \tfrac{\text{m}}{\text{s}^2} \cdot t^2 + 5{,}0\text{ m}$ | $s(t) = 4{,}91\ \tfrac{\text{m}}{\text{s}^2} \cdot t^2$ |
| Bolden rammer jorden, når | $s(t) = 0$ | $s(t) = 5{,}0\text{ m}$ |
| Ligningen | $-4{,}91 \cdot t^2 + 5{,}0 = 0$ | $4{,}91 \cdot t^2 = 5{,}0$ |
| Tiden | $t = \sqrt{\dfrac{5{,}0}{4{,}91}}\ \text{s} = 1{,}01\text{ s}$ | $t = \sqrt{\dfrac{5{,}0}{4{,}91}}\ \text{s} = 1{,}01\text{ s}$ |
| Hastigheden | $v = -9{,}82 \cdot 1{,}01\ \text{m/s} = -9{,}9\ \text{m/s}$ | $v = +9{,}82 \cdot 1{,}01\ \text{m/s} = +9{,}9\ \text{m/s}$ |
| Fortolkning | Minus: bolden bevæger sig **nedad** | Plus: bolden bevæger sig **nedad** |

**Samme fysik, samme svar:** Bolden rammer jorden efter $1{,}0\text{ s}$ med farten
$9{,}9\ \text{m/s}$ ($36\text{ km/h}$) nedad. Kun fortegnene er forskellige, fordi de to
koordinatsystemer peger hver sin vej. Valg 2 er lidt nemmere her, fordi alle tal bliver positive.

## Fra målinger til fysik: videoanalyse

Med [videoanalyse]({{< relref "/docs/fysik/Metoder/videoanalyse" >}}) i
[videoanalyseprogrammet]({{< relref "/docs/fysik/Metoder/videoanalyseprogram" >}}) får du en tabel
med tid og position $(t, y)$ for fx en bold. Programmet bruger $y$ for den lodrette akse,
og den peger **opad**. Det er altså valg 1, med $s = y$.

Laver du andengradsregression

$$y = a_2 \cdot t^2 + a_1 \cdot t + a_0,$$

kan du sammenligne leddene med stedfunktionen $y(t) = -\tfrac{1}{2} \cdot g \cdot t^2 + v_0 \cdot t + y_0$:

| Regressionskonstant | Svarer til | Fysisk størrelse |
|---|---|---|
| $a_2$ | $-\tfrac{1}{2} \cdot g$ | $g = -2 \cdot a_2$ |
| $a_1$ | $v_0$ | Starthastighed lodret |
| $a_0$ | $y_0$ | Starthøjde |

> **Eksempel:** En bold kastes lodret op. Regressionen giver
> $$y = -4{,}87\ \tfrac{\text{m}}{\text{s}^2} \cdot t^2 + 6{,}20\ \tfrac{\text{m}}{\text{s}} \cdot t + 1{,}10\text{ m}$$
>
> - $g = -2 \cdot (-4{,}87\ \text{m/s}^2) = 9{,}74\ \text{m/s}^2$ – ca. 1 % fra tabelværdien $9{,}82\ \text{m/s}^2$.
> - Starthastighed: $v_0 = 6{,}20\ \text{m/s}$, starthøjde: $y_0 = 1{,}10\text{ m}$.
> - Toppunkt: $v(t) = 0 \Rightarrow t = \dfrac{6{,}20}{9{,}74}\ \text{s} = 0{,}64\text{ s}$, og $y(0{,}64\text{ s}) = 3{,}07\text{ m}$.

Prøv selv med klassens [tennis- og badmintonvideoer]({{< relref "tennis_badminton" >}}).

### Hvornår holder modellen?

- Parablen forudsætter **konstant acceleration** – altså at kun tyngdekraften virker.
- Ved tunge, kompakte genstande (tennisbold, sten) over korte afstande er **luftmodstanden** lille, og modellen passer fint.
- Ved lette genstande med stor overflade (badmintonbold, papir) bliver luftmodstanden stor. Så er banen ikke en parabel, og $-2 \cdot a_2$ er *ikke* $g$.
- Tjek derfor altid **residualerne**: Ligger punkterne systematisk over og under fittet, holder modellen ikke.

## Opgaver

Brug $g = 9{,}82\ \text{m/s}^2$, og se bort fra luftmodstand. **Skriv altid dit valg af
origo og positiv retning**, før du regner.

**Opgave 1: Kast op i luften.** En mand er $1{,}8\text{ m}$ høj. Han kaster en bold lodret
op med farten $2{,}8\ \text{m/s}$ og slipper den i hovedhøjde.

a) Vælg et koordinatsystem, og skriv $s_0$, $v_0$ og $a$. Opstil $s(t)$ og $v(t)$.

b) Hvornår når bolden toppunktet?

c) Hvor højt over jorden kommer bolden?

d) Manden griber ikke bolden. Hvornår rammer den jorden?

e) Hvor hurtigt bevæger bolden sig, når den rammer jorden?

**Opgave 2: Samme kast, andet koordinatsystem.** Regn opgave 1 b) og c) igen, men nu med
**nedad som positiv** og origo i mandens hånd. Hvilke fortegn får $s_0$, $v_0$ og $a$?
Får du samme resultat?

**Opgave 3: Stenen i brønden.** Du taber en sten ned i en brønd og hører plasket efter
$2{,}3\text{ s}$.

a) Hvor dyb er brønden? Se bort fra den tid, lyden er om at komme op.

b) Er brønden i virkeligheden lidt dybere eller lidt mindre dyb end dit svar? Begrund.

**Opgave 4: Konstant fart.** En bil kører med konstant fart $50\text{ km/h}$ i $8{,}0\text{ s}$.

a) Regn farten om til m/s.

b) Hvor langt kører bilen?

c) Skitsér $s(t)$, $v(t)$ og $a(t)$.

**Opgave 5: Bremsning.** En bil kører $25\ \text{m/s}$ ($90\text{ km/h}$) og bremser med
konstant acceleration. Accelerationen er $6{,}0\ \text{m/s}^2$ modsat bevægelsesretningen.

a) Vælg positiv retning, og skriv fortegnet på $v_0$ og $a$.

b) Hvor lang tid tager bremsningen?

c) Hvor langt kører bilen, mens den bremser?

**Opgave 6: Toppunktet.** En bold kastes lodret op. Hvad er boldens hastighed og
acceleration i toppunktet? Forklar.

**Opgave 7: Videoanalyse.** En elev analyserer en video af et kast med en tennisbold.
Regressionen giver $y = -4{,}80\ \tfrac{\text{m}}{\text{s}^2} \cdot t^2 + 3{,}10\ \tfrac{\text{m}}{\text{s}} \cdot t + 1{,}20\text{ m}$.

a) Bestem $g$, starthastigheden og starthøjden.

b) Hvor mange procent afviger $g$ fra $9{,}82\ \text{m/s}^2$? Giv mulige forklaringer.

<details>
<summary><strong>Hints</strong></summary>

**Hint 1.** a) Opad som positiv med origo ved jorden er et godt valg. b) I toppunktet er $v(t) = 0$. c) Sæt tiden fra b) ind i $s(t)$. d) Løs andengradsligningen $s(t) = 0$. Kun den positive løsning giver mening. e) Sæt tiden fra d) ind i $v(t)$.

**Hint 2.** Bolden kastes op, dvs. modsat den positive retning, så $v_0$ bliver negativ. Toppunktet ligger på et negativt $s$.

**Hint 3.** a) Brug nedad som positiv og origo ved brøndkanten. b) Hvor lang tid af de $2{,}3\text{ s}$ bruger stenen faktisk på at falde?

**Hint 4.** Divider med $3{,}6$ for at gå fra km/h til m/s.

**Hint 5.** Vælg bevægelsesretningen som positiv. Så er $a$ negativ. b) Bilen holder stille, når $v(t) = 0$. c) Sæt tiden ind i $s(t)$.

**Hint 6.** Hvad ville der ske, hvis accelerationen var nul i toppunktet?

**Hint 7.** Se tabellen under *Fra målinger til fysik*. Procentvis afvigelse $= \dfrac{|\text{målt} - \text{tabel}|}{\text{tabel}} \cdot 100\ \%$.

</details>

<details>
<summary><strong>Løsninger</strong></summary>

**Løsning 1.**
a) Opad er positiv, origo ved jorden: $s_0 = 1{,}8\text{ m}$, $v_0 = 2{,}8\ \text{m/s}$, $a = -9{,}82\ \text{m/s}^2$.
$$s(t) = -4{,}91\ \tfrac{\text{m}}{\text{s}^2} \cdot t^2 + 2{,}8\ \tfrac{\text{m}}{\text{s}} \cdot t + 1{,}8\text{ m} \qquad v(t) = -9{,}82\ \tfrac{\text{m}}{\text{s}^2} \cdot t + 2{,}8\ \tfrac{\text{m}}{\text{s}}$$
b) $v(t) = 0 \Rightarrow t = \dfrac{2{,}8}{9{,}82}\ \text{s} = 0{,}29\text{ s}$
c) $s(0{,}285\text{ s}) = -4{,}91 \cdot 0{,}285^2 + 2{,}8 \cdot 0{,}285 + 1{,}8 = 2{,}20\text{ m}$. Bolden kommer $0{,}40\text{ m}$ over hånden.
d) $-4{,}91 \cdot t^2 + 2{,}8 \cdot t + 1{,}8 = 0$ giver $t = 0{,}95\text{ s}$ (den anden løsning, $t = -0{,}38\text{ s}$, giver ikke mening).
e) $v(0{,}954\text{ s}) = -9{,}82 \cdot 0{,}954 + 2{,}8 = -6{,}6\ \text{m/s}$. Bolden rammer jorden med $6{,}6\ \text{m/s}$ **nedad**.

![Grafer for s(t), v(t) og a(t) for bolden i opgave 1. s(t) er en parabel med toppunkt 2,20 m, v(t) er en ret linje gennem nul i toppunktet, og a(t) er konstant −9,82 m/s²](/img/kinematik/kast-s-v-a.svg)

**Løsning 2.** Nedad er positiv, origo i hånden: $s_0 = 0$, $v_0 = -2{,}8\ \text{m/s}$, $a = +9{,}82\ \text{m/s}^2$.
$v(t) = 9{,}82 \cdot t - 2{,}8 = 0$ giver igen $t = 0{,}29\text{ s}$.
$s(0{,}285\text{ s}) = 4{,}91 \cdot 0{,}285^2 - 2{,}8 \cdot 0{,}285 = -0{,}40\text{ m}$. Minus betyder **over** hånden, så toppunktet er $0{,}40\text{ m}$ over hånden, dvs. $2{,}20\text{ m}$ over jorden. Samme resultat.

**Løsning 3.**
a) Nedad er positiv, origo ved kanten: $s(t) = 4{,}91 \cdot t^2$, så $s(2{,}3\text{ s}) = 4{,}91 \cdot 2{,}3^2\text{ m} = 26\text{ m}$.
b) **Lidt mindre dyb.** En del af de $2{,}3\text{ s}$ går med, at lyden skal op (ca. $0{,}08\text{ s}$ for $26\text{ m}$). Stenen falder altså i kortere tid. Luftmodstanden bremser også stenen lidt.

**Løsning 4.**
a) $v = \dfrac{50}{3{,}6}\ \text{m/s} = 13{,}9\ \text{m/s}$
b) $s = v \cdot t = 13{,}9\ \text{m/s} \cdot 8{,}0\text{ s} = 111\text{ m}$
c) $s(t)$ er en ret linje med hældningen $13{,}9\ \text{m/s}$. $v(t)$ er en vandret linje i $13{,}9\ \text{m/s}$. $a(t)$ er nul hele tiden.

**Løsning 5.**
a) Bevægelsesretningen er positiv: $v_0 = +25\ \text{m/s}$ og $a = -6{,}0\ \text{m/s}^2$.
b) $v(t) = -6{,}0 \cdot t + 25 = 0 \Rightarrow t = \dfrac{25}{6{,}0}\ \text{s} = 4{,}2\text{ s}$
c) $s(4{,}17\text{ s}) = -\tfrac{1}{2} \cdot 6{,}0 \cdot 4{,}17^2 + 25 \cdot 4{,}17 = 52\text{ m}$

**Løsning 6.** Hastigheden er **nul** – bolden skifter fra at bevæge sig op til at bevæge
sig ned. Accelerationen er stadig **$9{,}82\ \text{m/s}^2$ nedad**, fordi tyngdekraften
stadig virker. Var accelerationen nul, ville bolden blive hængende i luften (Newtons 1. lov).

**Løsning 7.**
a) $g = -2 \cdot (-4{,}80\ \text{m/s}^2) = 9{,}60\ \text{m/s}^2$, $v_0 = 3{,}10\ \text{m/s}$, $y_0 = 1{,}20\text{ m}$.
b) $\dfrac{9{,}82 - 9{,}60}{9{,}82} \cdot 100\ \% = 2{,}2\ \%$. Mulige forklaringer: luftmodstand, unøjagtig kalibrering af målestokken, at bolden ikke bevæger sig i samme plan som målestokken, eller unøjagtige klik på boldens position.

</details>

## Sider om kinematik

| Side | Indhold |
|---|---|
| [Tennis og badminton – videoer]({{< relref "tennis_badminton" >}}) | Klassens egne optagelser af fald og skud til videoanalyse |
| [Videoanalyse]({{< relref "/docs/fysik/Metoder/videoanalyse" >}}) | Sådan laver du en videoanalyse (under Metoder) |
| [Videoanalyseprogrammet]({{< relref "/docs/fysik/Metoder/videoanalyseprogram" >}}) | Programmet i browseren |
