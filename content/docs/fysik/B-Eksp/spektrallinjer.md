---
title: "Spektrallinjer med goniometer"
weight: 10
pdf: "pdfs/spektrallinjer.pdf"
pdf_ny_fane: true
---

**Niveau: Fysik B (opgave 3: Fysik A)** · **Emne: Atomfysik – spektrallinjer** · **Udstyr: goniometer, gitter, spektrallamper**

## Formål

Mål bølgelængden af spektrallinjer med et gitter og et goniometer, og sammenlign med Databogen og med Bohrs model af brintatomet. I databogen står der tal for mange lamper. Kik på hydrogen, kviksølv, natrium og neon. 

**Sådan arbejder I:** I skal lære at aflæse goniometeret det er en del af denne her metode. Derefter vælger hver gruppe **én** af de tre opgaver og forbereder et kort oplæg for de andre: opstilling, én aflæsning forklaret, resultater og afvigelse i %, forklar så til sidst fejlkilderne og nøjagtighedn af dit resultat.

| Opgave | Indhold | Hvad skal man |
|---|---|---|
| 1 | Brintlampen (dihydrogen): mål Balmerlinjerne + Bohrs model regnet teoretisk | identificere linjerne, forstå orden |
| 2 | Ukendt lampe | bestemme et par linjer meget nøjagtigt for at kunne identificere en ukendt lampe |
| 3 | Natriumlampe med mange ordener og graf | A |

{{% hint danger %}}
**Sikkerhed:** Spektrallamperne kører på høj spænding og bliver meget varme. Sluk, før du flytter en lampe, og rør ikke røret.
{{% /hint %}}

## Metode

### Goniometer

<figure style="float:right; width:34%; margin:0 0 1em 1em">
<img src="/img/spektrallinjer/goniometer-foto.jpg" alt="Goniometer med brintlampe" style="width:100%">
<figcaption>Goniometer med brintlampe og gitter (600 streger/mm).</figcaption>
</figure>

Et goniometer er en meget præcis vinkelmåler:

- **Spalte og kollimator:** Lyset fra lampen går ind gennem en smal spalte. Kollimatoren gør lyset parallelt, så det rammer gitteret som én stråle.
- **Gitteret** står midt på drejeskiven, **vinkelret** på strålen. Det bøjer hver farve sin egen vinkel $\theta$ ud til begge sider:
$$d \cdot \sin(\theta) = n \cdot \lambda \qquad \text{hvor } d = \frac{1\ \text{mm}}{\text{streger pr. mm}}$$
- **Kikkerten** med trådkors drejes rundt om gitteret. Du stiller trådkorset midt på en linje og aflæser vinklen på gradskiven.

<div style="clear:both"></div>

<img src="/img/spektrallinjer/goniometer-oppefra.svg" alt="Goniometer der ikke kan nulstilles" width="48%"> <img src="/img/spektrallinjer/goniometer-nulstillet.svg" alt="Goniometer der kan nulstilles" width="48%">

**Nogle af vores goniometre kan nulstilles, andre kan ikke.** Find ud af, hvilken type du har. Mål under alle omstændigheder **samme linje på begge sider**: $v_v$ (venstre) og $v_h$ (højre). Vinklen mellem dem er $2\theta$.

#### Nonius: decimaler på vinklen

Gradskiven har kun streger for hele grader. Den lille skala ved siden af (noniussen) giver decimalen:

1. Find **0-stregen på noniussen**. Hele grader = hovedskalaens streg lige **før** 0-stregen.
2. Find den noniusstreg, der **flugter bedst** med en streg på hovedskalaen. Dens nummer er **tiendedelen**.

![Nonius-aflæsning: 157,4°](/img/spektrallinjer/nonius-aflaesning.svg)

Det virker, fordi 10 noniusstreger fylder 9° på hovedskalaen. Hver noniusstreg er altså 0,1° kortere end en grad, og forskydningen vokser med 0,1° pr. streg, indtil to streger flugter.

{{% hint info %}}
Tjek jeres egen nonius: Har den **30** streger, og er hovedskalaen i **halve** grader, er hver streg $\tfrac{1}{60}°$ = 1 bueminut. Så er aflæsningen fx $157{,}5° + 12' = 157{,}7°$.
{{% /hint %}}

#### Hvis dit goniometer kan nulstilles

Stil trådkorset på den direkte stråle (0. orden), og sæt skalaen til 0°. Aflæs vinklen fra 0° ud til linjen på hver side. Står der fx 336,8°, er vinklen $360° - 336{,}8° = 23{,}2°$. Så er

$$\theta = \frac{\theta_v + \theta_h}{2}$$

Eksempel (turkis linje, 600 streger/mm): $\theta_h = 16{,}5°$ og $\theta_v = 16{,}8°$ giver $\theta = 16{,}65°$ og $\lambda = 477{,}5$ nm. At de to sider er forskellige, viser, at gitteret står lidt skævt. Gennemsnittet retter det meste af fejlen.

#### Hvis dit goniometer ikke kan nulstilles (det fælder mange!)

Den direkte stråle står så ved en tilfældig vinkel $v_0$, fx 357,8°. Brug **ikke** $\dfrac{v_v + v_h}{2}$. Brug forskellen:

$$\Delta = |v_h - v_v| \qquad \text{hvis } \Delta > 180° \text{ så } \Delta = 360° - \Delta \qquad \theta = \frac{\Delta}{2}$$

Reglen med 360° klarer det tilfælde, hvor skalaen passerer 0°/360° mellem de to linjer. Vinklen $2\theta$ mellem linjerne er altid under 180°, så et $\Delta$ over 180° betyder, at du har målt "den lange vej rundt".

| Linje | $v_v$ (°) | $v_h$ (°) | $\lvert v_h - v_v\rvert$ (°) | $\Delta$ (°) | $\theta$ (°) | $\lambda$ (nm) |
|---|---|---|---|---|---|---|
| rød | 21,0 | 334,6 | 313,6 | **46,4** | 23,2 | 656,6 |
| turkis | 195,5 | 161,6 | 33,9 | 33,9 | 16,95 | 485,9 |

Rød linje: $313{,}6° > 180°$, så $\Delta = 360° - 313{,}6° = 46{,}4°$. Den passerede 0°.

**Excel** (dansk; $v_v$ i B, $v_h$ i C, $d$ i meter i celle `H1`):

- $\theta$ i D3: `=MIN(ABS(C3-B3);360-ABS(C3-B3))/2`
- $\lambda$ i nm i E3: `=$H$1*SIN(RADIANER(D3))*1E9`

<details>
<summary><strong>Python: θ og λ fra aflæsningerne</strong></summary>

```python
import numpy as np

d = 1e-3/600                      # m (600 streger pr. mm)
vv = np.array([21.0, 195.5])      # venstre aflæsning (°)
vh = np.array([334.6, 161.6])     # højre aflæsning (°)

D = np.abs(vh - vv)
D = np.where(D > 180, 360 - D, D) # erstatter vinkel af 0°/360°
theta = D/2
lam = d*np.sin(np.radians(theta))
print(np.round(lam*1e9, 1), "nm")
```

</details>

{{% hint info %}}
**Gode råd**
- Skub lampen helt hen til spalten. Gør spalten så smal, at linjerne er skarpe, og stil kikkerten skarpt på den direkte stråle først. 
- Sørg for at det er mørk i lokalet især de blå linjer er svært at se 
- Kik lige på linjerne lidt længere ud på spektret, nogle gange så er der kun en lille del af linjen som er synlig så skal du lige tirette vinklen. 
- Brug kun linjer af **samme orden** på begge sider.
- **Kontrol:** Aflæs også $v_0$. Så skal $\theta$ til venstre og til højre (samme 360-regel) være næsten ens. Ellers står gitteret skævt.
- Usikkerheden (BC) kan du finde ved at tænke på de enkelte aflæsninger.  Med $\pm 0{,}1°$ på hver aflæsning bliver usikkerheden på $\lambda$ ca. $\pm 2$ nm (600 streger/mm).
- A-niveau: prøv at vise at usikkeheden på en måling på $\pm 0,1°$ giver en usikkerhed på ca $\pm 2$ nm i bølgelængden
{{% /hint %}}

## Opgave 1 – Hydrogenspektret og Bohrs model 

**a) Eksperiment.** Gitter med **600 streger/mm**. Find mindst 3 linjer i 1. orden (rød, turkis, blå, evt. den svage violette).

| Farve | $v_v$ (°) | $v_h$ (°) | $\theta$ (°) | $\lambda_{\text{målt}}$ (nm) | $\lambda_{\text{Databog}}$ (nm) | Afvigelse (%) |
|---|---|---|---|---|---|---|
|blå | |$\quad$ | | | | |
| turkis|$\quad$ | | | | | |
| | | | |$\quad$ | | |
| | | $\quad$| | | | |

Afvigelse: $\dfrac{\lambda_{\text{målt}} - \lambda_{\text{Databog}}}{\lambda_{\text{Databog}}} \cdot 100\ \%$

**b) Teori: Balmerlinjerne fra Bohrs model.** Energiniveauerne i hydrogen er:

$$E_n = -\frac{h \cdot c \cdot R}{n^2} = -\frac{13{,}606\ \text{eV}}{n^2}, \qquad \Delta E = E_n - E_2, \qquad \lambda = \frac{h \cdot c}{\Delta E}$$

med $R = 1{,}0974 \cdot 10^{7}\ \text{m}^{-1}$, $h = 6{,}626 \cdot 10^{-34}\ \text{J·s}$, $c = 2{,}998 \cdot 10^{8}\ \text{m/s}$ og $1\ \text{eV} = 1{,}602 \cdot 10^{-19}\ \text{J}$.

<img src="/img/spektrallinjer/balmer-niveauer.svg" alt="Energiniveauer i brint og Balmerserien" width="72%">

| Overgang | $\Delta E$ (J) | $\Delta E$ (eV) | $\lambda_{\text{teori}}$ (nm) | $\lambda_{\text{målt}}$ fra a) (nm) |
|---|---|---|---|---|
| 3 → 2 | | | | |
| 4 → 2 | | | | |
| 5 → 2 | | | | |
| 6 → 2 | | | | |

Excel: $E_n$ i eV: `=-13,606/A3^2`. Med $\Delta E$ i eV er $\lambda$ i nm: `=1239,84/C3`.

<details>
<summary><strong>Python: Balmerlinjerne</strong></summary>

```python
from scipy.constants import c, h, e, Rydberg

E2 = -h*c*Rydberg/2**2
for n in range(3, 8):
    En = -h*c*Rydberg/n**2
    dE = En - E2
    lam = h*c/dE
    print(f"{n} → 2:  ΔE = {dE:.3e} J = {dE/e:.3f} eV   λ = {lam*1e9:.1f} nm")
```

</details>

**Til oplægget:** Hvorfor ser man et linjespektrum og ikke et kontinuert spektrum? Hvorfor blev Balmerserien opdaget før Lymanserien (spring ned til $n = 1$)?

## Opgave 2 – Ukendt lampe målt meget nøjagtigt

Brug samme opstilling som i opgave 1 med den ukendte lampe. Det svære er at bestemme linjerne **så nøjagtigt som muligt**, så I kan skelne gassens linjer fra hinanden i Databogen.

- Brug **noniussen** på hver aflæsning.
- Mål hver linje **3 gange**, og skift gerne til en ny person, der aflæser. Brug gennemsnittet og spredningen.
- Mål også linjen i **2. orden**, hvis den kan ses. Her er vinklen større, så $\pm 0{,}1°$ giver kun ca. halvt så stor usikkerhed på $\lambda$.
- Find gassen ved at sammenligne med Databogen. Passer **alle** jeres linjer med samme gas inden for usikkerheden?

| Farve | $n$ | $\theta_1$ (°) | $\theta_2$ (°) | $\theta_3$ (°) | $\bar\theta$ (°) | $\lambda_{\text{målt}}$ (nm) | $\lambda_{\text{Databog}}$ (nm) |
|---|---|---|---|---|---|---|---|
| |$\quad$ | | | | | | |
| | $\quad$| | | | | | |
| | $\quad$| | | | | | |
| | |$\quad$ | | | | | |

Excel: Du antager at ordet "**Farve**" står i celle A1 så beregnes gennemsnit `=MIDDEL(B3:B3)` og spredning `=STDAFV(B3:B3)`.

Spredningen angives i $\pm 0,2$ hvis spredningen er plus minus 0,2

**Til oplægget:** Hvor nøjagtigt kunne I bestemme $\lambda$? Hvorfor giver 2. orden en mindre usikkerhed end 1. orden?

## Opgave 3 – Natrium med mange ordener (A)

Natriumlampen har én kraftig gul linje (egentlig en dobbeltlinje). Lad lampen varme op i 5–10 min.

1. Brug et gitter med **100 streger/mm**. Nu kommer der mange ordener.
2. Mål $v_v$ og $v_h$ for den gule linje i så mange ordener $n = 1, 2, 3, \ldots$ som muligt, og beregn $\theta$ for hver.
3. Lav en graf med $n$ på x-aksen og $d \cdot \sin(\theta)$ på y-aksen. Ifølge $d \cdot \sin(\theta) = n \cdot \lambda$ er **hældningen lig med $\lambda$**.
4. Brug en lineær tendenslinje **uden** at tvinge den gennem (0,0). Skæringen $b$ viser en systematisk fejl, fx et gitter der står lidt skævt.

| $n$ | $v_v$ (°) | $v_h$ (°) | $\theta$ (°) | $d \cdot \sin(\theta)$ (nm) |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |

Excel: $\lambda$ = hældning: `=HÆLDNING(E3:E8;A3:A8)`, eller "Tilføj tendenslinje → Lineær → Vis ligning". Se også [Lineær regression]({{< relref "/docs/fysik/Metoder/lineaer-regression" >}}).

<details>
<summary><strong>Python: graf og hældning</strong></summary>

```python
import numpy as np
import matplotlib.pyplot as plt

d = 1e-3/100                                     # m (100 streger pr. mm)
n = np.array([1, 2, 3, 4, 5, 6])
theta = np.array([3.4, 6.8, 10.2, 13.6, 17.1, 20.7])  # skift til dine θ (°)

y = d*np.sin(np.radians(theta))*1e9              # nm
a, b = np.polyfit(n, y, 1)
print(f"λ = {a:.1f} nm,  b = {b:.1f} nm")

plt.plot(n, y, "o")
plt.plot(n, a*n + b)
plt.xlabel("Orden n")
plt.ylabel("d·sin(θ) (nm)")
plt.show()
```

</details>

**Til oplægget:** Hvorfor giver hældningen en mere præcis $\lambda$ end én enkelt måling? Sammenlign med Databogens 589,0 nm og 589,6 nm.

Hvis I skal fremlægge for hinanden så lav en præsentation med nogle gode slides .. husk at tage billeder af opstillingen som kommer med i den!! 

## Til journalen

Brug skabelonen [Journal (kort)]({{< relref "/docs/nat/journal-kort" >}}).
