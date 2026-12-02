---
title: "Markdown og LaTeX"
weight: 5
---

# Markdown og LaTeX – opslagsside til rapporten

I en Jupyter-notebook kan du skrive hele rapporten ét sted: tekst og formler i **Markdown-celler** og beregninger og grafer i **kodeceller**. Det virker på samme måde i Jupyter (i browseren) og i VSCodium.

**Indhold:** [Markdown-celler](#markdown-celler--sådan-gør-du) · [Overskrifter](#overskrifter) · [Tekst](#fed-kursiv-og-linjeskift) · [Lister](#lister) · [Links og billeder](#links-og-billeder) · [Tabeller](#tabeller) · [Kode og citater](#kode-og-citater) · [Formler](#formler-med-latex--det-grundlæggende) · [LaTeX-oversigt](#latex-oversigt) · [Græske bogstaver](#græske-bogstaver) · [Enheder og decimalkomma](#enheder-og-decimalkomma) · [Flere linjer](#flere-linjer-under-hinanden) · [Kemi](#kemi) · [Færdige formler](#færdige-formler-til-at-kopiere) · [Fejl](#typiske-latex-fejl) · [Eksport](#eksport-til-pdf-og-html)

## Markdown-celler – sådan gør du

| | Jupyter (browser) | VSCodium |
|---|---|---|
| Lav en Markdown-celle | Vælg **Markdown** i menuen øverst, eller tryk **Esc** og så **M** | Klik **+ Markdown**, eller tryk **Esc** og så **M** |
| Tilbage til kode | **Esc** og så **Y** | **Esc** og så **Y** |
| Vis den færdige tekst | **Shift + Enter** | **Shift + Enter** (eller ✓ øverst i cellen) |
| Ret i teksten igen | Dobbeltklik på cellen | Dobbeltklik på cellen |

**Almindelige `.md`-filer i VSCodium:** Lav en fil, der ender på `.md`, fx `noter.md`. Tryk **Ctrl + Shift + V** (Mac: **Cmd + Shift + V**) for at se den færdige tekst, eller **Ctrl + K** og så **V** for at se den ved siden af koden. Formler med `$ … $` virker også her.

## Overskrifter

```markdown
# Rapport: Bestemmelse af tyngdeaccelerationen
## Formål
### Teori
#### Mindre overskrift
```

Antallet af `#` bestemmer niveauet. Husk **mellemrum** efter `#`.

> **Tip:** I Jupyter og VSCodium dukker overskrifterne op i indholdsfortegnelsen (*Table of Contents* / *Outline*), så du hurtigt kan hoppe rundt i rapporten.

## Fed, kursiv og linjeskift

```markdown
**fed tekst**
*kursiv tekst*
***fed og kursiv***
~~gennemstreget~~
`kode` eller filnavne som `data.xlsx`
```

**Linjeskift:** Én tom linje mellem to linjer giver et nyt afsnit. Et enkelt linjeskift uden tom linje bliver ignoreret. Vil du have en ny linje uden tom linje imellem, så skriv `<br>` til sidst på linjen.

**Vandret streg** (fx mellem afsnit):

```markdown
---
```

**Farvet tekst** – to muligheder:

```markdown
<span style="color:red">Vigtigt!</span>
$\color{red}{\text{Vigtigt!}}$
```

HTML-udgaven virker i Jupyter, men ikke altid i VSCodium. LaTeX-udgaven virker begge steder.

## Lister

```markdown
- Stativ
- Lod (50 g)
- Stopur
    - indrykket punkt (4 mellemrum foran)

1. Hæng loddet op.
2. Træk det 5 cm ned.
3. Mål tiden for 10 svingninger.
```

Du behøver ikke selv nummerere korrekt – `1.` på alle linjer giver også 1, 2, 3.

## Links og billeder

```markdown
[Klik her](https://www.dr.dk)

![Forsøgsopstilling](opstilling.jpg)
![Forsøgsopstilling](billeder/opstilling.jpg)
```

- Billedet skal ligge i **samme mappe** som notebooken (eller i en undermappe, fx `billeder/`).
- Undgå mellemrum og æøå i filnavnet: `opstilling.jpg` – ikke `min opstilling.JPG`.
- I Jupyter kan du også **trække billedet ind** i en Markdown-celle. Så bliver det gemt inde i selve notebook-filen.

**Bestem størrelsen** med HTML:

```html
<img src="opstilling.jpg" width="400">
```

**En graf fra Python ind i rapporten:** Det nemmeste er at lade kodecellen med `plt.show()` stå – grafen vises lige under den. Vil du bruge den andre steder, så gem den med `plt.savefig("graf.png", dpi=300)`.

## Tabeller

```markdown
| t / s | s / m |
|-------|-------|
| 0,0   | 0,00  |
| 0,5   | 1,23  |
| 1,0   | 4,91  |
```

| t / s | s / m |
|-------|-------|
| 0,0   | 0,00  |
| 0,5   | 1,23  |
| 1,0   | 4,91  |

- Stregerne behøver ikke stå lige under hinanden.
- Skriv `:---:` for at centrere en søjle og `---:` for at højrestille.
- Du kan bruge formler i cellerne: `| $\Delta t$ / s |`.
- Store tabeller laver du nemmere med pandas i en kodecelle (se [Print og f-strings]({{< relref "/docs/python/snippets/print-fstrings#pæne-tabeller-med-lige-brede-søjler" >}})).

## Kode og citater

Vis kode som tekst (den bliver ikke kørt) med tre backticks:

````markdown
```python
for i in range(5):
    print(i)
```
````

Backtick (`` ` ``) finder du på dansk tastatur med **Shift** og tasten med accenten ´ (til venstre for Backspace) – tryk derefter mellemrum.

**Citat eller bemærkning:**

```markdown
> Alle målinger er foretaget ved stuetemperatur.
```

## Formler med LaTeX – det grundlæggende

| Skriv | Resultat | Bruges til |
|---|---|---|
| `$E = m \cdot c^2$` | formlen inde i teksten | Formler midt i en sætning |
| `$$E = m \cdot c^2$$` | formlen centreret på sin egen linje | Vigtige formler |

**Eksempel i en Markdown-celle:**

```markdown
Den kinetiske energi er $E_{kin} = \frac{1}{2} \cdot m \cdot v^2$, hvor $m$ er massen og $v$ er farten.

$$
E_{kin} = \frac{1}{2} \cdot m \cdot v^2
$$
```

Giver:

Den kinetiske energi er $E_{kin} = \frac{1}{2} \cdot m \cdot v^2$, hvor $m$ er massen og $v$ er farten.

$$
E_{kin} = \frac{1}{2} \cdot m \cdot v^2
$$

{{% hint info %}}
**Tre regler, der løser de fleste problemer:**

1. Alt, der skal stå hævet eller sænket, og som er **mere end ét tegn**, skal i krøllede parenteser: `10^{-19}`, ikke `10^-19`.
2. Kommandoer starter med **backslash** `\`: `\cdot`, `\frac`, `\Delta`.
3. Ord og enheder skrives med `\text{…}` eller `\mathrm{…}`, ellers bliver de kursive og mister mellemrummene.
{{% /hint %}}

## LaTeX-oversigt

### Hævet, sænket, brøker og rødder

| Skriv | Resultat |
|---|---|
| `x^2` | $x^2$ |
| `10^{-3}` | $10^{-3}$ |
| `v_0` | $v_0$ |
| `E_{kin}` | $E_{kin}$ |
| `E_{\text{kin}}` | $E_{\text{kin}}$ (lodret skrift, mere korrekt) |
| `x_1^2` | $x_1^2$ |
| `\frac{a}{b}` | $\frac{a}{b}$ |
| `\dfrac{a}{b}` | $\dfrac{a}{b}$ (større brøk inde i tekst) |
| `\sqrt{x}` | $\sqrt{x}$ |
| `\sqrt[3]{x}` | $\sqrt[3]{x}$ |
| `\frac{1}{2} m v^2` | $\frac{1}{2} m v^2$ |
| `e^{-k \cdot t}` | $e^{-k \cdot t}$ |

### Regnetegn og sammenligninger

| Skriv | Resultat | | Skriv | Resultat |
|---|---|---|---|---|
| `a \cdot b` | $a \cdot b$ | | `\approx` | $\approx$ |
| `a \times b` | $a \times b$ | | `\neq` | $\neq$ |
| `a / b` | $a / b$ | | `\leq` , `\geq` | $\leq$ , $\geq$ |
| `\pm` | $\pm$ | | `\ll` , `\gg` | $\ll$ , $\gg$ |
| `\propto` | $\propto$ (proportional) | | `\equiv` | $\equiv$ |
| `\rightarrow` | $\rightarrow$ | | `\Rightarrow` | $\Rightarrow$ |
| `\leftrightarrow` | $\leftrightarrow$ | | `\Leftrightarrow` | $\Leftrightarrow$ |
| `\infty` | $\infty$ | | `^\circ` | $^\circ$ |

### Funktioner

Skriv `\sin` – ikke `sin` – så står funktionsnavnet lodret og ikke som $s \cdot i \cdot n$.

| Skriv | Resultat |
|---|---|
| `\sin(\theta)` | $\sin(\theta)$ |
| `\cos^2(x)` | $\cos^2(x)$ |
| `\sin^{-1}(x)` | $\sin^{-1}(x)$ |
| `\ln(x)`, `\log(x)` | $\ln(x)$, $\log(x)$ |
| `e^{x}` eller `\exp(x)` | $e^{x}$ eller $\exp(x)$ |
| `\lvert x \rvert` | $\lvert x \rvert$ (numerisk værdi) |

### Differential, integral og sum

| Skriv | Resultat |
|---|---|
| `\Delta t` | $\Delta t$ |
| `\frac{\Delta s}{\Delta t}` | $\frac{\Delta s}{\Delta t}$ |
| `\frac{ds}{dt}` | $\frac{ds}{dt}$ |
| `f'(x)` , `f''(x)` | $f'(x)$ , $f''(x)$ |
| `\dot{x}` , `\ddot{x}` | $\dot{x}$ , $\ddot{x}$ |
| `\int_a^b f(x)\,dx` | $\int_a^b f(x)\,dx$ |
| `\int_0^{t} v(t)\,dt` | $\int_0^{t} v(t)\,dt$ |
| `\sum_{i=1}^{n} x_i` | $\sum_{i=1}^{n} x_i$ |
| `\lim_{x \to 0}` | $\lim_{x \to 0}$ |

### Vektorer, streger og pile

| Skriv | Resultat |
|---|---|
| `\vec{F}` | $\vec{F}$ |
| `\overrightarrow{AB}` | $\overrightarrow{AB}$ |
| `\vec{F}_{res}` | $\vec{F}_{res}$ |
| `\bar{x}` | $\bar{x}$ (gennemsnit) |
| `\hat{x}` | $\hat{x}$ |
| `\overline{AB}` | $\overline{AB}$ |
| `\underbrace{m \cdot g}_{F_t}` | $\underbrace{m \cdot g}_{F_t}$ |

### Parenteser, der vokser med

| Skriv | Resultat |
|---|---|
| `(\frac{a}{b})` | $(\frac{a}{b})$ |
| `\left( \frac{a}{b} \right)` | $\left( \frac{a}{b} \right)$ |
| `\left[ \frac{a}{b} \right]` | $\left[ \frac{a}{b} \right]$ |
| `\{ x \}` | $\{ x \}$ |

### Mellemrum

LaTeX ignorerer almindelige mellemrum i formler. Brug i stedet:

| Skriv | Mellemrum |
|---|---|
| `a\,b` | $a\,b$ – lille (fx mellem tal og enhed) |
| `a\ b` | $a\ b$ – normalt |
| `a\quad b` | $a\quad b$ – stort |
| `a\qquad b` | $a\qquad b$ – meget stort |

## Græske bogstaver

| Skriv | | Bruges til | | Skriv | | Bruges til |
|---|---|---|---|---|---|---|
| `\alpha` | $\alpha$ | vinkel, alfapartikel | | `\lambda` | $\lambda$ | bølgelængde |
| `\beta` | $\beta$ | vinkel, betapartikel | | `\mu` | $\mu$ | friktionskoefficient, mikro |
| `\gamma` | $\gamma$ | gammastråling | | `\nu` | $\nu$ | frekvens, neutrino |
| `\delta` | $\delta$ | lille ændring | | `\pi` | $\pi$ | pi |
| `\Delta` | $\Delta$ | ændring | | `\rho` | $\rho$ | densitet, resistivitet |
| `\varepsilon` | $\varepsilon$ | molær absorptionskoefficient | | `\sigma` | $\sigma$ | standardafvigelse |
| `\eta` | $\eta$ | nyttevirkning | | `\tau` | $\tau$ | tidskonstant |
| `\theta` | $\theta$ | vinkel | | `\varphi` | $\varphi$ | fase, vinkel |
| `\kappa` | $\kappa$ | | | `\omega` | $\omega$ | vinkelfrekvens |
| `\Omega` | $\Omega$ | ohm | | `\Phi` | $\Phi$ | fluks |

Stort bogstav: Skriv det første bogstav stort, fx `\Delta`, `\Omega`, `\Sigma`, `\Lambda`.

## Enheder og decimalkomma

| Skriv | Resultat | Bemærk |
|---|---|---|
| `9{,}82` | $9{,}82$ | **Decimalkomma:** sæt kommaet i `{ }`, ellers kommer der et mellemrum efter det |
| `9,82` | $9,82$ | Forkert – se mellemrummet |
| `9{,}82\ \mathrm{m/s^2}` | $9{,}82\ \mathrm{m/s^2}$ | Enhed med lodret skrift |
| `25\ ^\circ\mathrm{C}` | $25\ ^\circ\mathrm{C}$ | Grader celsius |
| `30^\circ` | $30^\circ$ | Vinkel |
| `6{,}022 \cdot 10^{23}\ \mathrm{mol^{-1}}` | $6{,}022 \cdot 10^{23}\ \mathrm{mol^{-1}}$ | 10-tals-potens |
| `1{,}6 \cdot 10^{-19}\ \mathrm{C}` | $1{,}6 \cdot 10^{-19}\ \mathrm{C}$ | |
| `\mathrm{N \cdot m}` | $\mathrm{N \cdot m}$ | |
| `\mathrm{\frac{kg}{m^3}}` | $\mathrm{\frac{kg}{m^3}}$ | |
| `5{,}0\ \mathrm{k\Omega}` | $5{,}0\ \mathrm{k\Omega}$ | |
| `589\ \mathrm{nm}` | $589\ \mathrm{nm}$ | |
| `2{,}5\ \mu\mathrm{m}` | $2{,}5\ \mu\mathrm{m}$ | |
| `(9{,}82 \pm 0{,}05)\ \mathrm{m/s^2}` | $(9{,}82 \pm 0{,}05)\ \mathrm{m/s^2}$ | Med usikkerhed |
| `\text{sammenlignet med}` | $\text{sammenlignet med}$ | Almindelig tekst i en formel |

## Flere linjer under hinanden

Brug `aligned`. `&` markerer det sted, linjerne skal stå lige under hinanden (typisk ved `=`), og `\\` giver ny linje:

```latex
$$
\begin{aligned}
E_{kin} &= \frac{1}{2} \cdot m \cdot v^2 \\
        &= \frac{1}{2} \cdot 2{,}0\ \mathrm{kg} \cdot (3{,}0\ \mathrm{m/s})^2 \\
        &= 9{,}0\ \mathrm{J}
\end{aligned}
$$
```

$$
\begin{aligned}
E_{kin} &= \frac{1}{2} \cdot m \cdot v^2 \\
        &= \frac{1}{2} \cdot 2{,}0\ \mathrm{kg} \cdot (3{,}0\ \mathrm{m/s})^2 \\
        &= 9{,}0\ \mathrm{J}
\end{aligned}
$$

**Nummererede formler** – sæt `\tag{}` efter formlen:

```latex
$$
F = m \cdot a \tag{1}
$$
```

$$
F = m \cdot a \tag{1}
$$

**Funktion med flere forskrifter:**

```latex
$$
v(t) =
\begin{cases}
a \cdot t & \text{for } t < 5\ \mathrm{s} \\
5a & \text{for } t \geq 5\ \mathrm{s}
\end{cases}
$$
```

$$
v(t) =
\begin{cases}
a \cdot t & \text{for } t < 5\ \mathrm{s} \\
5a & \text{for } t \geq 5\ \mathrm{s}
\end{cases}
$$

{{% hint info %}}
`aligned` og `cases` virker både i Jupyter og i VSCodium. `\begin{align}` (uden "ed") virker i Jupyter, men ikke altid i VSCodium – så brug `aligned` inde i `$$ … $$`.
{{% /hint %}}

## Kemi

Kemiske formler skal stå med **lodret** skrift. Brug `\mathrm{…}`:

| Skriv | Resultat |
|---|---|
| `\mathrm{H_2O}` | $\mathrm{H_2O}$ |
| `\mathrm{H_2SO_4}` | $\mathrm{H_2SO_4}$ |
| `\mathrm{H_3O^+}` | $\mathrm{H_3O^+}$ |
| `\mathrm{OH^-}` | $\mathrm{OH^-}$ |
| `\mathrm{SO_4^{2-}}` | $\mathrm{SO_4^{2-}}$ |
| `\mathrm{Fe^{3+}}` | $\mathrm{Fe^{3+}}$ |
| `\mathrm{CuSO_4 \cdot 5H_2O}` | $\mathrm{CuSO_4 \cdot 5H_2O}$ |
| `\mathrm{NaCl(s)}` , `\mathrm{(aq)}` , `\mathrm{(l)}` , `\mathrm{(g)}` | $\mathrm{NaCl(s)}$ , $\mathrm{(aq)}$ , $\mathrm{(l)}$ , $\mathrm{(g)}$ |
| `[\mathrm{H_3O^+}]` | $[\mathrm{H_3O^+}]$ (koncentration) |
| `\rightarrow` | $\rightarrow$ (reaktionspil) |
| `\rightleftharpoons` | $\rightleftharpoons$ (ligevægt) |
| `\xrightarrow{\Delta}` | $\xrightarrow{\Delta}$ (pil med tekst over) |

**Reaktionsskemaer:**

```latex
$$
\mathrm{2H_2(g) + O_2(g) \rightarrow 2H_2O(l)}
$$

$$
\mathrm{CH_3COOH(aq) + H_2O(l) \rightleftharpoons CH_3COO^-(aq) + H_3O^+(aq)}
$$
```

$$
\mathrm{2H_2(g) + O_2(g) \rightarrow 2H_2O(l)}
$$

$$
\mathrm{CH_3COOH(aq) + H_2O(l) \rightleftharpoons CH_3COO^-(aq) + H_3O^+(aq)}
$$

**Ligevægtsloven og syrestyrke:**

```latex
$$
K_s = \frac{[\mathrm{H_3O^+}] \cdot [\mathrm{A^-}]}{[\mathrm{HA}]}
\qquad
\mathrm{pH} = -\log\left([\mathrm{H_3O^+}]\right)
$$
```

$$
K_s = \frac{[\mathrm{H_3O^+}] \cdot [\mathrm{A^-}]}{[\mathrm{HA}]}
\qquad
\mathrm{pH} = -\log\left([\mathrm{H_3O^+}]\right)
$$

**Kerneprocesser** – sæt `{}` foran, så tallene står foran grundstoffet:

```latex
$$
{}^{238}_{\ 92}\mathrm{U} \rightarrow {}^{234}_{\ 90}\mathrm{Th} + {}^{4}_{2}\mathrm{He}
$$

$$
{}^{14}_{\ 6}\mathrm{C} \rightarrow {}^{14}_{\ 7}\mathrm{N} + {}^{\ 0}_{-1}\mathrm{e} + \bar{\nu}_e
$$
```

$$
{}^{238}_{\ 92}\mathrm{U} \rightarrow {}^{234}_{\ 90}\mathrm{Th} + {}^{4}_{2}\mathrm{He}
$$

$$
{}^{14}_{\ 6}\mathrm{C} \rightarrow {}^{14}_{\ 7}\mathrm{N} + {}^{\ 0}_{-1}\mathrm{e} + \bar{\nu}_e
$$

`\ ` (backslash + mellemrum) skubber det nederste tal lidt til højre, så det står pænt under det øverste.

> **`\ce{…}`** (fra pakken mhchem) er en genvej til kemiske formler, fx `\ce{H2SO4}`. Den virker på denne hjemmeside og i nogle udgaver af Jupyter, men **ikke** i VSCodium. Brug derfor `\mathrm{…}`, så virker det overalt.

## Færdige formler til at kopiere

| Formel | Skriv |
|---|---|
| $v = \frac{\Delta s}{\Delta t}$ | `v = \frac{\Delta s}{\Delta t}` |
| $s = \frac{1}{2} a t^2 + v_0 t + s_0$ | `s = \frac{1}{2} a t^2 + v_0 t + s_0` |
| $F_{res} = m \cdot a$ | `F_{res} = m \cdot a` |
| $E_{pot} = m \cdot g \cdot h$ | `E_{pot} = m \cdot g \cdot h` |
| $A = F \cdot s \cdot \cos(v)$ | `A = F \cdot s \cdot \cos(v)` |
| $P = \frac{\Delta E}{\Delta t}$ | `P = \frac{\Delta E}{\Delta t}` |
| $\eta = \frac{E_{\text{nyttig}}}{E_{\text{tilført}}}$ | `\eta = \frac{E_{\text{nyttig}}}{E_{\text{tilført}}}` |
| $Q = m \cdot c \cdot \Delta T$ | `Q = m \cdot c \cdot \Delta T` |
| $p \cdot V = n \cdot R \cdot T$ | `p \cdot V = n \cdot R \cdot T` |
| $U = R \cdot I$ | `U = R \cdot I` |
| $v = \lambda \cdot f$ | `v = \lambda \cdot f` |
| $E_{foton} = h \cdot f = \frac{h \cdot c}{\lambda}$ | `E_{foton} = h \cdot f = \frac{h \cdot c}{\lambda}` |
| $N(t) = N_0 \cdot e^{-k \cdot t}$ | `N(t) = N_0 \cdot e^{-k \cdot t}` |
| $T_{1/2} = \frac{\ln(2)}{k}$ | `T_{1/2} = \frac{\ln(2)}{k}` |
| $A = k \cdot N$ | `A = k \cdot N` |
| $F = G \cdot \frac{m_1 \cdot m_2}{r^2}$ | `F = G \cdot \frac{m_1 \cdot m_2}{r^2}` |
| $T = 2\pi \sqrt{\frac{m}{k}}$ | `T = 2\pi \sqrt{\frac{m}{k}}` |
| $y(t) = A \cdot \sin(\omega t + \varphi)$ | `y(t) = A \cdot \sin(\omega t + \varphi)` |
| $n = \frac{m}{M}$ | `n = \frac{m}{M}` |
| $c = \frac{n}{V}$ | `c = \frac{n}{V}` |
| $A_\lambda = \varepsilon_\lambda \cdot l \cdot [\mathrm{stof}]$ | `A_\lambda = \varepsilon_\lambda \cdot l \cdot [\mathrm{stof}]` |
| $\mathrm{pH} = \mathrm{p}K_s + \log\left(\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}\right)$ | `\mathrm{pH} = \mathrm{p}K_s + \log\left(\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}\right)` |
| $\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i$ | `\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i` |
| $\text{afvigelse} = \frac{\text{målt} - \text{tabel}}{\text{tabel}} \cdot 100\ \%$ | `\text{afvigelse} = \frac{\text{målt} - \text{tabel}}{\text{tabel}} \cdot 100\ \%` |

## Typiske LaTeX-fejl

| Du skrev | Problem | Rigtigt |
|---|---|---|
| `10^-19` | Kun `-` bliver hævet | `10^{-19}` |
| `E_kin` | Kun `k` bliver sænket | `E_{kin}` |
| `9,82` | Mellemrum efter kommaet | `9{,}82` |
| `sin(x)` | Kursivt, ligner $s \cdot i \cdot n$ | `\sin(x)` |
| `m/s` | Kursive enheder | `\mathrm{m/s}` |
| `\frac12` | Virker, men er svær at læse | `\frac{1}{2}` |
| `$ E = mc^2$` | Mellemrum lige efter `$` giver problemer nogle steder | `$E = mc^2$` |
| `*` som gangetegn | Bliver vist som $*$ | `\cdot` |
| `100 %` | `%` er kommentartegn i LaTeX – resten af linjen forsvinder | `100\ \%` |
| Formlen vises som rå tekst | Manglende `$` eller en stavefejl i en kommando | Tjek, at alle `{` har en `}` og alle `$` har en makker |
| Ét `$` i almindelig tekst (fx en pris) | Resten af teksten bliver til formel | Skriv `\$` |

## Eksport til PDF og HTML

**Den nemme vej (virker altid):**

1. Gem notebooken som **HTML**:
   - Jupyter: **File → Save and Export Notebook As → HTML**
   - VSCodium: Klik **…** øverst i notebooken → **Export** → **HTML**
2. Åbn HTML-filen i din browser og vælg **Udskriv → Gem som PDF**.

**Direkte til PDF:** Kræver, at LaTeX er installeret på computeren (MiKTeX på Windows, MacTeX på Mac). Det fylder meget, så brug hellere HTML-vejen.

**Skjul koden i rapporten:**

- Jupyter: Klik på den blå streg til venstre for en celle for at folde den sammen.
- Uden kode i den eksporterede fil – skriv i terminalen:

```bash
jupyter nbconvert --to html --no-input rapport.ipynb
```

Så får du en HTML-fil kun med tekst, formler og grafer.
