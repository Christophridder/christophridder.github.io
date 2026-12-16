---
Title: Logaritmer
type: docs
description: "opgaver til logaritme"
weight: 20
---
# Logaritmer — Opgaveark

**Fysik A — Træning i logaritmeregler**

---

## Regler du skal kende

### Definitioner

$$\log_{10}(x) = a \iff 10^a = x$$
$$\ln(x) = a \iff e^a = x \qquad (e \approx 2{,}718)$$

### Regneregler (gælder for både $\log$ og $\ln$)

| Regel         | Formel                                               | Eksempel                                                    |
|---------------|------------------------------------------------------|-------------------------------------------------------------|
| **Produktregel**  | $\log(a \cdot b) = \log(a) + \log(b)$                | $\log(100 \cdot 1000) = \log(100) + \log(1000) = 2 + 3 = 5$ |
| **Kvotientregel** | $\log\left(\dfrac{a}{b}\right) = \log(a) - \log(b)$ | $\log\left(\dfrac{1000}{10}\right) = 3 - 1 = 2$            |
| **Potensregel**   | $\log(a^n) = n \cdot \log(a)$                        | $\log(10^5) = 5 \cdot \log(10) = 5$                         |
| **Log af 1**      | $\log(1) = 0$                                        | $\ln(1) = 0$                                                |
| **Log af basen**  | $\log(10) = 1$                                       | $\ln(e) = 1$                                                |
| **Invers**        | $10^{\log(x)} = x$                                   | $e^{\ln(x)} = x$                                            |
| **Baseskift**     | $\log_b(x) = \dfrac{\ln(x)}{\ln(b)}$                 | $\log_2(8) = \dfrac{\ln 8}{\ln 2} = 3$                      |

### Isolering af eksponent — bruges meget i fysik!

$$A = A_0 \cdot e^{-\lambda t} \implies t = \frac{\ln\left(\dfrac{A_0}{A}\right)}{\lambda}$$

$$N = N_0 \cdot 10^{k t} \implies t = \frac{\log\left(\dfrac{N}{N_0}\right)}{k}$$

---

---

## Del 1 — Rene regneregler (uden lommeregner)

*Løs opgaverne ved at anvende reglerne ovenfor. Skriv hvert mellemtrin.*

---

### Opgave 1

Beregn uden lommeregner:
$$\log(10^7)$$

**Svar:** \_____\_

---

### Opgave 2

Beregn uden lommeregner:
$$\log(100 \cdot 10^5)$$

**Svar:** \_____\_

---

### Opgave 3

Beregn uden lommeregner:
$$\log\left(\frac{10^8}{10^3}\right)$$

**Svar:** \_____\_

---

### Opgave 4

Beregn uden lommeregner:
$$\ln(e^{4})$$

**Svar:** \_____\_

---

### Opgave 5

Beregn uden lommeregner:
$$\ln\left(\frac{1}{e^3}\right)$$

**Svar:** \_____\_

---

### Opgave 6

Omskriv til ét logaritmeudtryk:
$$\log(3) + \log(4) - \log(6)$$

**Svar:** \_____\_

---

### Opgave 7

Omskriv til ét logaritmeudtryk og beregn:
$$2\cdot\log(5) + \log(4)$$

*Hint: Brug potensreglen på det første led, og saml til sidst med produktreglen.*

**Svar:** \_____\_

---

### Opgave 8

Løs ligningen for $x$:
$$10^x = 500$$

**Svar:** \_____\_

---

### Opgave 9

Løs ligningen for $x$:
$$e^{2x} = 20$$

**Svar:** \_____\_

---

### Opgave 10

Løs ligningen for $t$:
$$3 = 12 \cdot e^{-0{,}5 \cdot t}$$

*Dette er formen du møder ved radioaktivt henfald og eksponentiel dæmpning.*

**Svar:** \_____\_

---

---

## Del 2 — Fysikopgaver med logaritmer

*Her bruges logaritmer til at isolere en ubekendt — præcis som i fysik A.*

---

### Opgave 11 — Radioaktivt henfald

Aktiviteten af et radioaktivt stof falder som:
$$A(t) = A_0 \cdot e^{-\lambda t}$$

Et stof har $A_0 = 800$ Bq og $\lambda = 0{,}035 \ \text{s}^{-1}$.

**a)** Hvornår er aktiviteten faldet til $100$ Bq?

**b)** Hvad er halveringstiden $T_{1/2}$?

*Hint til b: Sæt $A = \frac{A_0}{2}$ og isoler $t$.*

**Svar a:** \_____\_  
**Svar b:** \_____\_

---

### Opgave 12 — Lydstyrke i decibel

Lydstyrken i decibel er defineret som:
$$L = 10 \cdot \log\left(\frac{I}{I_0}\right) \quad \text{dB}$$

hvor $I_0 = 10^{-12} \ \text{W/m}^2$ er høregrænsen.

**a)** En koncert har lydintensiteten $I = 0{,}1 \ \text{W/m}^2$. Beregn lydstyrken i dB.

**b)** En lyd måles til $85$ dB. Hvad er intensiteten i W/m²?

**Svar a:** \_____\_  
**Svar b:** \_____\_

---

### Opgave 13 — Befolkningsvækst

En bakteriekultur vokser eksponentielt:
$$N(t) = N_0 \cdot e^{k t}$$

Ved $t = 0$ er der $N_0 = 500$ bakterier. Efter $3$ timer er der $4000$ bakterier.

**a)** Bestem vækstraten $k$.

**b)** Hvornår er der $10^6$ bakterier?

**Svar a:** \_____\_  
**Svar b:** \_____\_

---

### Opgave 14 — pH-værdi

pH er defineret som:
$$\text{pH} = -\log[\text{H}^+]$$

hvor $[\text{H}^+]$ er koncentrationen af H⁺-ioner i mol/L.

**a)** Rent vand har $[\text{H}^+] = 10^{-7}$ mol/L. Hvad er pH?

**b)** En syre har pH = 3,5. Hvad er $[\text{H}^+]$?

**c)** Hvis $[\text{H}^+]$ fordobles — hvor meget ændrer pH sig så?

*Hint til c: Brug logaritmereglerne til at finde $\Delta\text{pH}$.*

**Svar a:** \_____\_  
**Svar b:** \_____\_  
**Svar c:** \_____\_

---

### Opgave 15 — Jordskælv og Richterskalaen

Richterskalaen er logaritmisk:
$$M = \log\left(\frac{A}{A_0}\right)$$

Et jordskælv måles til $M = 6{,}0$. Et andet måles til $M = 8{,}0$.

**a)** Hvor mange gange større er amplituden $A$ ved det stærkeste jordskælv?

**b)** Energien frigivet er proportional med $10^{1{,}5M}$. Hvor mange gange mere energi frigives ved $M = 8{,}0$ end ved $M = 6{,}0$?

**Svar a:** \_____\_  
**Svar b:** \_____\_

---

---

## Del 3 — Grafer og logaritmisk skala

*Kør Python-kodecellerne nedenfor og besvar spørgsmålene. Kopiér koden ind i fx VS Code eller en Jupyter notebook. Har du brug for at genopfriske, hvordan man læser et log-plot, så læs [Logaritmer-start]({{< relref "logaritmer-start.md" >}}) først.*

**Huskeregel:** Hvis $y = b \cdot a^x$, så er $\log(y) = \log(a)\cdot x + \log(b)$. I et plot med $\log(y)$ op ad aksen er grafen en ret linje med hældningen $\log(a)$ og skæringen $\log(b)$.

---

### Opgave 16 — Samme funktion, to akser

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 6, 100)
y = 5 * 3**x

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.plot(x, y)
ax1.set_title("Almindelig y-akse")
ax2.plot(x, y)
ax2.set_yscale("log")
ax2.set_title("Logaritmisk y-akse")
for ax in (ax1, ax2):
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.grid(True, which="both")
plt.show()
```

**a)** Beskriv formen af grafen i de to plot.

**b)** Aflæs på den logaritmiske akse: Hvor langt skal $x$ gå, før $y$ er blevet 10 gange større (fx fra 10 til 100)?

**c)** Brug dit svar fra b) til at bestemme $a = 10^{1/\Delta x}$. Passer det med forskriften?

**Svar a:** \_____\_  
**Svar b:** \_____\_  
**Svar c:** \_____\_

---

### Opgave 17 — Find forskriften fra en ret linje

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 1, 2, 3, 4, 5])
y = np.array([2.0, 3.0, 4.5, 6.75, 10.1, 15.2])

logy = np.log10(y)
haeldning, skaering = np.polyfit(x, logy, 1)   # ret linje gennem (x, log(y))
print("hældning =", haeldning, " skæring =", skaering)

plt.plot(x, logy, "o", label="målinger")
plt.plot(x, haeldning * x + skaering, label="tendenslinje")
plt.xlabel("x"); plt.ylabel("log(y)"); plt.legend(); plt.grid(True)
plt.show()
```

**a)** Ligger punkterne på en ret linje? Hvad fortæller det om sammenhængen mellem $x$ og $y$?

**b)** Bestem $a = 10^{\text{hældning}}$ og $b = 10^{\text{skæring}}$, og skriv forskriften $y = b \cdot a^x$.

**c)** Med hvor mange procent vokser $y$, hver gang $x$ vokser med 1?

**Svar a:** \_____\_  
**Svar b:** \_____\_  
**Svar c:** \_____\_

---

### Opgave 18 — Halveringstid fra et log-plot

I et forsøg med en isotopgenerator måles tælletallet fra barium-137m (baggrunden er trukket fra):

```python
import numpy as np
import matplotlib.pyplot as plt

t = np.array([0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330])                  # s
A = np.array([1579, 1217, 1157, 980, 858, 754, 612, 574, 486, 511, 390, 330])       # tællinger pr. 10 s

haeldning, skaering = np.polyfit(t, np.log10(A), 1)
print("hældning =", haeldning, "1/s   skæring =", skaering)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.plot(t, A, "o"); ax1.set_ylabel("A (tællinger pr. 10 s)")
ax2.plot(t, np.log10(A), "o")
ax2.plot(t, haeldning * t + skaering)
ax2.set_ylabel("log(A)")
for ax in (ax1, ax2):
    ax.set_xlabel("t (s)"); ax.grid(True)
plt.show()
```

**a)** Hvorfor ligger punkterne ikke *præcis* på linjen?

**b)** Bestem halveringstiden ud fra hældningen med $T_{1/2} = \dfrac{-\log 2}{\text{hældning}}$.

**c)** Slå halveringstiden for Ba-137m op, og sammenlign med dit resultat.

**d)** Prøv at aflæse halveringstiden direkte på den venstre graf. Hvilken metode er mest præcis, og hvorfor?

**Svar a:** \_____\_  
**Svar b:** \_____\_  
**Svar c:** \_____\_  
**Svar d:** \_____\_

---

### Opgave 19 — Decibel på en logaritmisk x-akse

```python
import numpy as np
import matplotlib.pyplot as plt

I0 = 1e-12                          # W/m^2
I = np.logspace(-12, 1, 200)        # fra høregrænsen til smertegrænsen
L = 10 * np.log10(I / I0)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.plot(I, L); ax1.set_title("Almindelig I-akse")
ax2.plot(I, L); ax2.set_xscale("log"); ax2.set_title("Logaritmisk I-akse")
for ax in (ax1, ax2):
    ax.set_xlabel("I (W/m²)"); ax.set_ylabel("L (dB)"); ax.grid(True, which="both")
plt.show()
```

**a)** Hvorfor er den venstre graf næsten ubrugelig?

**b)** Hvad er hældningen af linjen i den højre graf, målt i dB pr. 10-gang i intensitet?

**c)** En trompet giver 90 dB. Hvad giver 10 trompeter? Hvorfor lyder det kun ca. dobbelt så højt og ikke 10 gange så højt?

**Svar a:** \_____\_  
**Svar b:** \_____\_  
**Svar c:** \_____\_

---

### Opgave 20 — Log-log plot: Keplers 3. lov

Når **begge** akser er logaritmiske, bliver en **potensfunktion** $y = b \cdot x^n$ en ret linje, fordi $\log(y) = n \cdot \log(x) + \log(b)$. Hældningen er nu eksponenten $n$.

```python
import numpy as np
import matplotlib.pyplot as plt

navne = ["Merkur", "Venus", "Jorden", "Mars", "Jupiter", "Saturn", "Uranus", "Neptun"]
a = np.array([0.387, 0.723, 1.000, 1.524, 5.203, 9.537, 19.19, 30.07])   # middelafstand til Solen (AU)
T = np.array([0.241, 0.615, 1.000, 1.881, 11.86, 29.46, 84.01, 164.8])  # omløbstid (år)

n, skaering = np.polyfit(np.log10(a), np.log10(T), 1)
print("hældning n =", n, "  skæring =", skaering)

plt.loglog(a, T, "o")
for navn, ai, Ti in zip(navne, a, T):
    plt.annotate(navn, (ai, Ti))
plt.xlabel("a (AU)"); plt.ylabel("T (år)"); plt.grid(True, which="both")
plt.show()
```

**a)** Hvad er hældningen $n$? Skriv sammenhængen som $T = b \cdot a^n$.

**b)** Vis, at det er det samme som Keplers 3. lov: $T^2 \propto a^3$.

**c)** Hvorfor er der ingen plads til at se de inderste planeter, hvis du bruger almindelige akser?

**Svar a:** \_____\_  
**Svar b:** \_____\_  
**Svar c:** \_____\_
