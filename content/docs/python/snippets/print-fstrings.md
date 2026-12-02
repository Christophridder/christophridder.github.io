---
title: "Print og f-strings"
weight: 4
---

# Print og f-strings – opslagsside

Sådan får du tal og resultater pænt ud på skærmen – med det rigtige antal cifre, enheder og decimalkomma. Det samme virker i tekst på grafer (se [Plot]({{< relref "/docs/python/snippets/plot" >}})).

Eksemplerne går ud fra, at du har kørt `import numpy as np` og `import matplotlib.pyplot as plt`. Klik på **Vis output** under en kodestump for at se, hvad der kommer ud.

**Indhold:** [print](#print--det-helt-basale) · [f-strings](#f-strings--tal-ind-i-tekst) · [Cifre og decimaler](#antal-decimaler-og-betydende-cifre) · [Store og små tal](#meget-store-og-meget-små-tal) · [Decimalkomma](#decimalkomma-i-stedet-for-punktum) · [Tabeller](#pæne-tabeller-med-lige-brede-søjler) · [Arrays og lister](#print-af-arrays-og-lister) · [Specialtegn](#specialtegn-og-enheder) · [f-strings i grafer](#f-strings-i-grafer) · [Fejl](#typiske-fejl)

## print – det helt basale

```python
print("Hej")                      # Hej
print(42)                         # 42
print(3 * 9.82)                   # 29.46

m = 2.5
print("Massen er", m, "kg")       # Massen er 2.5 kg   (komma giver mellemrum)
print(m)                          # 2.5
```

**Flere linjer og mellemrum:**

```python
print("Linje 1\nLinje 2")         # \n = ny linje
print("t\ts")                     # \t = tabulator
print()                           # tom linje
print("a", "b", "c", sep=" | ")   # a | b | c       sep = det, der står imellem
print("Ingen ny linje", end="")   # næste print fortsætter på samme linje
```

> I Jupyter vises den **sidste linje** i en celle automatisk, også uden `print`. Men står der flere ting, vises kun den sidste – så brug `print`.

## f-strings – tal ind i tekst

Sæt `f` foran anførselstegnet og skriv variablen i `{ }`:

```python
m = 2.5
v = 3.0
E = 0.5 * m * v**2

print(f"Massen er {m} kg")                         # Massen er 2.5 kg
print(f"E_kin = {E} J")                            # E_kin = 11.25 J
print(f"Farten fordoblet: {2*v} m/s")              # du kan regne inde i { }
print(f"m = {m} kg og v = {v} m/s giver E = {E} J")
```

**Hurtig fejlfinding** – skriv `=` efter variablen, så kommer navnet med:

```python
print(f"{E=}")         # E=11.25
print(f"{m=}, {v=}")   # m=2.5, v=3.0
```

## Antal decimaler og betydende cifre

Efter variablen skriver du kolon og en **formatkode**: `{x:.3g}`.

| Kode | `x = 1234.5678` | `x = 0.0012345` | Betydning |
|---|---|---|---|
| `{x}` | `1234.5678` | `0.0012345` | Som det er |
| `{x:.2f}` | `1234.57` | `0.00` | 2 **decimaler** |
| `{x:.0f}` | `1235` | `0` | Ingen decimaler (afrundet) |
| `{x:.3g}` | `1.23e+03` | `0.00123` | 3 **betydende cifre** |
| `{x:.4g}` | `1235` | `0.001234` | 4 betydende cifre |
| `{x:.3e}` | `1.235e+03` | `1.234e-03` | Videnskabelig notation, 3 decimaler |
| `{x:,.1f}` | `1,234.6` | `0.0` | Tusindtalsseparator (engelsk stil) |
| `{x:.1%}` | `123456.8%` | `0.1%` | Procent (ganger med 100) |

{{% hint info %}}
**Hvad skal jeg vælge?**

- **`.3g`** – betydende cifre. Det er som regel det, du vil i fysik og kemi.
- **`.2f`** – fast antal decimaler. Godt til fx pH (`pH = 3.60`) og penge.
- **`.3e`** – til meget store eller små tal.
{{% /hint %}}

**Eksempel:**

```python
g = 9.8213456
print(f"g = {g:.3g} m/s²")      # g = 9.82 m/s²
print(f"g = {g:.2f} m/s²")      # g = 9.82 m/s²
print(f"g = {g:.4g} m/s²")      # g = 9.821 m/s²
```

**Pas på med `g` og nuller til sidst:** `f"{2.50:.3g}"` giver `2.5`, ikke `2.50`. Vil du beholde nullet, så brug `.2f`. Eller brug `#`: `f"{2.50:#.3g}"` giver `2.50`.

### round() i stedet for f-string

```python
round(9.8213, 2)     # 9.82   giver et tal, som du kan regne videre med
```

Forskellen: `round` giver et **tal**, f-strings giver **tekst**. Til visning er f-strings bedst.

## Meget store og meget små tal

```python
N_A = 6.02214076e23
e = 1.602176634e-19

print(f"{N_A:.3e}")      # 6.022e+23
print(f"{e:.3g}")        # 1.6e-19
print(f"{e:.3e} C")      # 1.602e-19 C
```

`e+23` betyder $\cdot 10^{23}$. Vil du have det på dansk form med $10$-tals-potens, så skriv det i Markdown/LaTeX i rapporten (se [Markdown og LaTeX]({{< relref "/docs/python/markdown-latex" >}})), eller lav en lille funktion:

```python
def ti_potens(x, cifre=3):
    tekst = f"{x:.{cifre-1}e}"                 # fx "1.60e-19"
    tal, eksponent = tekst.split("e")
    return f"{tal.replace('.', ',')} · 10^{int(eksponent)}"

print(ti_potens(1.602e-19))    # 1,60 · 10^-19
```

## Decimalkomma i stedet for punktum

Python skriver altid punktum. Skift til komma med `.replace`:

```python
v = 12.3456
print(f"v = {v:.3g} m/s".replace(".", ","))     # v = 12,3 m/s
```

Eller lav en lille hjælpefunktion, som du kan genbruge:

```python
def komma(x, cifre=3):
    return f"{x:.{cifre}g}".replace(".", ",")

print(f"v = {komma(v)} m/s")          # v = 12,3 m/s
print(f"v = {komma(v, 4)} m/s")       # v = 12,35 m/s
```

> Pas på med `.replace` på hele teksten, hvis den også indeholder punktummer, der skal blive stående (fx "Fig. 2").

Komma på akserne i en graf står under [Plot → Ticks]({{< relref "/docs/python/snippets/plot#ticks-tal-på-akserne" >}}).

## Pæne tabeller med lige brede søjler

Et tal efter kolon giver **bredden** i tegn. `<` venstrestiller, `>` højrestiller, `^` centrerer.

| Kode | Resultat (bredde 8, vist med ·) |
|---|---|
| `{x:8}` | `····12.5` |
| `{x:<8}` | `12.5····` |
| `{x:>8}` | `····12.5` |
| `{x:^8}` | `··12.5··` |
| `{x:8.2f}` | `···12.50` |

**Tabel med `zip`:**

```python
t = [0.0, 0.5, 1.0, 1.5]
s = [0.0, 1.23, 4.91, 11.04]

print(f"{'t / s':>8} {'s / m':>8} {'v / (m/s)':>10}")
print("-" * 28)
for t_i, s_i in zip(t[1:], s[1:]):
    v = s_i / t_i
    print(f"{t_i:8.1f} {s_i:8.2f} {v:10.3g}")
```

{{% details "Vis output" %}}

```text
   t / s    s / m  v / (m/s)
----------------------------
     0.5     1.23       2.46
     1.0     4.91       4.91
     1.5    11.04       7.36
```

{{% /details %}}

Det samme med numpy-arrays – `zip` virker ens:

```python
t = np.array([0.0, 0.5, 1.0, 1.5])
s = np.array([0.0, 1.23, 4.91, 11.04])
v = s[1:] / t[1:]

for t_i, v_i in zip(t[1:], v):
    print(f"{t_i:8.1f} {v_i:10.3g}")
```

{{% details "Vis output" %}}

```text
     0.5       2.46
     1.0       4.91
     1.5       7.36
```

{{% /details %}}

**Endnu pænere: brug pandas.** I Jupyter vises en `DataFrame` som en rigtig tabel:

```python
import pandas as pd

tabel = pd.DataFrame({"t / s": t, "s / m": s})
tabel                          # sidste linje i cellen → pæn tabel
print(tabel.round(2))          # eller som tekst
```

{{% details "Vis output" %}}

```text
   t / s  s / m
0    0.0   0.00
1    0.5   1.23
2    1.0   4.91
3    1.5  11.04
```

{{% /details %}}

## Print af arrays og lister

```python
x = np.linspace(0, 1, 4)
print(x)                # [0.         0.33333333 0.66666667 1.        ]
print(np.round(x, 2))   # [0.   0.33 0.67 1.  ]
```

**Afrund alle arrays i hele notebooken** (kun visningen):

```python
np.set_printoptions(precision=3, suppress=True)   # suppress = undgå 1e-05-notation
```

**Lister med mange decimaler:**

```python
v = [2.4612, 4.9127, 7.3608]

print([round(tal, 2) for tal in v])     # [2.46, 4.91, 7.36]
```

Eller den lidt længere, men lettere at læse:

```python
for tal in v:
    print(f"{tal:.3g}")
```

{{% details "Vis output" %}}

```text
2.46
4.91
7.36
```

{{% /details %}}

**Ét tal per linje med nummer:**

```python
for nr, tal in enumerate(v, start=1):
    print(f"{nr}: {tal:.3g}")
```

{{% details "Vis output" %}}

```text
1: 2.46
2: 4.91
3: 7.36
```

{{% /details %}}

## Specialtegn og enheder

Du kan skrive tegnene direkte i teksten – Python forstår æ, ø, å og alle andre tegn.

| Tegn | Eksempel | Tegn | Eksempel |
|---|---|---|---|
| `²` `³` | `m/s²`, `cm³` | `·` | `N·m` |
| `°` | `25 °C` | `±` | `9.82 ± 0.05` |
| `Δ` | `Δt` | `Ω` | `Ω` |
| `λ` | `λ = 589 nm` | `μ` | `μm` |
| `⁻¹` | `s⁻¹` | `≈` | `≈` |

Kopiér tegnet herfra, hvis du ikke kan finde det på tastaturet.

**Måleresultat med usikkerhed:**

```python
g = 9.8213
dg = 0.0476
print(f"g = ({g:.2f} ± {dg:.2f}) m/s²")      # g = (9.82 ± 0.05) m/s²
```

## f-strings i grafer

f-strings virker alle steder, hvor der skal stå tekst: `label=`, `plt.title`, `plt.text` osv.

```python
import numpy as np
import matplotlib.pyplot as plt

a = 2.4718
b = 0.8312
x = np.linspace(0, 5, 100)

plt.plot(x, a*x + b, label=f"y = {a:.3g}·x + {b:.3g}")
plt.title(f"Hældning: {a:.3g}")
plt.legend()
plt.show()
```

{{% details "Vis output" %}}

![Grafen fra koden ovenfor](/img/python/opslag/fstring-graf.svg)

{{% /details %}}

**Formel (LaTeX) og f-string på én gang:** Skriv `rf"…"`, og husk at LaTeX' egne krøllede parenteser skal skrives **dobbelt** `{{ }}`, fordi `{ }` ellers betyder "indsæt variabel":

```python
k = 0.0523
plt.text(1, 50, rf"$N = N_0 \cdot e^{{-{k:.3g} \cdot t}}$", fontsize=14)
plt.text(1, 40, rf"$E_{{kin}} = {E:.3g}\ \mathrm{{J}}$")
```

| Du vil have | Skriv |
|---|---|
| $E_{kin} = 11.2$ J | `rf"$E_{{kin}} = {E:.3g}$ J"` |
| $e^{-0.052 t}$ | `rf"$e^{{-{k:.2g} t}}$"` |
| $\frac{1}{2}$ | `rf"$\frac{{1}}{{2}}$"` |

**Label i en løkke:**

```python
for m in [1, 2, 3]:
    plt.plot(x, m * x, label=f"m = {m} kg")
plt.legend()
```

**Resultat fra en regression i titlen:**

```python
a, b = np.polyfit(x_data, y_data, 1)
plt.title(f"Lineær regression: y = {a:.3g}·x + {b:.3g}")
```

## Typiske fejl

| Fejl | Rigtigt | Forklaring |
|---|---|---|
| `print("m = {m}")` | `print(f"m = {m}")` | Glemt `f` – så står der bare `{m}` |
| `print("m = " + m)` | `print("m = " + str(m))` eller f-string | `TypeError: can only concatenate str (not "float") to str` |
| `f"{x:.3}"` | `f"{x:.3g}"` | Uden bogstav virker det næsten som `g`, men skriv det for tydelighedens skyld |
| `f"{x:3f}"` | `f"{x:.3f}"` | Glemt punktum – `3` bliver til **bredden** |
| `rf"$e^{-{k}t}$"` | `rf"$e^{{-{k}t}}$"` | LaTeX-krøller skal være dobbelte i f-strings |
| `f"{liste:.2f}"` | Løkke eller `np.round(liste, 2)` | Formatkoder virker kun på ét tal ad gangen |
| `f"{"tekst"}"` inde i `"…"` | `f"{'tekst'}"` | Brug den anden slags anførselstegn indeni (i ældre Python) |
