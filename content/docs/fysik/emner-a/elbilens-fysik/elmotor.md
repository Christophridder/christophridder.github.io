---
title: "Elmotoren"
weight: 1
---

**Niveau: Fysik A** · **Emne: Elbilens fysik** · **Bygger på: magnetiske felter og induktion**

> 📘 **Formelsamling:** Formlerne står i
> [formelsamlingen under Magnetisk felt]({{< relref "/docs/fysik/formelsamling" >}}#magnetisk-felt),
> [Induktion]({{< relref "/docs/fysik/formelsamling" >}}#induktion) og
> [Elektriske kredsløb]({{< relref "/docs/fysik/formelsamling" >}}#elektriske-kredsløb).

En elbil har ingen benzinmotor, men en **elmotor**, der laver elektrisk energi fra
batteriet om til bevægelse. Hele motoren bygger på to ting, du kender fra
[Magnetiske felter]({{< relref "/docs/fysik/emner-a/magnetiske-felter" >}}):

- **Laplace' lov:** En strøm i et magnetfelt mærker en kraft, $F = B \cdot I \cdot L$.
- **Induktion:** En ændring i fluxen giver en spænding,
  $\varepsilon = -N \cdot \dfrac{\Delta\Phi}{\Delta t}$
  (se [Induktion]({{< relref "/docs/fysik/emner-a/magnetiske-felter/induktion" >}})).

Den første giver motoren dens kraft. Den anden gør, at en motor også er en
**generator**, og den forklarer, hvorfor strømmen falder, når motoren kommer op i fart.

## De centrale formler

> **Kraft på én side af en spole** med $N$ vindinger:
> $$F = N \cdot B \cdot I \cdot L$$
>
> **Kraftmoment på en spole i et homogent felt:**
> $$M = N \cdot I \cdot A \cdot B \cdot \sin\theta$$
> - $M$ er kraftmomentet i newtonmeter, $[\text{N·m}]$
> - $N$ er antallet af vindinger, $I$ strømmen i $[\text{A}]$, $B$ feltet i $[\text{T}]$
> - $A$ er spolens areal i $[\text{m}^2]$
> - $\theta$ er vinklen mellem feltet $B$ og spolens **normal** (den samme vinkel som i fluxen $\Phi = B \cdot A \cdot \cos\theta$)
>
> **Modinduktion i en jævnstrømsmotor:**
> $$U = \varepsilon + R \cdot I \qquad \varepsilon = k \cdot \omega \qquad M = k \cdot I$$
> - $U$ er spændingen fra batteriet, $\varepsilon$ motorens modspænding, $R$ trådens resistans
> - $\omega$ er vinkelhastigheden i $[\text{rad/s}]$, og $k$ er en konstant for motoren
>
> **Mekanisk effekt:** $P = M \cdot \omega$ og omdrejningstal $n = \dfrac{\omega}{2\pi}$ (pr. sekund).

## Del 1 – Fra Laplace' lov til en kraft, der drejer

På siden om magnetiske felter lå lederen **lige** i feltet, og den blev skubbet til
siden. I en motor bøjer vi lederen til en **vinding** (en løkke), der sidder på en
**akse**, så den kan dreje rundt.

![En DC-motor i perspektiv. En rektangulær vinding af kobbertråd sidder på en akse mellem en nordpol til venstre og en sydpol til højre. Feltet B går mod højre. Strømmen løber bagud i den højre side og fremad i den venstre side. Kraften F på venstre side peger op, og kraften på højre side peger ned, så vindingen drejer med uret set forfra. Forrest på aksen sidder kommutatoren, en delt ring, med en kulbørste på hver side, der er forbundet til et batteri](/img/elmotor/dc-motor.svg)

Se på de to lange sider af vindingen. De står vinkelret på feltet, og strømmen løber
**modsat vej** i de to sider:

- I venstre side løber strømmen **ud af tavlen** (•, mod dig). Med højrehåndsreglen
  (tommelfinger $I$ mod dig, pegefinger $B$ mod højre) peger langefingeren **op**.
- I højre side løber strømmen **ind i tavlen** (×). Så peger kraften **ned**.
- De korte stykker for- og bagerst løber parallelt med feltet (eller er tilledninger)
  og giver ingen kraft, der drejer.

To lige store kræfter, der peger hver sin vej, men ikke langs samme linje, flytter
ikke spolen – de **drejer** den. Det kalder man et **kraftpar**.

> **Spole = mange vindinger.** En rigtig motor har ikke én vinding, men en **spole**
> med $N$ vindinger viklet af tynd, lakeret kobbertråd. Strømmen løber gennem alle
> vindingerne, så kraften på hver side bliver $N$ gange så stor:
> $F = N \cdot B \cdot I \cdot L$. Spolen vikles om en kerne af **jern**, fordi jernet
> (med sine domæner) gør feltet gennem spolen meget kraftigere.

> **Prøv selv at svare:**
> - Hvad sker der, hvis du vender batteriet? *Strømmen vender, begge kræfter vender, og
>   motoren drejer den anden vej.*
> - Hvad sker der, hvis du vender magneten, så N er til højre? *Feltet vender, og
>   motoren drejer også den anden vej. Vender du begge dele, drejer den samme vej som før.*

## Del 2 – Kraftmomentet: hvor godt drejer spolen?

Hvor godt en kraft kan dreje noget, afhænger både af kraften og af, **hvor langt fra
aksen** den virker. Tænk på en dør: Du skubber den nemmest op langt fra hængslerne.
Det måler man med **kraftmomentet** (på engelsk *torque*, på tysk *Drehmoment*):

$$M = F \cdot a$$

hvor **armen** $a$ er den vinkelrette afstand fra aksen til kraftens virkelinje.
Enheden er N·m.

![Spolen set fra enden i tre stillinger mellem en nordpol og en sydpol. Til venstre er spolen vandret: kraften op på venstre side og ned på højre side har den længste arm, og momentet er størst. I midten er spolen drejet 45 grader: kræfterne er de samme, men armen er kortere. Til højre er spolen lodret: kræfterne peger lige gennem aksen, armen er nul, og momentet er nul](/img/elmotor/sloejfe-moment.svg)

Kræfterne er **lige store** i alle tre stillinger – det er kun armen, der ændrer sig:

- **Vandret spole** ($\theta = 90°$): armen er halvdelen af spolens bredde $b$. Momentet
  er størst.
- **Drejet spole:** kræfterne peger stadig lodret, men virkelinjerne kommer tættere på
  aksen. Armen bliver $\tfrac{b}{2} \cdot \sin\theta$.
- **Lodret spole** ($\theta = 0°$): kræfterne peger lige gennem aksen. Armen er nul, og
  momentet er nul. Den stilling kaldes **dødpunktet**.

Lægger vi de to kræfter sammen, får vi

$$M = 2 \cdot F \cdot \frac{b}{2} \cdot \sin\theta = N \cdot B \cdot I \cdot L \cdot b \cdot \sin\theta = N \cdot I \cdot A \cdot B \cdot \sin\theta$$

fordi spolens areal er $A = L \cdot b$.

> **Bemærk koblingen til flux:** Momentet er **størst**, når fluxen gennem spolen er
> **nul** (spolen ligger langs feltet), og **nul**, når fluxen er **størst** (spolen står
> på tværs af feltet). Spolen drejer altså hele tiden hen mod den stilling, hvor der går
> mest flux igennem den.

> **Regneeksempel:** En spole har $N = 100$ vindinger og måler $5{,}0\ \text{cm} \times 4{,}0\ \text{cm}$.
> Den fører strømmen $I = 0{,}50$ A i et felt $B = 0{,}20$ T.
> Arealet er $A = 0{,}050 \cdot 0{,}040 = 2{,}0 \cdot 10^{-3}\ \text{m}^2$, og det
> største moment er
> $$M = 100 \cdot 0{,}50\ \text{A} \cdot 2{,}0 \cdot 10^{-3}\ \text{m}^2 \cdot 0{,}20\ \text{T} = 0{,}020\ \text{N·m}$$

## Del 3 – Kommutatoren: strømmen skal vende hver halve omgang

Der er et problem. Når spolen har passeret dødpunktet, er venstre og højre side byttet
om. Hvis strømmen bliver ved med at løbe samme vej i lederen, bliver den side, der før
blev skubbet op, nu skubbet op på den **forkerte** side af aksen – og motoren bremser.

Løsningen er **kommutatoren**: en ring, der er skåret over i to halvdele, og som sidder
på aksen og drejer med rundt. To **børster** af kul (grafit) står stille og slæber mod
ringen. Hver gang spolen passerer dødpunktet, skifter halvringene børste – og
**strømmen i spolen vender**.

![Tre billeder af spolen set fra enden. Til venstre starter side A til venstre med strømmen ud af tavlen og kraften op, og side B til højre med strømmen ind og kraften ned. I midten har spolen drejet en halv omgang med kommutator: halvringene har byttet børste, så nu løber strømmen ind i A, der er til højre, og kraften er stadig ned på højre side. Spolen drejer videre med uret. Til højre uden kommutator: A har stadig strømmen ud af tavlen, så højre side skubbes op, og spolen drejer tilbage mod uret](/img/elmotor/kommutator.svg)

Reglen er enkel: **Med kommutatoren løber strømmen altid ind i den side, der lige nu er
til højre.** Så får højre side altid kraften ned, og venstre side altid kraften op.

![Tre grafer af kraftmomentet som funktion af vinklen over to omgange. Øverst uden kommutator: en sinuskurve, der er lige meget positiv og negativ. I midten med kommutator: kurven er spejlet op, så den altid er positiv, men den går ned til nul hver halve omgang ved dødpunkterne. Nederst tre spoler forskudt 60 grader: momentet er næsten konstant](/img/elmotor/moment-graf.svg)

- **Uden kommutator** er momentet lige meget positivt og negativt. Motoren vipper frem
  og tilbage.
- **Med kommutator** er momentet altid positivt, men det går ned til nul i dødpunkterne.
  En motor med kun én spole kan derfor gå i stå lige der.
- **Med flere spoler**, der sidder forskudt på aksen, er der altid en spole, der
  trækker godt. Kommutatoren er så delt i flere stykker. Det er sådan, en rigtig
  DC-motor (fx i en akkuboremaskine eller en modelbil) ser ud.

Se filmen. Den bygger motoren op fra en enkelt vinding til en rigtig DC-motor med
flere spoler (på engelsk: *coil* = spole, *brush* = børste, *armature* = anker):

{{< yt id="CWulQ1ZSE3c" >}}

## Del 4 – Modinduktion: motoren er også en generator

Her kommer induktionen ind. Når spolen drejer i magnetfeltet, ændrer **fluxen** sig hele
tiden. Så siger Faradays lov, at der induceres en **spænding** i spolen – præcis som i
en generator. Motoren *er* en generator, mens den kører!

Lenz' lov fortæller, hvilken vej spændingen vender: den **modvirker** det, der skaber
den. Det, der skaber den, er strømmen fra batteriet. Derfor kaldes den
**modspændingen** eller **modinduktionen** $\varepsilon$ (på engelsk *back-EMF*, på
tysk *Gegen-EMK*).

![Til venstre et kredsløb med et batteri U, en modstand R for trådens resistans og motoren M, der virker som en modspænding epsilon. Under kredsløbet står U = epsilon + R gange I. Til højre en graf over opstarten af en 12 volt-motor: modspændingen vokser fra 0 mod knap 11 volt, mens strømmen falder fra 15 ampere til 1,5 ampere](/img/elmotor/modinduktion.svg)

Modspændingen er større, jo hurtigere motoren drejer: $\varepsilon = k \cdot \omega$.
Spændingen fra batteriet skal både "presse" strømmen gennem trådens resistans og
overvinde modspændingen:

$$U = \varepsilon + R \cdot I \qquad\Longrightarrow\qquad I = \frac{U - \varepsilon}{R}$$

Det forklarer motorens opførsel:

- **Ved start** står motoren stille, så $\varepsilon = 0$. Strømmen er kun begrænset af
  den lille resistans: $I = U/R$. Den er **stor**!
- **Når motoren kommer op i fart**, vokser $\varepsilon$, og strømmen **falder**.
- **Ubelastet** kører motoren næsten så hurtigt, at $\varepsilon = U$. Så går der næsten
  ingen strøm.
- **Belaster du motoren** (fx en bakke), går den langsommere. Så falder $\varepsilon$,
  strømmen stiger, og momentet $M = k \cdot I$ stiger. Motoren regulerer sig selv.

> **Regneeksempel:** En 12 V-motor har resistansen $R = 0{,}80\ \Omega$.
> - Startstrøm: $I = \dfrac{12\ \text{V}}{0{,}80\ \Omega} = 15$ A.
> - Ved fuld fart måles $I = 1{,}5$ A. Modspændingen er
>   $\varepsilon = U - R \cdot I = 12 - 0{,}80 \cdot 1{,}5 = 10{,}8$ V.
> - Effekten fra batteriet er $U \cdot I = 18$ W. Varmetabet i tråden er
>   $R \cdot I^2 = 1{,}8$ W. Resten, $\varepsilon \cdot I = 16{,}2$ W, bliver til mekanisk
>   arbejde. Nyttevirkningen er $\eta = \dfrac{16{,}2}{18} = 90\ \%$.

**Hvorfor brænder en motor af, når den sidder fast?** Fordi $\varepsilon = 0$, så den
store startstrøm bliver ved med at løbe, og al effekten bliver til varme ($R \cdot I^2$)
i tråden.

> **For de skarpe – hvorfor samme $k$?** Gang $U = \varepsilon + R I$ med $I$:
> $$U \cdot I = R \cdot I^2 + \varepsilon \cdot I$$
> Effekten fra batteriet går til varme ($R I^2$) og til mekanisk effekt ($\varepsilon I$).
> Den mekaniske effekt er også $P = M \cdot \omega$. Altså er
> $M \cdot \omega = \varepsilon \cdot I = k \cdot \omega \cdot I$, så $M = k \cdot I$.
> Det er **energibevarelse**, der binder Laplace' lov (kraften) og Faradays lov
> (modspændingen) sammen. For en enkelt spole med kommutator er $k = \tfrac{2}{\pi} N B A$
> i gennemsnit over en omgang.

### Regenerativ bremsning

Hvad sker der, hvis bilen kører ned ad bakke, og hjulene driver motoren **hurtigere**,
end batteriet selv kan? Så bliver $\varepsilon > U$, og $I = \dfrac{U - \varepsilon}{R}$
bliver **negativ**: strømmen løber den anden vej og **lader batteriet op**. Motoren er
blevet en generator, og bilens bevægelsesenergi bliver til kemisk energi i batteriet.
Samtidig vender kraften på spolen og **bremser** bilen (Lenz' lov igen). En elbil
bremser derfor det meste med motoren, og bremseklodserne bliver næsten ikke slidt.

## Del 5 – Elbilens motor: drejefelt i stedet for børster

DC-motoren med kommutator har nogle ulemper, som er alvorlige i en bil med 100–300 kW:

- Kulbørsterne **slides** og skal skiftes.
- Der kommer **gnister** og varmetab, hvor børsterne slæber mod ringen.
- Spolerne sidder på den **roterende** del. Det er svært at køle dem.

Løsningen er at vende motoren om: Spolerne sidder fast i den yderste del, **statoren**
(den står stille), og den inderste del, **rotoren**, drejer. Nu skal strømmen ikke
gennem børster. I stedet skifter **elektronik** strømmen i spolerne, så **feltet**
drejer rundt – et **drejefelt**.

### Trefaset strøm giver et drejefelt

Batteriet leverer jævnstrøm. En **vekselretter** (inverter) laver den om til tre
vekselstrømme, der er forskudt en tredjedel periode (120°) i forhold til hinanden.
Hver strøm går til sin spole, og spolerne sidder 120° fra hinanden rundt i statoren.

![Til venstre tre sinusformede strømme i spole 1, 2 og 3, forskudt 120 grader. Ved tiden t1 er strømmen i spole 1 størst, ved t3 er strømmen i spole 2 størst. Til højre statoren set fra enden med tre spolepar 120 grader fra hinanden. Det samlede magnetfelt B er tegnet ved t1, t2 og t3: det peger mod spole 1, så skråt op og så mod spole 2. Feltet drejer rundt mod uret og har samme styrke hele tiden](/img/elmotor/drejefelt.svg)

- Ved $t_1$ er strømmen i spole 1 størst, så feltet peger langs spole 1.
- Lidt senere er strømmen i spole 2 størst, så feltet peger langs spole 2.
- Feltet **drejer** rundt med samme styrke hele tiden – uden at noget bevæger sig.
  Med ét spolepar pr. fase drejer feltet én omgang pr. periode.

Med $p$ polpar (spolesæt) pr. fase drejer feltet langsommere, og omdrejningstallet
pr. minut bliver

$$n = \frac{60 \cdot f}{p}$$

Vekselretteren styrer bilens fart ved at ændre **frekvensen** $f$, og
motorkraften ved at ændre **strømstyrken**.

> **For de skarpe:** Lægger man de tre spolers felter sammen som vektorer, er det samlede
> felt $\tfrac{3}{2}$ gange det største felt fra én spole – og det har samme længde hele
> tiden. Prøv selv at tjekke det ved $t_1$: spole 1 giver $1$, og spole 2 og 3 giver hver
> $-\tfrac{1}{2}$ langs akser, der peger 120° væk.

### To slags motorer i elbiler

![To tværsnit af elbilmotorer med en stator med spoler yderst. Til venstre en synkronmotor: rotoren er en permanent magnet med en nordpol og en sydpol, og nordpolen følger drejefeltet B. Til højre en induktionsmotor: rotoren har stænger af metal rundt i kanten. I stængerne på den ene side løber den inducerede strøm ud af tavlen, på den anden side ind i tavlen](/img/elmotor/rotorer.svg)

| | Synkronmotor med permanente magneter | Induktionsmotor (asynkronmotor) |
|---|---|---|
| Rotoren | Permanente magneter (neodym) | Stænger af aluminium eller kobber, kortsluttet i enderne ("egernbur") |
| Hvorfor drejer den? | Rotorens nordpol trækkes efter drejefeltet | Drejefeltet **inducerer** strømme i stængerne, og Laplace-kraften trækker dem med |
| Fart | Drejer **i takt** med feltet | Drejer lidt **langsommere** end feltet (slip) |
| Fordele | Højest nyttevirkning, lille og let | Ingen sjældne jordarter, billig og robust |
| Eksempler | De fleste nye elbiler | Teslas første Model S (2012) |

**Synkronmotoren** er den mest udbredte i nye elbiler. Den bruger magneter af neodym, et
af de sjældne jordartsmetaller. Nogle bilfabrikanter bruger i stedet en rotor med
elektromagneter, der får strøm, for at slippe for de sjældne jordarter.

**Induktionsmotoren** er smart, fordi rotoren ikke får strøm udefra. Drejefeltet
glider hen over stængerne. Så ændres fluxen gennem rotoren, og der induceres strømme i
stængerne (Faraday). Strømmene ligger i et magnetfelt og mærker en kraft (Laplace), der
trækker rotoren med rundt (Lenz: rotoren prøver at "indhente" feltet, så fluxændringen
bliver mindre). Rotoren kan aldrig helt nå op på feltets omdrejningstal – for så ville
fluxen ikke længere ændre sig, og der ville ikke være nogen strøm og ingen kraft.

> **Historie:** Induktionsmotoren blev opfundet af **Nikola Tesla** (patent 1888) og
> omtrent samtidig af italieneren **Galileo Ferraris**. Bilfirmaet Tesla er opkaldt
> efter ham.

Se filmen om induktionsmotoren (på engelsk: *rotating magnetic field* = drejefelt,
*squirrel cage* = egernbur, *slip* = slip):

{{< yt id="AQqyGNOP_3o" >}}

### Elmotoren i tal

- **Nyttevirkning:** En elbilmotor har typisk over 90 % i sit bedste arbejdsområde.
  En benzinmotor når typisk kun 25–40 % i sit bedste punkt.
- **Moment fra start:** En elmotor giver sit største moment helt fra stilstand. Derfor
  accelererer elbiler så hurtigt.
- **Ét gear:** Elmotoren kan dreje op til ca. 15 000–20 000 omdrejninger pr. minut. Den
  har derfor kun ét fast gear (typisk omkring 9:1 til 12:1) og ingen gearkasse.

## Opgaver

1. **Kraft og moment på en spole.** En rektangulær spole har $N = 50$ vindinger. De to
   sider, der står vinkelret på feltet, er $L = 4{,}0$ cm lange, og spolen er
   $b = 3{,}0$ cm bred. Spolen fører strømmen $I = 2{,}0$ A i et felt $B = 0{,}25$ T.
   - a) Beregn kraften på én af de lange sider.
   - b) Beregn det største kraftmoment på spolen.
   - c) Beregn momentet, når $\theta = 30°$.
   - d) Hvordan står spolen i forhold til feltet, når momentet er nul? Hvad er fluxen så?
2. **Kommutatoren.** Forklar med dine egne ord og en tegning med × og •, hvorfor en
   DC-motor skal have en kommutator. Hvorfor har en rigtig motor flere spoler?
3. **Modinduktion.** En jævnstrømsmotor sluttes til $U = 24$ V. Trådens resistans er
   $R = 0{,}60\ \Omega$.
   - a) Beregn startstrømmen.
   - b) Ved fuld fart er strømmen $2{,}5$ A. Beregn modspændingen.
   - c) Beregn den tilførte effekt, varmetabet og den mekaniske effekt. Hvad er
     nyttevirkningen?
   - d) Motoren kører med 3600 omdrejninger pr. minut. Bestem $k$ og kraftmomentet, og
     tjek at $M \cdot \omega$ giver den mekaniske effekt.
   - e) Forklar, hvad der sker med strømmen, hvis motoren pludselig skal trække en
     tungere last.
4. **Elbilmotoren.** En elbils motor kan højst yde $150$ kW og højst give momentet
   $310$ N·m.
   - a) Ved hvilket omdrejningstal kan motoren levere både det største moment og den
     største effekt? (Brug $P = M \cdot \omega$.)
   - b) Bilen har gearingen $11{,}5 : 1$ (motoren drejer 11,5 gange for hver gang hjulet
     drejer én gang), og hjulets radius er $0{,}34$ m. Hvor hurtigt drejer motoren, når
     bilen kører $100$ km/h?
   - c) Ved start er momentet på hjulene (uden tab) $11{,}5$ gange motorens moment. Beregn
     trækkraften fra hjulene og bilens acceleration, hvis den vejer $1800$ kg.
5. **Drejefelt.** En synkronmotor har $p = 4$ polpar. Hvilken frekvens skal
   vekselretteren lave, for at motoren drejer $15\,000$ omdrejninger pr. minut? Hvor
   hurtigt ville en motor med ét polpar dreje på elnettets $50$ Hz?
6. **Regenerativ bremsning.** En elbil på $1800$ kg bremser fra $90$ km/h til
   stilstand. $70\ \%$ af den kinetiske energi kommer tilbage på batteriet.
   - a) Hvor meget energi kommer tilbage? Angiv svaret i både J og kWh.
   - b) Bilen bruger $15$ kWh pr. $100$ km. Hvor langt kan den køre på den energi?
7. **Diskussion – induktionsmotoren.** Forklar ud fra Faradays lov, hvorfor rotoren i
   en induktionsmotor altid drejer lidt langsommere end drejefeltet. Hvad sker der med
   strømmen i rotoren, hvis bilen kører op ad bakke, og rotoren bliver bremset lidt?

> **Facit:**
> Opg. 1: a) $F = 50 \cdot 0{,}25 \cdot 2{,}0 \cdot 0{,}040 = 1{,}0$ N.
> b) $A = 0{,}040 \cdot 0{,}030 = 1{,}2 \cdot 10^{-3}\ \text{m}^2$, $M = 50 \cdot 2{,}0 \cdot 1{,}2 \cdot 10^{-3} \cdot 0{,}25 = 0{,}030$ N·m.
> c) $M = 0{,}030 \cdot \sin 30° = 0{,}015$ N·m.
> d) Spolen står på tværs af feltet (normalen langs $B$), og fluxen er størst: $\Phi = B \cdot A = 3{,}0 \cdot 10^{-4}$ Wb.
>
> Opg. 3: a) $I = \dfrac{24}{0{,}60} = 40$ A.
> b) $\varepsilon = 24 - 0{,}60 \cdot 2{,}5 = 22{,}5$ V.
> c) $P_{\text{ind}} = 24 \cdot 2{,}5 = 60$ W, tab $= 0{,}60 \cdot 2{,}5^2 = 3{,}75$ W, $P_{\text{mek}} = 22{,}5 \cdot 2{,}5 = 56$ W, $\eta = \dfrac{56{,}25}{60} = 94\ \%$.
> d) $\omega = 2\pi \cdot \dfrac{3600}{60} = 377$ rad/s, $k = \dfrac{22{,}5}{377} = 0{,}060$ V·s, $M = k \cdot I = 0{,}15$ N·m, og $M \cdot \omega = 0{,}149 \cdot 377 = 56$ W ✓.
> e) Motoren går langsommere, $\varepsilon$ falder, så strømmen og dermed momentet stiger.
>
> Opg. 4: a) $\omega = \dfrac{150\,000}{310} = 484$ rad/s, $n = \dfrac{484 \cdot 60}{2\pi} \approx 4{,}6 \cdot 10^{3}$ omdr./min.
> b) $\omega_{\text{hjul}} = \dfrac{27{,}8}{0{,}34} = 81{,}7$ rad/s, $\omega_{\text{motor}} = 11{,}5 \cdot 81{,}7 = 940$ rad/s, $n \approx 9{,}0 \cdot 10^{3}$ omdr./min.
> c) $M_{\text{hjul}} = 11{,}5 \cdot 310 = 3565$ N·m, $F = \dfrac{3565}{0{,}34} = 1{,}05 \cdot 10^{4}$ N, $a = \dfrac{1{,}05 \cdot 10^{4}}{1800} = 5{,}8\ \text{m/s}^2$.
>
> Opg. 5: $f = \dfrac{n \cdot p}{60} = \dfrac{15\,000 \cdot 4}{60} = 1000$ Hz. Med ét polpar og 50 Hz: $n = 60 \cdot 50 = 3000$ omdr./min.
>
> Opg. 6: a) $E_{\text{kin}} = \tfrac{1}{2} \cdot 1800 \cdot 25^2 = 5{,}6 \cdot 10^{5}$ J, og $70\ \%$ er $3{,}9 \cdot 10^{5}$ J $= 0{,}11$ kWh.
> b) $\dfrac{0{,}11\ \text{kWh}}{0{,}15\ \text{kWh/km}} \approx 0{,}7$ km.

## Det skal du kunne efter forløbet

- Forklare med Laplace' lov og højrehåndsreglen, hvorfor en strømførende spole i et
  magnetfelt drejer.
- Bruge kraftmomentet $M = F \cdot a$ og $M = N \cdot I \cdot A \cdot B \cdot \sin\theta$, og
  forklare, hvorfor momentet er nul i dødpunktet.
- Forklare kommutatorens rolle i en DC-motor.
- Forklare modinduktionen med Faradays og Lenz' lov, og bruge $U = \varepsilon + R \cdot I$.
- Forklare, hvorfor startstrømmen er stor, og hvordan regenerativ bremsning virker.
- Forklare, hvordan trefaset strøm giver et drejefelt, og forskellen på en synkronmotor
  og en induktionsmotor.
