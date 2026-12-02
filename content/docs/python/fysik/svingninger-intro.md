---
title: "Svingninger – intro"
weight: 1
---

# Svingninger i tid og rum

En svingning er en bevægelse, der gentager sig. På denne side ser vi på to slags:

- **Svingninger i tid:** én ting, der bevæger sig op og ned, fx en gummiand på en sø.
- **Svingninger i rum:** formen på en streng, der svinger – grundtone og overtoner.

Begge dele kan beskrives med en sinusfunktion, og begge dele kan du tegne med få linjer Python.

## Svingninger i tid

Tænk på en gummiand på en sø. Du kaster en sten i vandet, og gummianden begynder at bevæge sig op og ned. En graf af andens position som funktion af tiden er en sinussvingning.

Kig på grafen herunder. Gummiandens bevægelse følger grafen fra start til slut. Sinus er løbet igennem én hel periode, altså én omgang på enhedscirklen fra $0$ til $2\pi \approx 6{,}28$.

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 200)   # vinkler fra 0 til 2π radianer
y = np.sin(x)

plt.figure(figsize=(10, 2.5))
plt.plot(x, y)
plt.axvline(np.pi, color="red", linestyle="--")
plt.text(np.pi + 0.1, 0.5, r"$\pi$", color="red", fontsize=12)
plt.axvline(2*np.pi, color="blue", linestyle="--")
plt.text(2*np.pi - 0.4, 0.5, r"$2\pi$", color="blue", fontsize=12)
plt.xlabel(r"vinklen $\theta$ i radianer (fra 0 til $2\pi \approx 6{,}28$)")
plt.ylabel(r"$\sin(\theta)$")
plt.grid()
plt.show()
```

![Sinus fra 0 til 2π med lodrette linjer ved π og 2π](/img/python/fysik/sinus-0-2pi.svg)

### Fra vinkel til tid

Gummianden bruger tiden $T$ – **perioden** – på at komme én gang op og ned. Sinus skal have en vinkel $\theta$ som argument, men vi vil gerne have tiden $t$ ud ad x-aksen i stedet.

Når gummianden har bevæget sig én omgang op og ned, har vinklen gennemløbet $0 \rightarrow 2\pi$ på tiden $T$. Derfor kan vi erstatte $\theta$ med $\frac{2\pi}{T}\cdot t$:

$$
\begin{aligned}
y &= \sin(\theta) \\
y &= \sin\left(\frac{2\pi}{T}\cdot t\right)
\end{aligned}
$$

{{% hint info %}}
**Lille opgave**

Gør dig klart, hvorfor $\theta$ kan erstattes med $\frac{2\pi}{T}\cdot t$. Sæt fx $t = \frac{T}{4}$, $t = \frac{T}{2}$ og $t = T$ ind i formlen. Hvilken vinkel $\theta$ får du, og hvad er sinus til den vinkel? Passer det med figuren ovenfor?
{{% /hint %}}

{{% details "Svar på den lille opgave" %}}
| $t$ | $\theta = \frac{2\pi}{T}\cdot t$ | $\sin(\theta)$ |
|---|---|---|
| $0$ | $0$ | $0$ |
| $\frac{T}{4}$ | $\frac{\pi}{2}$ | $1$ (toppen) |
| $\frac{T}{2}$ | $\pi$ | $0$ (den røde linje) |
| $T$ | $2\pi$ | $0$ (den blå linje – én omgang er gået) |

Tiden $T$ svarer altså præcis til én omgang på enhedscirklen.
{{% /details %}}

### Vinkelhastigheden ω

Brøken $\frac{2\pi}{T}$ bruges så tit i fysik, at den har fået sit eget bogstav: omega, $\omega$. Den kaldes **vinkelhastigheden** og fortæller, hvor hurtigt vinklen gennemløbes:

$$\omega = \frac{\text{vinkel i radianer}}{\text{tid}} = \frac{2\pi}{T}$$

Enheden for $\omega$ er $\frac{\text{rad}}{\text{s}}$. Vi kan nu skrive svingningen sådan her, hvor $A$ er **amplituden** (det største udsving):

$$
\begin{aligned}
y(t) &= A\cdot\sin(\theta) \\
&= A\cdot\sin\left(\frac{2\pi}{T}\cdot t\right) \\
&= A\cdot\sin(\omega \cdot t)
\end{aligned}
$$

Husk også sammenhængen mellem periode og **frekvens**: $f = \frac{1}{T}$, med enheden Hz $= \frac{1}{\text{s}}$.

```python
import numpy as np
import matplotlib.pyplot as plt

T = 2                   # periode i s
A = 1                   # amplitude i m
omega = 2*np.pi / T     # vinkelhastighed i rad/s
f = 1 / T               # frekvens i Hz

t = np.linspace(0, 2*T, 400)    # tiden fra 0 til 2T
y = A * np.sin(omega * t)

plt.figure(figsize=(10, 3))
plt.plot(t, y)
plt.axvline(T, color="red", linestyle="--", label="én periode")
plt.text(T - 0.15, 0.5, "T", color="red", fontsize=12)
plt.axvline(2*T, color="blue", linestyle="--", label="to perioder")
plt.text(2*T - 0.25, 0.5, "2T", color="blue", fontsize=12)
plt.title(f"Svingning med T = {T} s og f = {f} Hz")
plt.xlabel("tid t (s)")
plt.ylabel(f"udsving y (m), A = {A} m")
plt.grid()
plt.legend(loc="lower left")
plt.show()
```

![Sinussvingning over to perioder med T = 2 s](/img/python/fysik/svingning-tid.svg)

{{% hint info %}}
**Prøv selv**

- Sæt `T = 0.5`. Hvor mange svingninger kan du nu se på grafen, og hvad er frekvensen?
- Sæt `A = 0.3`. Hvad ændrer sig på grafen – og hvad gør *ikke*?
{{% /hint %}}

## Svingninger i rum

Nu ser vi på en streng, der er spændt fast i begge ender, fx på en guitar. Strengen kan svinge på flere måder, og hver måde har sin egen bølgelængde $\lambda$:

| Svingning | Bølgelængde |
|---|---|
| grundtone | $\lambda = 2L$ |
| 1. overtone | $\lambda = L$ |
| 2. overtone | $\lambda = \frac{2}{3}L$ |
| … | … |

Her fokuserer vi på én svingning ad gangen.

### Grundtone og overtoner

En streng med længden $L = 1{,}2\ \text{m}$ svinger i sin grundtone, dvs. $\lambda = 2L$. Formen på strengen er igen en sinusfunktion – men nu af stedet $x$ i stedet for tiden $t$:

$$
\begin{aligned}
y &= \sin(\theta) \\
y &= \sin\left(\frac{2\pi}{\lambda}\cdot x\right) \\
y &= \sin(k\cdot x)
\end{aligned}
$$

Tallet $k = \frac{2\pi}{\lambda}$ kaldes **bølgetallet**. Det spiller samme rolle for stedet $x$, som $\omega$ gør for tiden $t$. Bølgetallet er forskelligt for hver overtone:

$$
\begin{aligned}
k_{\text{grundtone}} &= \frac{2\pi}{2L} = \frac{\pi}{L} \\
k_{\text{1. overtone}} &= \frac{2\pi}{L} \\
k_{\text{2. overtone}} &= \frac{2\pi}{\frac{2}{3}L} = \frac{3\pi}{L}
\end{aligned}
$$

### Plot af grundtonen og de to første overtoner

Strengen er spændt op mellem $x = 0$ og den blå lodrette linje ved $x = L$. Det grå område til højre er ikke en del af strengen – det viser bare, hvordan sinuskurven ville fortsætte.

```python
import numpy as np
import matplotlib.pyplot as plt

L = 1.2                          # strengens længde i m
x = np.linspace(0, 2*L, 500)     # x-aksen går fra 0 til 2L

navne = ["Grundtone", "1. overtone", "2. overtone"]
lambdaer = [2*L, L, 2/3*L]       # bølgelængderne i m

for navn, lam in zip(navne, lambdaer):
    k = 2*np.pi / lam            # bølgetallet i rad/m
    y = np.sin(k * x)

    plt.figure(figsize=(10, 2.5))
    plt.plot(x, y)
    plt.axvspan(L, 2*L, color="grey", alpha=0.15)    # her er der ingen streng
    plt.axvline(L, color="blue", linestyle="--", label=f"strengens ende, L = {L} m")
    plt.title(f"{navn}: L = {L} m og λ = {lam:.2f} m")
    plt.xlabel("afstand langs strengen x (m)")
    plt.ylabel("udsving")
    plt.ylim(-1.8, 1.2)       # plads til forklaringen
    plt.grid()
    plt.legend(loc="lower left")
    plt.show()
```

![Grundtone på en streng: en halv bølgelængde passer på strengen](/img/python/fysik/streng-grundtone.svg)

![1. overtone: en hel bølgelængde passer på strengen](/img/python/fysik/streng-overtone1.svg)

![2. overtone: halvanden bølgelængde passer på strengen](/img/python/fysik/streng-overtone2.svg)

{{% hint info %}}
**Prøv selv**

- Læg en 3. overtone til listerne `navne` og `lambdaer`. Hvilken bølgelængde skal den have?
- Se på alle graferne: Hvilken værdi har udsvinget altid ved $x = 0$ og ved $x = L$? Hvorfor skal det være sådan for en streng, der er spændt fast i begge ender?
{{% /hint %}}

{{% details "Svar" %}}
- Mønstret er $\lambda_n = \frac{2L}{n}$, hvor $n = 1$ er grundtonen. Den 3. overtone er $n = 4$, så $\lambda = \frac{2L}{4} = \frac{L}{2} = 0{,}6\ \text{m}$. Tilføj `"3. overtone"` til `navne` og `L/2` til `lambdaer`.
- Udsvinget er altid $0$ i begge ender. Enderne sidder fast og kan ikke bevæge sig – de er altid **knuder**.
{{% /details %}}
