---
title: "Elektronvolt"
weight: 1
---

**Niveau: Fysik B** · **Emne: Atomfysik** · **1 modul**

Når man arbejder med atomer, elektroner og fotoner, er energierne så små, at joule
bliver en upraktisk enhed. I stedet bruger man **elektronvolt**, eV.

## Definition

**1 eV er den energi, en partikel med ladningen $e$ (fx en elektron eller en proton)
optager, når den gennemløber en spændingsforskel på 1 V.**

Sammenhængen kommer fra formlen for den energi, en ladning $Q$ optager, når den
gennemløber spændingsforskellen $U$:

$$E = Q \cdot U$$

Med $Q = e = 1{,}602176634 \cdot 10^{-19}\ \text{C}$ og $U = 1\ \text{V}$ får du

$$1\ \text{eV} = 1{,}602176634 \cdot 10^{-19}\ \text{C} \cdot 1\ \text{V} = 1{,}602 \cdot 10^{-19}\ \text{J}$$

Det virker, fordi enhederne passer sammen: $\text{J} = \text{C} \cdot \text{V}$.

## eV eller aJ? Begge dele bruges

I nyere eksamensopgaver står energier ofte i **attojoule**, aJ, i stedet for eV.
*Atto* er SI-præfikset for $10^{-18}$, så aJ er bare joule med et præfiks – ligesom
nm er meter med et præfiks.

{{< hint warning >}}

**Husk de tre omregninger**

$$1\ \text{aJ} = 10^{-18}\ \text{J}$$

$$1\ \text{eV} = 0{,}1602\ \text{aJ} \qquad\qquad 1\ \text{aJ} = 6{,}242\ \text{eV}$$

Eksempel: ionisering af hydrogen kræver $13{,}6\ \text{eV} = 13{,}6 \cdot 0{,}1602\ \text{aJ} = 2{,}18\ \text{aJ}$.
{{< /hint >}}

De to enheder er næsten lige store i forhold til atomernes energier: et energiniveau
ligger typisk på nogle få eV – eller på nogle tiendedele aJ. Fordelen ved aJ er, at du
kan regne direkte med $h$ og $c$ i SI-enheder uden at omregne fra eV.

**Omregning:**

| Fra | Til | Sådan |
|---|---|---|
| eV | J | gang med $1{,}602 \cdot 10^{-19}$ |
| J | eV | divider med $1{,}602 \cdot 10^{-19}$ |
| keV, MeV, GeV | eV | $10^3$, $10^6$, $10^9$ |
| eV | aJ | gang med $0{,}1602$ |
| aJ | eV | gang med $6{,}242$ (eller divider med $0{,}1602$) |
| aJ | J | gang med $10^{-18}$ |

> **Eksempel:** En elektron accelereres gennem en spændingsforskel på $100$ V.
> Den optager energien $E = 100\ \text{eV}$. I joule er det
> $E = 100 \cdot 1{,}602 \cdot 10^{-19}\ \text{J} = 1{,}602 \cdot 10^{-17}\ \text{J}$.
> Elektronen starter i hvile, så al energien bliver til kinetisk energi:
> $$v = \sqrt{\frac{2E}{m_e}} = \sqrt{\frac{2 \cdot 1{,}602 \cdot 10^{-17}\ \text{J}}{9{,}109 \cdot 10^{-31}\ \text{kg}}} = 5{,}93 \cdot 10^{6}\ \text{m/s}$$
> Det er ca. 2 % af lysets fart.

## Simulering: partikel mellem to plader

Vælg en spændingsforskel og send en elektron eller en proton af sted. Læg mærke til,
at de to partikler får **samme energi i eV**, men meget forskellig fart.

{{< sim elektronvolt.html 560 >}}

## Hvor møder du elektronvolt?

| Eksempel | Energi | I aJ |
|---|---|---|
| Foton af rødt lys (650 nm) | ca. $1{,}9$ eV | ca. $0{,}30$ aJ |
| Foton af blåt lys (450 nm) | ca. $2{,}8$ eV | ca. $0{,}45$ aJ |
| Ionisering af et hydrogenatom | $13{,}6$ eV | $2{,}18$ aJ |
| Røntgenfoton hos tandlægen | ca. $60\,000$ eV $= 60$ keV | ca. $9{,}6 \cdot 10^{3}$ aJ |
| Alfapartikel fra radioaktivt henfald | ca. $5$ MeV | ca. $8 \cdot 10^{5}$ aJ |
| Protoner i LHC ved CERN | $6{,}8$ TeV $= 6{,}8 \cdot 10^{12}$ eV | ca. $1{,}1 \cdot 10^{12}$ aJ |

## Opgaver

### Opgave 1: Fart ved 1 eV

Beregn farten af en elektron og en proton, der hver har den kinetiske energi $1$ eV.
Hvorfor er der så stor forskel?

### Opgave 2: Masse i energienheder

Brug Einsteins formel $E = m \cdot c^2$ til at regne elektronens og protonens masse
om til energi. Vis, at

$$m_p = 938{,}27\ \frac{\text{MeV}}{c^2} \qquad m_e = 0{,}511\ \frac{\text{MeV}}{c^2}$$

### Opgave 3: Hydrogenatomet

Det kræver $13{,}6$ eV at rive elektronen løs fra et hydrogenatom.

a) Omregn $13{,}6$ eV til joule og til aJ.

b) Hvilken spændingsforskel skal en elektron gennemløbe for at få netop denne energi?

### Opgave 4: Magnesium i attojoule

I et energiniveaudiagram for magnesium ligger niveauet A $0{,}4346$ aJ over grundtilstanden.

a) Omregn energien til eV.

b) Beregn bølgelængden af den foton, der udsendes, når atomet falder fra A til grundtilstanden.
Hvilket område af spektret er det?

## Hints

**1)** Sæt $E = 1{,}602 \cdot 10^{-19}$ J lig med $\tfrac{1}{2} m v^2$ og isolér $v$.
Massen står i [formelsamlingen]({{< relref "/docs/fysik/formelsamling" >}}).

**2)** Regn $E = m \cdot c^2$ ud i joule, og omregn til eV. Divider til sidst med $10^6$ for at få MeV.

**3b)** Brug definitionen af eV direkte.

**4b)** Regn i SI: $E = 0{,}4346 \cdot 10^{-18}$ J, og brug $E = \dfrac{h \cdot c}{\lambda}$.

## Løsninger

**1)** $v = \sqrt{\dfrac{2E}{m}}$

- Elektron: $v = \sqrt{\dfrac{2 \cdot 1{,}602 \cdot 10^{-19}\ \text{J}}{9{,}109 \cdot 10^{-31}\ \text{kg}}} = 5{,}93 \cdot 10^{5}\ \text{m/s}$
- Proton: $v = \sqrt{\dfrac{2 \cdot 1{,}602 \cdot 10^{-19}\ \text{J}}{1{,}673 \cdot 10^{-27}\ \text{kg}}} = 1{,}38 \cdot 10^{4}\ \text{m/s}$

Protonen er $1836$ gange tungere. Ved samme energi er farten derfor
$\sqrt{1836} \approx 43$ gange mindre.

**2)** Med $c = 2{,}998 \cdot 10^8$ m/s:

- Proton: $E = 1{,}6726 \cdot 10^{-27}\ \text{kg} \cdot (2{,}998 \cdot 10^8\ \text{m/s})^2 = 1{,}5033 \cdot 10^{-10}\ \text{J}$.
  I eV: $\dfrac{1{,}5033 \cdot 10^{-10}}{1{,}602 \cdot 10^{-19}} = 9{,}383 \cdot 10^{8}\ \text{eV} = 938{,}3$ MeV.
- Elektron: $E = 9{,}109 \cdot 10^{-31}\ \text{kg} \cdot (2{,}998 \cdot 10^8\ \text{m/s})^2 = 8{,}187 \cdot 10^{-14}\ \text{J}$.
  I eV: $\dfrac{8{,}187 \cdot 10^{-14}}{1{,}602 \cdot 10^{-19}} = 5{,}11 \cdot 10^{5}\ \text{eV} = 0{,}511$ MeV.

Derfor skriver man masserne som $938{,}27\ \text{MeV}/c^2$ og $0{,}511\ \text{MeV}/c^2$.

**3a)** $13{,}6 \cdot 1{,}602 \cdot 10^{-19}\ \text{J} = 2{,}18 \cdot 10^{-18}\ \text{J} = 2{,}18\ \text{aJ}$

**3b)** $U = 13{,}6$ V. En elektron, der gennemløber $1$ V, får $1$ eV, så $13{,}6$ V giver $13{,}6$ eV.

**4a)** $0{,}4346\ \text{aJ} \cdot 6{,}242\ \dfrac{\text{eV}}{\text{aJ}} = 2{,}713\ \text{eV}$

**4b)** $\lambda = \dfrac{h \cdot c}{E} = \dfrac{6{,}626 \cdot 10^{-34}\ \text{J·s} \cdot 2{,}998 \cdot 10^{8}\ \text{m/s}}{0{,}4346 \cdot 10^{-18}\ \text{J}} = 4{,}571 \cdot 10^{-7}\ \text{m} = 457{,}1\ \text{nm}$ – blåviolet lys.
