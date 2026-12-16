---
title: "Magnetiske felter"
weight: 7
bookCollapseSection: true
aliases:
  - /docs/fysik/emner-a/elektriske-og-magnetiske-felter/magnetisk-felt/
---


**Niveau: Fysik A** · **Emne: Magnetiske felter** · **Eksperiment: strømvægt (Laplace)**

> 📘 **Formelsamling:** Alle formlerne til B-felter står samlet i
> [formelsamlingen under Magnetisk felt]({{< relref "/docs/fysik/formelsamling" >}}#magnetisk-felt).

Forløbet behandler magneter og hvor magnetismen kommer fra, det magnetiske felt,
kraften på en strømførende leder (**Laplace' lov**), kraften på en bevægelig ladning
(**Lorentzkraften**) og feltet omkring en strømførende leder. Emnet er svært, fordi
kræfterne står **vinkelret** på både strøm/fart og felt – derfor er
retningsbestemmelsen lige så vigtig som formlerne.

## De centrale formler

Der er to kraftlove, og de er to sider af samme sag.

<div style="display:flex; flex-wrap:wrap; gap:1rem; align-items:center;">
<div style="flex:1 1 22rem; min-width:0;">

> **Laplace' lov – kraft på en strømførende leder:**
> $$F = B \cdot I \cdot L$$
> - $F$ er kraften på lederen i newton, $[\text{N}]$
> - $B$ er magnetfeltet i tesla, $[\text{T}]$
> - $I$ er strømmen i ampere, $[\text{A}]$
> - $L$ er længden af den del af lederen, der er **i feltet**, i meter, $[\text{m}]$
>
> Gælder, når strømmen står vinkelret på feltet. Ellers: $F = B \cdot I \cdot L \cdot \sin\theta$.

> **Lorentzkraften – kraft på en bevægelig ladning:**
> $$F = q \cdot v \cdot B$$
> - $q$ er ladningen i coulomb, $[\text{C}]$
> - $v$ er farten i meter pr. sekund, $[\text{m/s}]$
>
> Gælder, når farten står vinkelret på feltet. Ellers: $F = q \cdot v \cdot B \cdot \sin\theta$.

</div>
<div style="flex:0 1 15rem; text-align:center;">
<img src="/img/magnetiske-felter/hoejrehaandsreglen-lille.svg" alt="Højrehåndsreglen: tommelfingeren (v eller I) mod højre, pegefingeren (B) ind i tavlen langs det blå gitter, og langefingeren (F) opad" style="width:100%;">
<br><small>Højrehåndsreglen – <a href="#kryds-og-prik">se forklaringen</a></small>
</div>
</div>

En strøm *er* ladninger i bevægelse – så Laplace' lov er bare Lorentzkraften på alle
elektronerne i lederen lagt sammen.

> **Ladning i cirkelbane (Lorentzkraft = centripetalkraft):**
> $$q \cdot v \cdot B = \frac{m \cdot v^2}{r} \quad\Longrightarrow\quad r = \frac{m \cdot v}{q \cdot B}$$
>
> **Feltet omkring en lang, lige leder:**
> $$B = \frac{\mu_0 \cdot I}{2\pi \cdot r} \qquad \mu_0 = 4\pi \cdot 10^{-7}\ \text{T·m/A}$$
>
> **Højrehåndsreglen (tre fingre, positiv ladning/strøm):**
> tommelfinger = strøm/fart, pegefinger = magnetfelt **B**, langefinger = kraft
> **F**. For en elektron vender kraften modsat.

Magnetfeltets styrke $B$ måles i **tesla (T)**, og $1\ \text{T} = 1\ \text{N/(A·m)}$.
Jordens magnetfelt er omkring $5 \cdot 10^{-5}$ T, en køleskabsmagnet ca. 5 mT, og en
MR-scanner 1,5–3 T.

## Del 1 – Magneter og magnetfeltet

Et magnetfelt omgiver permanente magneter og strømførende ledere. En magnet har altid
to poler: **nord (N)** og **syd (S)**. Ens poler frastøder hinanden, og forskellige
poler tiltrækker hinanden.

**Feltlinjerne** løber uden for magneten fra nordpol mod sydpol og viser feltets
retning. Hvor linjerne ligger tæt, er feltet stærkt. Mellem polerne på en
hesteskomagnet er feltet næsten **homogent** – lige stort og ensrettet.

![Feltlinjer omkring en stangmagnet. Linjerne går ud fra nordpolen (rød) og bøjer rundt og ind i sydpolen (blå). Tæt ved polerne ligger linjerne tættest](/img/magnetiske-felter/stangmagnet.svg)

To ting, du skal holde fast i:
- Feltet har en **retning** (det er en vektor).
- Magnetkraften virker kun på **bevægede** ladninger og på **strøm** – ikke på en
  ladning, der ligger stille.

> **Prøv selv at svare:**
> - Du knækker en stangmagnet midt over. Hvad får du? *To nye magneter – hver med
>   både N og S. Man har aldrig fundet en pol alene.*
> - Kompassets N-pol peger mod nord. Hvilken magnetisk pol ligger så ved
>   Nordpolen? *En magnetisk **sydpol** – modsatte poler tiltrækker hinanden.*

Se filmen. Læg mærke til, hvordan han bruger højrehåndsreglen – det skal vi bruge i
Del 4 og 5:

{{< yt id="dFT7-_s0jh0" >}}

## Del 2 – Hvor kommer magnetismen fra?

Alle magnetfelter skabes af **ladninger i bevægelse**. I et atom er det elektronerne.
Men elektronen har også en anden egenskab, der hedder **spin**: elektronen er i sig
selv en lille magnet, med **spin op** eller **spin ned**.

![Til venstre to elektroner med spin op og spin ned. I midten et par elektroner med modsat spin, som ophæver hinanden. Til højre jerns fem 3d-orbitaler: én med et par og fire med kun én elektron, så jern har fire uparrede elektroner](/img/magnetiske-felter/spin.svg)

- To elektroner i samme orbital har altid **modsat spin**. Deres små magnetfelter
  **ophæver hinanden**.
- I de fleste stoffer sidder næsten alle elektroner i par. Derfor er træ, vand og
  plastik ikke magnetiske.
- **Jern** har elektronkonfigurationen $[\text{Ar}]\ 3d^6\ 4s^2$. De seks
  3d-elektroner fordeler sig, så der er **4 uparrede** elektroner. Hvert jernatom er
  derfor en lille magnet.

> **Spin er en kvanteegenskab.** Elektronen drejer ikke bogstaveligt rundt om sig
> selv – men den opfører sig som en lille magnet, og det er nok for os.

## Del 3 – Domæner: når atommagneterne retter ind

Uparrede elektroner er ikke nok. I **jern, kobolt og nikkel** vil naboatomernes spin
gerne pege **samme vej**. Et område, hvor alle atommagneterne peger samme vej, kaldes
et **domæne** (typisk fra µm til mm stort).

![Til venstre umagnetiseret jern: mange domæner med pile, der peger i alle retninger. Til højre jern i et ydre magnetfelt B mod højre: alle pile peger mod højre](/img/magnetiske-felter/domaener.svg)

- **Umagnetiseret jern:** Domænerne peger hver sin vej og ophæver hinanden.
- **I et ydre felt:** De domæner, der peger med feltet, **vokser** på bekostning af de
  andre. Jernet bliver magnetisk.
- **Blødt jern** "glemmer" det igen, når feltet fjernes. En **permanent magnet**
  (stål, neodym-magneter) beholder ordenen.
- **Varme ødelægger ordenen.** Over **Curie-temperaturen** er stoffet ikke længere
  magnetisk. For jern er den 770 °C, for nikkel 358 °C og for kobolt 1115 °C.

> Det er **ikke** magnetkraften mellem atomerne, der retter dem ind – den er alt for
> svag. Det er en kvanteeffekt, der hænger sammen med Pauli-princippet.

## Del 4 – Laplace' lov: kraften på en strømførende leder

En leder med strømmen $I$ og længden $L$ i et felt $B$ påvirkes af kraften

$$F = B \cdot I \cdot L$$

(når strøm og felt er vinkelrette).

![En vandret leder med strømmen I mod højre ligger i et magnetfelt, der peger ind i tavlen. Kraften F på lederen peger opad. L er længden af lederen inde i feltet](/img/magnetiske-felter/laplace-leder.svg)

**Retningen** findes med højrehåndsreglen: peg tommelfingeren langs strømmen,
pegefingeren langs feltet – så peger langefingeren langs kraften. Kraften står altså
vinkelret på *både* strøm og felt.

![Højrehåndsreglen tegnet som tre pile, der står vinkelret på hinanden: tommelfingeren (v eller I) mod højre, pegefingeren (B) ind i tavlen og langefingeren (F) opad](/img/magnetiske-felter/hoejrehaandsreglen.svg)

Pegefingeren peger **ind i tavlen** – langs det blå gitter, væk fra dig. Den ligger
altså ikke fladt på tavlen i 45°; den står vinkelret på både tommelfinger og langefinger.

### Sådan tegner man B-felter: × og • {#kryds-og-prik}

På tavlen og i opgaver står magnetfeltet som regel vinkelret på tavlen. Man kan ikke
tegne en pil, der går ind i tavlen, så man bruger to symboler. Tænk på en pil (som
fra en bue):

- **× × ×** betyder, at feltet peger **ind i tavlen**. Du ser pilen **bagfra** – fjerene
  danner et kryds.
- **• • •** (ofte tegnet som ⊙) betyder, at feltet peger **ud af tavlen**, mod dig. Du ser
  pilen **forfra** – spidsen er en prik.

![Fire felter. Til venstre et felt af krydser, B ind i tavlen: du ser pilen bagfra. Dernæst et felt af prikker, B ud af tavlen: du ser pilen forfra. Til højre en proton, der bevæger sig mod højre i et krydsfelt og får kraften op, og en elektron, der bevæger sig mod højre i et krydsfelt og får kraften ned](/img/magnetiske-felter/kryds-og-prik.svg)

**Sådan bruger du højrehåndsreglen på en tegning:**

1. Peg **tommelfingeren** langs farten $v$ (eller strømmen $I$) – den ligger i tavlens plan.
2. Drej hånden, så **pegefingeren** peger langs $B$:
   - ×-felt: pegefingeren peger **ind i tavlen** (væk fra dig).
   - •-felt: pegefingeren peger **ud af tavlen** (mod dig).
3. Bøj **langefingeren** vinkelret på de to andre. Den ligger nu i tavlens plan og
   viser kraften $F$ på en **positiv** ladning.

**Elektroner er omvendt.** Elektronen har negativ ladning, så kraften peger **modsat**
af det, højrehåndsreglen viser. Find kraften som for en positiv ladning, og vend den
om. (Du kan også bruge venstre hånd – den giver direkte den modsatte retning.)

Det samme gælder strøm i en ledning: Strømretningen $I$ er defineret som den vej, en
positiv ladning ville løbe, så her bruger du altid **højre** hånd med tommelfingeren
langs $I$ – selvom det i virkeligheden er elektroner, der bevæger sig den anden vej.

> **Regneeksempel:** En leder på $L = 0{,}15$ m fører strømmen $I = 3{,}0$ A
> vinkelret på et felt $B = 0{,}40$ T. Kraften er
> $F = 0{,}40 \cdot 3{,}0 \cdot 0{,}15 = 0{,}18$ N.

Det er præcis denne kraft, der får en **elektromotor** til at dreje –  det skal vi bruge senere 
til emnet elbilens fysik.

## Del 5 – Lorentzkraften: bevægelig ladning og cirkelbevægelse

Da en strøm er ladninger i bevægelse, må en enkelt ladning $q$ med farten $v$
også mærke en kraft – **Lorentzkraften**:

$$F = q \cdot v \cdot B$$

![En positiv ladning bevæger sig med farten v mod højre i et magnetfelt, der peger ind i tavlen. Lorentzkraften F peger opad](/img/magnetiske-felter/lorentz-ladning.svg)

Retningen finder du med den samme højrehåndsregel – tommelfingeren peger nu langs
farten $v$. For en **elektron** (negativ) vender kraften **modsat**.

> **Prøv selv at svare:**
> - En proton bevæger sig mod højre, og feltet peger ind i tavlen (×). Hvilken vej
>   er kraften? *Op.*
> - En elektron bevæger sig mod højre, og feltet peger ud af tavlen (•). Hvilken vej
>   er kraften? *Også op. En proton ville få kraften ned, men elektronen er negativ.*

Det specielle: kraften står altid **vinkelret på farten**. En kraft vinkelret på
bevægelsen ændrer kun retningen, ikke farten – det er jo netop en
**centripetalkraft**. En ladning, der flyver vinkelret ind i et homogent felt,
løber derfor i en **cirkel**:

$$q \cdot v \cdot B = \frac{m \cdot v^2}{r} \quad\Longrightarrow\quad r = \frac{m \cdot v}{q \cdot B}$$

Her møder magnetfeltet cirkelbevægelsen fra mekanikken. Det er princippet bag
massespektrometre, og det er forklaringen på **nordlys**: ladede partikler fra
Solen fanges i Jordens magnetfelt og spiraler ned mod polerne.

## Del 6 – Magnetfeltet omkring en strømførende leder

I 1820 opdagede **H.C. Ørsted**, at en strøm i en ledning kan dreje en kompasnål.
Strømmen laver altså selv et magnetfelt.

- Feltlinjerne er **cirkler** omkring lederen.
- **Højrehåndsgrebet:** Tag om lederen med højre hånd, så tommelfingeren peger
  langs strømmen. Så krummer fingrene i feltets retning.
- Feltet bliver stærkere, jo større strømmen er, og svagere, jo længere du er fra
  lederen:

$$B = \frac{\mu_0 \cdot I}{2\pi \cdot r}$$

hvor $r$ er afstanden fra lederen, og $\mu_0 = 4\pi \cdot 10^{-7}\ \text{T·m/A}$
(så $\dfrac{\mu_0}{2\pi} = 2{,}0 \cdot 10^{-7}\ \text{T·m/A}$). Dobbelt afstand giver
halvt felt.

![Set ovenfra: strømmen går ud af tavlen. Feltlinjerne er cirkler omkring lederen og går mod uret. Et kompas under lederen peger med nordenden mod højre, langs feltlinjen](/img/magnetiske-felter/felt-om-leder.svg)

Filmen er på engelsk (*wire* = ledning, *current* = strøm). Læg mærke til, hvad der
sker med to parallelle ledere:

{{< yt id="nfSJ62mzKyY" >}}

## Del 7 – Eksperiment: strømvægt

**Formål:** Eftervise Laplace' lov $F = B \cdot I \cdot L$ og bestemme feltstyrken $B$.

![Strømvægten set fra siden. En U-formet magnet med nordpolen til venstre og sydpolen til højre står på en elektronisk vægt. Mellem polerne går feltet B mod højre. Lederen ses fra enden midt mellem polerne med strømmen ud af tavlen. Den hænger i et stativ og rører ikke magneten. Kraften på lederen er opad, og kraften på magneten er lige så stor og nedad, så vægten viser mere](/img/magnetiske-felter/stroemvaegt.svg)

### Sådan virker det

- Magneten står på en **vægt**. Lederen hænger i et **stativ** midt mellem polerne og
  **rører ikke** magneten.
- Når der går strøm, får lederen kraften $F = B \cdot I \cdot L$ (her opad).
- **Newtons 3. lov:** Magneten får en lige så stor kraft den modsatte vej (her nedad).
  Den kraft kan vægten mærke.
- Vægten viser en masse $\Delta m$, så kraften er $F = \Delta m \cdot g$.
- Vender du strømmen, vender kraften – og vægten viser **mindre**.

### Gennemførelse
- Nulstil (tarér) vægten uden strøm.
- Mål vægtens udslag $\Delta m$ for forskellige strømstyrker $I$ ved fast længde $L$.
- Regn hvert udslag om til en kraft: $F = \Delta m \cdot g$ (husk gram → kg).

### Databehandling (Excel)
- Plot $F$ mod $I$. Sammenhængen er lineær gennem $(0,0)$, fordi
  $F = (B \cdot L) \cdot I$. Hældningen er $B \cdot L$ → bestem $B$.
- Eventuelt gentages med forskellig effektiv længde $L$.

> **Regneeksempel:** Feltet er $B = 0{,}080$ T, $5{,}0$ cm af lederen er i feltet, og
> strømmen er $2{,}5$ A.
> $F = 0{,}080\ \text{T} \cdot 2{,}5\ \text{A} \cdot 0{,}050\ \text{m} = 1{,}0 \cdot 10^{-2}\ \text{N}$.
> Vægten viser $\Delta m = \dfrac{F}{g} = \dfrac{1{,}0 \cdot 10^{-2}\ \text{N}}{9{,}82\ \text{m/s}^2} = 1{,}0 \cdot 10^{-3}\ \text{kg} = 1{,}0\ \text{g}$ mere.

> **Prøverelevant:** Hold analysen i Excel. Forsøget er samtidig et flot forvarsel
> til elektromotoren i elbil-forløbet.

## Opgaver

1. En leder på $0{,}25$ m fører en strøm på $4{,}0$ A vinkelret på et homogent
   felt med $B = 0{,}30$ T. Bestem kraften på lederen, og angiv dens retning med
   højrehåndsreglen, hvis strømmen går mod højre og feltet ind i tavlen.
2. En elektron flyver vinkelret ind i et felt $B = 0{,}020$ T med farten
   $v = 5{,}9 \cdot 10^{6}$ m/s (samme fart som efter $100$ V-accelerationen på siden om
   [elektriske felter]({{< relref "/docs/fysik/emner-a/elektriske-felter" >}})). Bestem radius i dens cirkelbane.
3. **Kombineret – ladet partikel i Jordens magnetfelt.** I Van Allen-bælterne
   omkring Jorden – samme rumområde, som satellitter passerer – fanges ladede
   partikler i Jordens magnetfelt. En proton bevæger sig vinkelret på et felt
   $B = 5{,}0 \cdot 10^{-5}$ T med farten $v = 1{,}0 \cdot 10^{6}$ m/s, og
   magnetkraften leverer centripetalkraften.
   - a) Vis, at banens radius er $r = \dfrac{m \cdot v}{q \cdot B}$, og beregn den.
   - b) Bestem omløbstiden $T$, og vis, at den er **uafhængig** af farten.
   - *Givet:* $m_{\text{proton}} = 1{,}67 \cdot 10^{-27}$ kg,
     $q = 1{,}602 \cdot 10^{-19}$ C.
4. **Diskussion:** Forklar ud fra $F = q v B$, hvorfor en magnetkraft aldrig kan
   ændre en ladnings fart (kun dens retning) – og hvad det betyder for partiklens
   kinetiske energi.
5. **Strømvægt.** I en strømvægt er $4{,}0$ cm af lederen i feltet. Med strømmen
   $3{,}0$ A viser vægten $0{,}55$ g mere end uden strøm.
   - a) Beregn kraften på lederen.
   - b) Bestem feltet $B$ mellem polerne.
   - c) Hvad viser vægten, hvis strømmen vendes?
6. **Kompas ved et strømkabel.** Et lodret kabel fører en jævnstrøm på $10$ A opad.
   Jordens magnetfelt er ca. $5{,}0 \cdot 10^{-5}$ T.
   - a) Beregn kablets felt $5{,}0$ cm fra kablet, og sammenlign med Jordens felt.
   - b) Går feltlinjerne med eller mod uret, når du ser ovenfra?
   - c) Hvor langt fra kablet er dets felt kun 10 % af Jordens felt?

> **Facit:** Opg. 1: $F = 0{,}30 \cdot 4{,}0 \cdot 0{,}25 = 0{,}30$ N, opad.
> Opg. 2: $r = \dfrac{9{,}11 \cdot 10^{-31} \cdot 5{,}9 \cdot 10^{6}}{1{,}602 \cdot 10^{-19} \cdot 0{,}020} \approx 1{,}7 \cdot 10^{-3}$ m (ca. 1,7 mm).
> Opg. 3: $r \approx 2{,}1 \cdot 10^{2}$ m, og $T = \dfrac{2\pi m}{qB} \approx 1{,}3 \cdot 10^{-3}$ s (uafhængig af $v$, da $v$ går ud).
> Opg. 5: a) $F = 0{,}55 \cdot 10^{-3} \cdot 9{,}82 = 5{,}4 \cdot 10^{-3}$ N. b) $B = \dfrac{F}{I \cdot L} = \dfrac{5{,}4 \cdot 10^{-3}}{3{,}0 \cdot 0{,}040} = 0{,}045$ T. c) $0{,}55$ g **mindre** end uden strøm.
> Opg. 6: a) $B = \dfrac{4\pi \cdot 10^{-7} \cdot 10}{2\pi \cdot 0{,}050} = 4{,}0 \cdot 10^{-5}$ T – næsten lige så stort som Jordens felt, så kompasset drejer tydeligt. b) Mod uret. c) $r = \dfrac{2{,}0 \cdot 10^{-7} \cdot 10}{5{,}0 \cdot 10^{-6}} = 0{,}40$ m.

## Det skal du kunne efter forløbet

- Beskrive et magnetfelt og dets retning, og kende enheden tesla.
- Forklare med spin og domæner, hvorfor jern kan blive magnetisk – og hvorfor de
  fleste stoffer ikke kan.
- Bruge **Laplace' lov** $F = B \cdot I \cdot L$ for en strømførende leder og finde
  retningen med højrehåndsreglen.
- Bruge **Lorentzkraften** $F = q \cdot v \cdot B$ for en bevægelig ladning.
- Forklare, at en ladning vinkelret på et felt løber i en cirkel, og bruge
  $r = m v / (q B)$.
- Bruge $B = \dfrac{\mu_0 \cdot I}{2\pi \cdot r}$ og højrehåndsgrebet for feltet
  omkring en leder.
- Bestemme $B$ eksperimentelt med strømvægten.

## Sider om magnetiske felter

| Side | Indhold |
|---|---|
| [Induktion]({{< relref "induktion" >}}) | Magnetisk flux, Faradays induktionslov, Lenz' lov, generatoren og regenerativ bremsning |
