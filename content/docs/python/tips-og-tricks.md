---
title: "Tips og tricks"
weight: 4
---

# Tips og tricks – opslagsside

Her står de kodestumper, man oftest mangler, når man laver fysik og kemi i Python. Siden er lang med vilje: Tryk **Ctrl + F** (Mac: **Cmd + F**) og søg efter det, du leder efter, fx `zip`, `gennemsnit` eller `TypeError`. Korte resultater står som kommentar efter `#`, længere output og grafer under **Vis output**.

**Indhold:** [Start](#start-af-hver-notebook) · [Tal og regning](#tal-og-regning) · [Lister og arrays](#lister-og-numpy-arrays) · [Talrækker](#talrækker-range-arange-og-linspace) · [Regn på alle tal](#regn-på-alle-tal-på-én-gang) · [zip](#zip--gå-gennem-to-lister-på-samme-tid) · [enumerate](#enumerate--nummerér-dine-målinger) · [Løkker](#for-løkker) · [if](#if-elif-og-else) · [while](#while-løkker) · [Matematik](#matematiske-funktioner) · [Statistik](#statistik) · [Find maksimum](#find-største-værdi-og-hvor-den-er) · [Konstanter](#fysiske-konstanter) · [Dictionary](#dictionary--opslagstabel) · [Tekst](#tekst-strings) · [Data fra fil](#indlæs-data-fra-en-fil) · [Gem data](#gem-data-i-en-fil) · [Fejlbeskeder](#typiske-fejlbeskeder) · [Jupyter](#genveje-i-jupyter-og-vscodium)

{{% hint info %}}
**Se også:** [Print og f-strings]({{< relref "/docs/python/snippets/print-fstrings" >}}) til pænt output · [Plot]({{< relref "/docs/python/snippets/plot" >}}) til grafer · [Funktioner]({{< relref "/docs/python/snippets/funktioner" >}}) · [Markdown og LaTeX]({{< relref "/docs/python/markdown-latex" >}}) til rapporten
{{% /hint %}}

## Start af hver notebook

Sæt disse linjer i den første celle. Så har du det, du skal bruge i 9 ud af 10 tilfælde:

```python
import numpy as np                  # regning med mange tal på én gang
import matplotlib.pyplot as plt     # grafer
```

Har du brug for mere:

```python
from scipy.optimize import curve_fit   # regression med din egen funktion
import scipy.constants as const        # fysiske konstanter
import pandas as pd                    # Excel- og CSV-filer
```

> `ModuleNotFoundError: No module named 'scipy'`? Så er pakken ikke installeret. Skriv `pip install scipy` i terminalen (eller `%pip install scipy` i en celle i Jupyter).

## Tal og regning

```python
a = 7
b = 2

a + b       # 9
a - b       # 5
a * b       # 14     gange skal ALTID skrives: 2*a, ikke 2a
a / b       # 3.5    almindelig division
a ** b      # 49     potens (IKKE a^b)
a // b      # 3      heltalsdivision (hvor mange gange går 2 op i 7)
a % b       # 1      rest ved division
```

| Skriv | Betyder | Bemærk |
|---|---|---|
| `9.82` | 9,82 | Decimaltegn er **punktum** |
| `6.022e23` | $6{,}022 \cdot 10^{23}$ | `e` betyder "gange 10 i" |
| `1.6e-19` | $1{,}6 \cdot 10^{-19}$ | Negativ eksponent |
| `x += 1` | `x = x + 1` | Læg 1 til `x` |
| `x -= 0.5` | `x = x - 0.5` | Træk 0,5 fra `x` |
| `x *= 2` | `x = x * 2` | Fordobl `x` |

**Afrunding og omregning mellem typer:**

```python
round(3.14159, 2)    # 3.14   afrund til 2 decimaler
int(3.9)             # 3      skærer decimalerne af (runder IKKE op)
float("9.82")        # 9.82   tekst → tal
str(42)              # "42"   tal → tekst
type(9.82)           # float  hvilken type er det?
```

Typerne, du møder oftest: `int` (heltal), `float` (decimaltal), `str` (tekst), `bool` (`True`/`False`), `list` og `numpy.ndarray` (array).

## Lister og numpy-arrays

Begge dele er en række tal, men de opfører sig forskelligt, når du regner.

```python
tider_liste = [0, 1, 2, 3, 4]               # Python-liste
tider_array = np.array([0, 1, 2, 3, 4])     # numpy-array
```

| | Liste `[…]` | Array `np.array([…])` |
|---|---|---|
| `* 2` | gentager listen: `[0, 1, 2, 0, 1, 2]` | ganger hvert tal: `[0, 2, 4]` |
| `+ 1` | fejl | lægger 1 til hvert tal |
| `liste1 + liste2` | sætter listerne efter hinanden | lægger tal sammen parvis |
| `np.sin(…)` | virker (giver et array tilbage) | virker |
| Tilføj et tal | `liste.append(5)` – nemt | `np.append(arr, 5)` – laver et nyt array |
| Kan indeholde | alt muligt, også tekst og blandet | normalt kun tal |
| Bedst til | at samle tal op én ad gangen i en løkke | at regne på alle tal på én gang |

**Tommelfingerregel:** Brug en **liste**, når du bygger noget op i en løkke med `append`. Lav den om til et **array**, når du skal regne eller plotte.

```python
liste = [1.2, 2.5, 3.1]
arr = np.array(liste)      # liste → array
liste2 = arr.tolist()      # array → liste
```

### Hente tal ud (indeksering)

Python tæller fra **0**. Det virker ens for lister og arrays.

```python
h = [0.0, 1.2, 4.9, 11.0, 19.6]

h[0]       # 0.0    første
h[1]       # 1.2    anden
h[-1]      # 19.6   sidste
h[-2]      # 11.0   næstsidste
h[1:3]     # [1.2, 4.9]          fra plads 1 til (men IKKE med) plads 3
h[:3]      # [0.0, 1.2, 4.9]     de første 3
h[2:]      # [4.9, 11.0, 19.6]   fra plads 2 og resten
len(h)     # 5      antal elementer
```

### Vigtige liste-kommandoer

```python
m = [3, 1, 4, 1, 5]

m.append(9)       # tilføj til sidst          → [3, 1, 4, 1, 5, 9]
m.insert(0, 7)    # indsæt 7 på plads 0       → [7, 3, 1, 4, 1, 5, 9]
m.remove(1)       # fjern det første 1-tal    → [7, 3, 4, 1, 5, 9]
m.pop()           # fjern (og giv) det sidste → [7, 3, 4, 1, 5]
m.sort()          # sortér stigende           → [1, 3, 4, 5, 7]
m.reverse()       # vend rækkefølgen          → [7, 5, 4, 3, 1]
m.count(4)        # hvor mange 4-taller       → 1
m.index(5)        # hvilken plads har 5       → 1
sum(m), max(m), min(m), len(m)                # 20, 7, 1, 5
```

### Arrays: vælg tal ud fra en betingelse

Det kan arrays, men ikke lister:

```python
T = np.array([18.2, 21.5, 25.1, 30.4, 35.8])

T[T > 25]          # [25.1 30.4 35.8]   kun temperaturer over 25
np.sum(T > 25)     # 3                  hvor mange er over 25
```

## Talrækker: range, arange og linspace

```python
range(5)                    # 0, 1, 2, 3, 4          (heltal, til løkker)
list(range(2, 11, 2))       # [2, 4, 6, 8, 10]       start, stop (ikke med), skridt

np.arange(0, 1, 0.25)       # [0.   0.25 0.5  0.75]  start, stop (ikke med), skridt
np.linspace(0, 1, 5)        # [0.   0.25 0.5  0.75 1.  ]  start, stop (MED), antal
```

> **Til grafer:** Brug `np.linspace(start, slut, 200)`. Så får du 200 punkter, og kurven bliver glat.

**Fyld et array med nuller eller ettaller** (praktisk før en løkke):

```python
np.zeros(5)      # [0. 0. 0. 0. 0.]
np.ones(3)       # [1. 1. 1.]
```

## Regn på alle tal på én gang

Du har målt strækning og tid og vil beregne farten for hver måling.

**Med numpy-arrays** – én linje:

```python
s = np.array([10, 20, 30, 40])        # m
t = np.array([2.1, 3.9, 6.2, 8.0])    # s

v = s / t
print(v)        # [4.76190476 5.12820513 4.83870968 5.        ]
```

**Med lister** – du skal bruge en løkke:

```python
s = [10, 20, 30, 40]
t = [2.1, 3.9, 6.2, 8.0]

v = []
for i in range(len(s)):
    v.append(s[i] / t[i])
print(v)
```

{{% details "Vis output" %}}

```text
[4.761904761904762, 5.128205128205129, 4.838709677419355, 5.0]
```

{{% /details %}}

Eller pænere med `zip` (se næste afsnit):

```python
v = []
for s_i, t_i in zip(s, t):
    v.append(s_i / t_i)
```

**Forskelle mellem nabotal** (fx Δt og Δs):

```python
t = np.array([0, 0.5, 1.0, 1.5, 2.0])
s = np.array([0, 1.2, 4.9, 11.0, 19.6])

dt = np.diff(t)        # [0.5 0.5 0.5 0.5]
ds = np.diff(s)        # [1.2 3.7 6.1 8.6]
v = ds / dt            # gennemsnitsfart i hvert interval
```

Bemærk: `np.diff` giver ét tal mindre, end du startede med.

## zip – gå gennem to lister på samme tid

`zip` sætter to (eller flere) lister sammen parvis, så du kan løbe igennem dem i én løkke. Det virker med både lister og arrays.

```python
tider   = [0, 1, 2, 3]
hoejder = [0.0, 4.9, 19.6, 44.1]

for t, h in zip(tider, hoejder):
    print(t, h)
```

{{% details "Vis output" %}}

```text
0 0.0
1 4.9
2 19.6
3 44.1
```

{{% /details %}}

### Eksempel: En pæn måletabel

```python
U = [1.5, 3.0, 4.5, 6.0]          # V
I = [0.030, 0.061, 0.089, 0.12]   # A

print("U / V    I / A    R / Ω")
for u, i in zip(U, I):
    R = u / i
    print(f"{u:<8} {i:<8} {R:.3g}")
```

{{% details "Vis output" %}}

```text
U / V    I / A    R / Ω
1.5      0.03     50
3.0      0.061    49.2
4.5      0.089    50.6
6.0      0.12     50
```

{{% /details %}}

`:<8` betyder "venstrestillet i 8 tegns bredde". Se mere under [Print og f-strings]({{< relref "/docs/python/snippets/print-fstrings" >}}).

### Eksempel: Tre lister på én gang

```python
navne  = ["Jern", "Aluminium", "Kobber"]
masse  = [78.6, 27.0, 89.2]     # g
volumen = [10.0, 10.0, 10.0]    # cm³

for navn, m, V in zip(navne, masse, volumen):
    rho = m / V
    print(f"{navn}: {rho:.3g} g/cm³")
```

{{% details "Vis output" %}}

```text
Jern: 7.86 g/cm³
Aluminium: 2.7 g/cm³
Kobber: 8.92 g/cm³
```

{{% /details %}}

### Eksempel: Plot flere måleserier med én løkke

```python
t = np.linspace(0, 5, 100)
k_vaerdier = [0.2, 0.5, 1.0]
farver = ["b", "r", "g"]

for k, farve in zip(k_vaerdier, farver):
    plt.plot(t, 100 * np.exp(-k * t), farve, label=f"k = {k}")

plt.xlabel("t / s")
plt.ylabel("N")
plt.legend()
plt.show()
```

{{% details "Vis output" %}}

![Grafen fra koden ovenfor](/img/python/opslag/zip-henfald.svg)

{{% /details %}}

### Eksempel: Lav en dictionary ud af to lister

```python
stoffer = ["H2O", "CO2", "NaCl"]
M = [18.02, 44.01, 58.44]       # g/mol

molarmasse = dict(zip(stoffer, M))
print(molarmasse["CO2"])        # 44.01
```

### Eksempel: Punkter som (x, y)-par

```python
x = [1, 2, 3]
y = [2.1, 3.9, 6.2]

punkter = list(zip(x, y))
print(punkter)        # [(1, 2.1), (2, 3.9), (3, 6.2)]
```

> **Pas på:** Er listerne ikke lige lange, stopper `zip` ved den korteste – uden at sige noget. Tjek med `len()`, hvis tallene ser mærkelige ud.

## enumerate – nummerér dine målinger

Når du både skal bruge nummeret og værdien:

```python
maalinger = [9.79, 9.85, 9.81]

for nr, g in enumerate(maalinger, start=1):
    print(f"Måling {nr}: g = {g} m/s²")
```

{{% details "Vis output" %}}

```text
Måling 1: g = 9.79 m/s²
Måling 2: g = 9.85 m/s²
Måling 3: g = 9.81 m/s²
```

{{% /details %}}

## for-løkker

```python
for i in range(5):           # i = 0, 1, 2, 3, 4
    print(i)

for g in [9.79, 9.85, 9.81]: # løb direkte gennem en liste
    print(g)
```

{{% details "Vis output" %}}

```text
0
1
2
3
4
9.79
9.85
9.81
```

{{% /details %}}

Husk **kolon** i slutningen af linjen og **indrykning** (4 mellemrum eller Tab) af alt, der hører til løkken.

**Saml resultater op i en liste:**

```python
kvadrater = []
for n in range(1, 6):
    kvadrater.append(n**2)
print(kvadrater)          # [1, 4, 9, 16, 25]
```

**Løb summen op:**

```python
total = 0
for m in [12.1, 11.8, 12.3]:
    total = total + m
print(total)              # 36.2   (eller bare: sum([12.1, 11.8, 12.3]))
```

**Løkke inde i en løkke:**

```python
for k in [0.1, 0.2]:
    for t in [0, 5, 10]:
        N = 1000 * np.exp(-k * t)
        print(f"k = {k}, t = {t}: N = {N:.0f}")
```

{{% details "Vis output" %}}

```text
k = 0.1, t = 0: N = 1000
k = 0.1, t = 5: N = 607
k = 0.1, t = 10: N = 368
k = 0.2, t = 0: N = 1000
k = 0.2, t = 5: N = 368
k = 0.2, t = 10: N = 135
```

{{% /details %}}

## if, elif og else

```python
pH = 4.2

if pH < 7:
    print("Sur")
elif pH == 7:
    print("Neutral")
else:
    print("Basisk")
```

{{% details "Vis output" %}}

```text
Sur
```

{{% /details %}}

| Skriv | Betyder |
|---|---|
| `==` | er lig med (to lighedstegn!) |
| `!=` | er forskellig fra |
| `<`, `>` | mindre end, større end |
| `<=`, `>=` | mindre end eller lig med, større end eller lig med |
| `and`, `or`, `not` | og, eller, ikke |
| `5 < x < 10` | x ligger mellem 5 og 10 |

> `=` gemmer en værdi i en variabel. `==` spørger, om to ting er ens.

## while-løkker

Kører, så længe betingelsen er sand. Godt, når du ikke ved, hvor mange gange det skal køre.

**Eksempel: Hvornår er der under 10 % kerner tilbage?**

```python
N0 = 1000
N = N0
k = 0.1      # pr. sekund
t = 0
dt = 0.1     # tidsskridt i s

while N > 0.1 * N0:
    N = N - k * N * dt
    t = t + dt

print(f"Efter ca. {t:.1f} s er der under 10 % tilbage")
```

{{% details "Vis output" %}}

```text
Efter ca. 23.0 s er der under 10 % tilbage
```

{{% /details %}}

> Står din celle og kører i det uendelige (`[*]` i Jupyter)? Så bliver betingelsen aldrig falsk. Stop den med **Interrupt** (■-knappen) og ret koden.

## Matematiske funktioner

| Matematik | Python | Bemærk |
|---|---|---|
| $\sqrt{x}$ | `np.sqrt(x)` | |
| $x^2$ | `x**2` | |
| $\sqrt[3]{x}$ | `x**(1/3)` | Husk parentesen |
| $e^x$ | `np.exp(x)` | |
| $\ln(x)$ | `np.log(x)` | **`log` er den naturlige logaritme!** |
| $\log(x)$ | `np.log10(x)` | 10-tals-logaritmen, fx til pH |
| $\pi$ | `np.pi` | |
| $\sin(v)$ | `np.sin(v)` | `v` i **radianer** |
| $\sin(30^\circ)$ | `np.sin(np.radians(30))` | Omregn grader først |
| $\sin^{-1}(x)$ i grader | `np.degrees(np.arcsin(x))` | Også `np.arccos`, `np.arctan` |
| numerisk værdi | `abs(x)` eller `np.abs(x)` | |

Mere om vinkler under [Trigonometri]({{< relref "/docs/python/snippets/trigonometri" >}}).

**Eksempel: pH og koncentration**

```python
c = 2.5e-4                  # [H3O+] i mol/L
pH = -np.log10(c)
print(f"pH = {pH:.2f}")     # pH = 3.60

c_tilbage = 10**(-pH)       # og tilbage igen
```

## Statistik

```python
g = np.array([9.79, 9.85, 9.81, 9.77, 9.88])

np.mean(g)              # gennemsnit                  9.82
np.median(g)            # median                      9.81
np.std(g, ddof=1)       # standardafvigelse (stikprøve)   0.0447
np.min(g), np.max(g)    # mindste og største
np.max(g) - np.min(g)   # variationsbredde
np.sum(g)               # sum
len(g)                  # antal målinger
```

{{% hint warning %}}
**Standardafvigelse:** `np.std(g)` dividerer med $n$, mens lommeregneren og Excel (`STDAFV.S`) dividerer med $n-1$. Skriv `ddof=1` for at få samme resultat som dem.
{{% /hint %}}

**Usikkerhed på gennemsnittet** (standardfejl):

```python
n = len(g)
s = np.std(g, ddof=1)
usikkerhed = s / np.sqrt(n)
print(f"g = {np.mean(g):.3f} ± {usikkerhed:.3f} m/s²")
```

{{% details "Vis output" %}}

```text
g = 9.820 ± 0.020 m/s²
```

{{% /details %}}

Virker det også med lister? Ja – alle `np.`-funktionerne tager både lister og arrays. Uden numpy kan du bruge `sum(g) / len(g)` til gennemsnittet.

**Afvigelse i procent fra tabelværdi:**

```python
maalt = 9.71
tabel = 9.82
afvigelse = (maalt - tabel) / tabel * 100
print(f"Afvigelse: {afvigelse:.1f} %")     # Afvigelse: -1.1 %
```

## Find største værdi og hvor den er

Du har en kurve og vil vide, **hvornår** højden er størst:

```python
t = np.linspace(0, 2, 201)
h = 10 * t - 4.91 * t**2

i = np.argmax(h)         # pladsnummeret for den største værdi
print(f"Største højde {h[i]:.2f} m ved t = {t[i]:.2f} s")
```

{{% details "Vis output" %}}

```text
Største højde 5.09 m ved t = 1.02 s
```

{{% /details %}}

`np.argmin` giver pladsen for den mindste værdi. Med en liste: `i = liste.index(max(liste))`.

**Hvornår krydser kurven en bestemt værdi?** Find det punkt, der ligger tættest på:

```python
i = np.argmin(np.abs(h - 3))       # tættest på h = 3 m
print(f"h ≈ 3 m ved t = {t[i]:.2f} s")
```

{{% details "Vis output" %}}

```text
h ≈ 3 m ved t = 1.67 s
```

{{% /details %}}

## Fysiske konstanter

```python
import scipy.constants as const

const.g          # 9.80665      tyngdeacceleration (standard)
const.c          # 299792458    lysets fart
const.h          # 6.626e-34    Plancks konstant
const.e          # 1.602e-19    elementarladningen
const.k          # 1.381e-23    Boltzmanns konstant
const.N_A        # 6.022e23     Avogadros tal
const.R          # 8.314        gaskonstanten
const.G          # 6.674e-11    gravitationskonstanten
const.m_e        # 9.109e-31    elektronens masse
const.m_p        # 1.673e-27    protonens masse
const.epsilon_0  # 8.854e-12    vakuumpermittiviteten
const.u          # 1.661e-27    atomar masseenhed
```

> I Danmark bruger vi ofte $g = 9{,}82\ \text{m/s}^2$. Så skriv bare `g = 9.82` selv.

## Dictionary – opslagstabel

En dictionary slår op med et **navn** i stedet for et nummer:

```python
M = {"H": 1.008, "C": 12.01, "O": 16.00, "Na": 22.99, "Cl": 35.45}

M["O"]                          # 16.0
M_vand = 2 * M["H"] + M["O"]    # 18.016
M["N"] = 14.01                  # tilføj et nyt grundstof

for stof, masse in M.items():   # løb gennem det hele
    print(stof, masse)
```

{{% details "Vis output" %}}

```text
H 1.008
C 12.01
O 16.0
Na 22.99
Cl 35.45
N 14.01
```

{{% /details %}}

**Tuple** – som en liste, men kan ikke ændres. Bruges fx når en funktion giver flere ting tilbage:

```python
punkt = (2.0, 3.5)
x, y = punkt          # pak ud i to variabler
```

## Tekst (strings)

```python
navn = "Kobber"
tekst = 'Enkelt eller dobbelt anførselstegn – det er lige meget'

navn + " og zink"          # "Kobber og zink"    sæt tekst sammen
navn * 3                   # "KobberKobberKobber"
len(navn)                  # 6
navn.upper()               # "KOBBER"
navn.lower()               # "kobber"
"9,82".replace(",", ".")   # "9.82"  skift komma til punktum
"a;b;c".split(";")         # ["a", "b", "c"]  del op
```

**Tal ind i tekst** – brug en f-string:

```python
m = 2.5
print(f"Massen er {m} kg")
```

{{% details "Vis output" %}}

```text
Massen er 2.5 kg
```

{{% /details %}}

Alt om f-strings, decimaler og betydende cifre: [Print og f-strings]({{< relref "/docs/python/snippets/print-fstrings" >}}).

## Indlæs data fra en fil

**Hurtigst: Kopiér tallene ind direkte.** Har du få målinger i et regneark, så kopier søjlen og sæt kommaer imellem:

```python
t = np.array([0.0, 0.5, 1.0, 1.5, 2.0])
s = np.array([0.0, 1.2, 4.9, 11.0, 19.6])
```

> Har du kopieret tal med **komma** fra et dansk regneark, så brug *Søg og erstat* (Ctrl + H) i VSCodium/Jupyter og skift `,` til `.` **før** du sætter kommaerne mellem tallene.

**Excel-fil med pandas:**

```python
import pandas as pd

data = pd.read_excel("maalinger.xlsx")     # filen skal ligge i samme mappe som notebooken
print(data.head())                          # vis de første 5 rækker

t = data["t"].to_numpy()                    # søjlen med overskriften "t" som array
s = data["s"].to_numpy()
```

Kræver pakken `openpyxl`: `pip install openpyxl`.

**CSV-fil fra dansk Excel eller Logger Pro** (semikolon og decimalkomma):

```python
data = pd.read_csv("maalinger.csv", sep=";", decimal=",")
```

**Tekstfil med numpy** (to søjler med tal adskilt af mellemrum eller tabulator, første linje er overskrifter):

```python
t, s = np.loadtxt("maalinger.txt", skiprows=1, unpack=True)
```

**Søjlenavne med enheder** som `"t (s)"` virker også: `data["t (s)"]`. Se alle søjlenavne med `print(data.columns)`.

## Gem data i en fil

**Til Excel:**

```python
import pandas as pd

tabel = pd.DataFrame({"t / s": t, "s / m": s, "v / (m/s)": s / t})
tabel.to_excel("resultater.xlsx", index=False)
```

**Til en tekstfil:**

```python
with open("resultater.txt", "w") as fil:      # "w" = skriv (overskriver), "a" = tilføj
    fil.write("t\ts\n")                        # \t = tabulator, \n = ny linje
    for t_i, s_i in zip(t, s):
        fil.write(f"{t_i}\t{s_i}\n")
```

**Læs en tekstfil linje for linje:**

```python
with open("resultater.txt", "r") as fil:
    for linje in fil:
        print(linje.strip())       # strip fjerner linjeskiftet til sidst
```

## Typiske fejlbeskeder

Læs **sidste linje** i fejlbeskeden først – den fortæller, hvad der er galt. Linjen med `---->` viser, hvor fejlen er.

| Fejlbesked | Typisk årsag | Løsning |
|---|---|---|
| `SyntaxError: invalid syntax` | Manglende kolon, parentes eller anførselstegn | Tjek linjen (og linjen før!) |
| `SyntaxError: invalid decimal literal` | `2m` eller `3x` | Skriv `2*m` |
| `IndentationError` | Forkert indrykning | Ryk ind med 4 mellemrum under `for`, `if`, `def` |
| `NameError: name 'np' is not defined` | Du har ikke kørt `import numpy as np` | Kør første celle (eller *Run All*) |
| `NameError: name 'x' is not defined` | Stavefejl, eller cellen med `x` er ikke kørt | Python skelner mellem `X` og `x` |
| `TypeError: can't multiply sequence by non-int of type 'float'` | Du ganger en **liste** med et decimaltal | Lav den om: `np.array(liste)` |
| `TypeError: unsupported operand type(s) for ^` | Du har skrevet `x^2` | Skriv `x**2` |
| `TypeError: 'int' object is not callable` | `2(x+1)` – manglende gangetegn | Skriv `2*(x+1)` |
| `ValueError: x and y must have same first dimension` | `plt.plot(x, y)` med forskellig længde | Tjek `len(x)` og `len(y)` |
| `IndexError: list index out of range` | Du spørger efter plads 5 i en liste med 5 tal | Sidste plads er `len(liste) - 1` eller `-1` |
| `ZeroDivisionError` | Division med 0 | Første tid er ofte 0 – start fra `t[1:]` |
| `RuntimeWarning: divide by zero` | Samme med numpy | Samme |
| `ModuleNotFoundError` | Pakken er ikke installeret | `pip install pakkenavn` |
| `FileNotFoundError` | Filen ligger et andet sted, eller navnet er stavet forkert | Læg filen i samme mappe som notebooken |
| `KeyError: 't'` | Søjlen hedder noget andet i Excel-filen | `print(data.columns)` |
| `OptimizeWarning: Covariance … could not be estimated` | `curve_fit` kan ikke finde en løsning | Giv gode startgæt med `p0=[…]` |

{{% hint warning %}}
**Lumske fejl uden fejlbesked:**

- `g = 9,82` giver **ikke** en fejl, men laver en tuple `(9, 82)`. Brug punktum.
- `np.log(x)` er $\ln(x)$, ikke $\log(x)$.
- `np.sin(30)` er sinus til 30 **radianer**.
- `3^2` giver `1` (ikke 9) uden fejlbesked, når tallene er heltal. Potens er altid `**`.
- `zip` stopper ved den korteste liste.
- Har du rettet en celle, skal du køre den igen – og cellerne under den.
{{% /hint %}}

## Genveje i Jupyter og VSCodium

| Genvej | Gør |
|---|---|
| **Shift + Enter** | Kør cellen og gå til næste |
| **Ctrl + Enter** | Kør cellen og bliv stående |
| **Tab** | Gør ordet færdigt (fx `np.lin` + Tab → `np.linspace`) |
| **Shift + Tab** | Vis hjælp til funktionen, markøren står i (Jupyter) |
| **Ctrl + /** | Gør markerede linjer til kommentarer (`#`) og tilbage |
| **Esc**, så **A** / **B** | Ny celle over / under |
| **Esc**, så **M** / **Y** | Lav cellen om til Markdown / kode |
| **Esc**, så **D D** | Slet cellen |
| *Restart & Run All* | Start forfra og kør alt – løser mange mærkelige fejl |

**Hjælp til en funktion:**

```python
help(np.linspace)     # virker alle steder
np.linspace?          # kun i Jupyter
```

**Kommentarer:**

```python
# Alt efter havelågen ignoreres af Python
g = 9.82   # tyngdeacceleration i m/s²
```

**Gør figurer skarpere i Jupyter:**

```python
%config InlineBackend.figure_format = "retina"
```
