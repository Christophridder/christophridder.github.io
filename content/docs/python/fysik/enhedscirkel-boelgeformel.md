---
title: "Enhedscirklen og bølgeformlen"
weight: 2
---

# Enhedscirklen og bølgeformlen

Figurerne på siden er lavet med Python. Du kan sagtens springe koden over, hvis du kun er interesseret i fysikken.

Siden forklarer, hvorfor man kan skrive svingninger i tid og rum sådan her:

- **Svingninger i tid:** $\sin(\omega t)$
- **Bølger i rum:** $\sin(kx)$
- **Bølger i rum og tid** (Fysik A): $\sin(kx - \omega t)$

Forklaringen gemmer sig i enhedscirklen. Læs evt. [Svingninger – intro]({{< relref "/docs/python/fysik/svingninger-intro" >}}) først.

## Enhedscirklen

En enhedscirkel er en cirkel med radius $1$. I fysik skal der enheder på, så forestil dig en snor med længden $1\ \text{m}$, der drejer rundt om centrum.

Omkredsen af en cirkel er $2\pi r$, så omkredsen af en cirkel med radius $1\ \text{m}$ er

$$O_{\text{enhedscirkel}} = 2\pi\ \text{m} \approx 6{,}28\ \text{m}$$

### Radianer

En snor med længden $2\pi\ \text{m} \approx 6{,}28\ \text{m}$ passer altså præcis én gang rundt om enhedscirklen.

Tegn en linje fra centrum skråt op med vinklen $\theta$, fx $30^\circ$ (den lilla stiplede linje i figuren nedenfor). **Vinklen i radianer** er længden af det stykke af snoren, der ligger langs cirklen fra x-aksen op til det sted, hvor linjen rammer cirklen.

Projektionen af linjen ned på x-aksen kaldes **cosinus** (rød), og projektionen ind på y-aksen kaldes **sinus** (blå):

$$
\begin{aligned}
x &= \cos(\theta) \\
y &= \sin(\theta)
\end{aligned}
$$

Det betyder:

- $\sin(\theta)$ er **højden** af punktet på cirklen.
- $\cos(\theta)$ er den **vandrette position** af punktet.

```python
import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0, 2*np.pi, 500)    # vinkler hele vejen rundt
v = np.pi / 6                           # den vinkel vi tegner: 30° = π/6

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

# Venstre: enhedscirklen
ax1.plot(np.cos(theta), np.sin(theta))
ax1.plot([0, np.cos(v)], [0, np.sin(v)], color="purple", linestyle="--", label=r"$\theta = \frac{\pi}{6}$")
ax1.plot([0, np.cos(v)], [0, 0], color="red", linestyle=":", label=r"$\cos(\theta)$")
ax1.plot([0, 0], [0, np.sin(v)], color="blue", linestyle=":", label=r"$\sin(\theta)$")
ax1.scatter([np.cos(v)], [0], color="red")
ax1.scatter([0], [np.sin(v)], color="blue")
ax1.axhline(0, color="gray", linewidth=1)
ax1.axvline(0, color="gray", linewidth=1)
ax1.set_aspect("equal")
ax1.set_title("Enhedscirklen")
ax1.set_xlabel(r"$\cos(\theta)$")
ax1.set_ylabel(r"$\sin(\theta)$")
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=3)   # under figuren
ax1.grid()

# Højre: sin og cos som funktion af vinklen
ax2.plot(theta, np.sin(theta), color="blue", label=r"$\sin(\theta)$")
ax2.plot(theta, np.cos(theta), color="red", label=r"$\cos(\theta)$")
ax2.axvline(v, color="purple", linestyle="--", label=r"$\theta = \frac{\pi}{6}$")
ax2.axvline(np.pi, color="green", linestyle="--", label=r"$\theta = \pi$")
ax2.axvline(2*np.pi, color="black", linestyle="--", label=r"$\theta = 2\pi$")
ax2.axhline(0, color="black", linewidth=1)
ax2.set_title("sin og cos som funktion af vinklen")
ax2.set_xlabel(r"$\theta$ (radianer)")
ax2.set_ylabel("y")
ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=3)
ax2.grid()

plt.tight_layout()
plt.show()
```

![Enhedscirklen med vinklen π/6 og projektionerne cos og sin, og ved siden af graferne for sin og cos fra 0 til 2π](/img/python/fysik/enhedscirkel.svg)

### Svingninger overalt

Forestil dig en prik, der kører rundt på cirklen med konstant fart. Højden $y = \sin(\theta)$ er det, vi opfatter som en svingning. En graf af højden som funktion af tiden er en graf af svingningen.

Mange periodiske bevægelser kan skrives med sinus eller cosinus:

- en masse i en fjeder, der svinger op og ned: $y = \sin\left(\frac{2\pi}{T}\cdot t\right)$
- et barn på en gynge med snorlængden $L$:
  - vandret position: $x = L\cdot\sin\left(\frac{2\pi}{T}\cdot t\right)$
  - lodret position: $y = -L\cdot\cos\left(\frac{2\pi}{T}\cdot t\right)$
- tidevandet, som har en periode på ca. 12,4 timer
- en guitarstreng: $y(x, t) = \sin\left(kx - \frac{2\pi}{T}\cdot t\right)$
- vekselstrøm: $U(t) = U_0\cdot\sin\left(\frac{2\pi}{T}\cdot t\right)$
- solens højde på himlen i løbet af en dag
- temperaturen et bestemt sted på Jorden over et år – her er $T = 1$ år

## Svingninger i tid: forklaring på ωt

En svingning i tid tegnes med tiden $t$ ud ad x-aksen og udsvinget op ad y-aksen. Det største udsving kaldes **amplituden**.

Prikken kører rundt med en bestemt vinkel pr. tid. Det kalder man **vinkelhastigheden** $\omega$ (omega):

| | Definition | Enhed |
|---|---|---|
| Almindelig hastighed | $v = \frac{\text{strækning}}{\text{tid}}$ | $\frac{\text{m}}{\text{s}}$ |
| Vinkelhastighed | $\omega = \frac{\text{vinkel}}{\text{tid}}$ | $\frac{\text{rad}}{\text{s}}$ |

### Cykl rundt om enhedscirklen

Perioden $T$ er den tid, det tager at komme én gang rundt – hele vejen på $2\pi\ \text{m}$. Forestil dig, at du cykler rundt på enhedscirklen med konstant fart. Så er din fart

$$v_{\text{cykel}} = \frac{\text{afstand}}{\text{tid}} = \frac{2\pi\ \text{m}}{T}$$

Tager det fx $5\ \text{s}$ at komme rundt, er farten $v_{\text{cykel}} = \frac{2\pi\ \text{m}}{5\ \text{s}} = 1{,}26\ \frac{\text{m}}{\text{s}}$.

- **Hele vejen rundt:** Efter tiden $T$ har du cyklet $\frac{2\pi}{T}\cdot T = 2\pi\ \text{m}$. Vinklen i radianer er lig med de meter, du har cyklet: $2\pi$.
- **Halvvejs:** Efter tiden $\frac{T}{2}$ har du cyklet $\pi\ \text{m}$ – en halv omgang.
- **Efter tiden t:** Du har cyklet $\frac{2\pi}{T}\cdot t$ meter.

Vinklen i radianer er netop vejlængden på en cirkel med radius 1. Derfor:

$$\theta = \frac{2\pi}{T}\cdot t = \omega t$$

Når vinklen vokser med tiden, er prikkens højde og vandrette position

$$
\begin{aligned}
y(t) &= \sin(\omega t) \\
x(t) &= \cos(\omega t)
\end{aligned}
$$

Det er en **harmonisk svingning** med amplituden $1$, frekvensen $f = \frac{\omega}{2\pi}$ og perioden $T = \frac{2\pi}{\omega}$.

{{% hint info %}}
**Opsummering og spørgsmål**

En harmonisk svingning er højden af en prik, der kører rundt på enhedscirklen med konstant fart. Se på figuren med enhedscirklen ovenfor og prøv at få sin og cos til at give mening.

Hvorfor starter $\sin$ i $0$, mens $\cos$ starter i $1$?
{{% /hint %}}

{{% details "Svar" %}}
Ved $\theta = 0$ ligger prikken på x-aksen i punktet $(1, 0)$. Højden er $0$, så $\sin(0) = 0$. Den vandrette position er $1$, så $\cos(0) = 1$.
{{% /details %}}

## Svingninger i rum

Forestil dig en guitarstreng eller en lang fjeder, der svinger. Du kigger på bølgen og "fryser" den – som et foto.

- Nu handler det ikke om tid, men om **position** $x$.
- Bølgen beskrives på samme måde som før, bare med bølgelængden $\lambda$ i stedet for perioden $T$.
- For 1. overtone er $\lambda = L$, hvor $L$ er længden af strengen. Vi ser altså én hel svingning mellem de to ender.

$$y(x) = \sin\left(\frac{2\pi}{\lambda}\cdot x\right)$$

Ligesom $\omega$ for tiden definerer vi **bølgetallet** $k$ for stedet:

$$k = \frac{2\pi}{\lambda} \qquad\Rightarrow\qquad y(x) = \sin(kx)$$

Husk, at $\lambda$ – og derfor $k$ – er forskellig for grundtonen og overtonerne.

{{% hint info %}}
**Visualisering**

Kør fingeren hen langs en frossen streng og aflæs højden i hvert punkt. Fingeren beskriver en sinuskurve over én bølgelængde $\lambda$. Vinklen, som sinus regnes ud fra, er $\theta = kx$. Så $\sin(kx)$ er igen bare højden af et punkt på enhedscirklen. Smukt!
{{% /hint %}}

Her er de to slags svingninger ved siden af hinanden. Den øverste er en svingning i **tid** ét bestemt sted. Den nederste er et "foto" af en bølge i **rum** på ét bestemt tidspunkt.

```python
import numpy as np
import matplotlib.pyplot as plt

# Svingning i tid ét sted (fx gummianden)
T = 2                              # periode i s
t = np.linspace(0, 6, 500)         # tid i s
plt.figure(figsize=(10, 2.5))
plt.plot(t, np.sin(2*np.pi/T * t))
plt.title(f"y(t) = sin(ωt): svingning i tid ét sted, T = {T} s")
plt.xlabel("tid t (s)")
plt.ylabel("udsving")
plt.grid()
plt.show()

# Svingning i rum på ét tidspunkt (et "foto" af bølgen)
lam = 3                            # bølgelængde i m
x = np.linspace(0, 6, 500)         # position i m
plt.figure(figsize=(10, 2.5))
plt.plot(x, np.sin(2*np.pi/lam * x))
plt.title(f"y(x) = sin(kx): svingning i rum på ét tidspunkt, λ = {lam} m")
plt.xlabel("position x (m)")
plt.ylabel("udsving")
plt.grid()
plt.show()
```

![Svingning i tid med T = 2 s](/img/python/fysik/svingning-i-tid.svg)

![Svingning i rum med λ = 3 m](/img/python/fysik/svingning-i-rum.svg)

Den øverste graf kunne være en gummiand på vandet. Du måler andens lodrette udsving som funktion af tiden. Efter hver $2\ \text{s}$ er anden det samme sted igen. Men anden bevæger sig kun op og ned – den flytter sig ikke med bølgen hen over vandet!

## Fysik A: Den generelle bølgeformel

Den mest generelle bølge kombinerer begge idéer. Udsvinget afhænger nu af to variable, stedet $x$ og tiden $t$:

$$y(x, t) = \sin(kx - \omega t)$$

- $\omega$ styrer svingningen i tid (fra enhedscirklen).
- $k$ styrer svingningen i rum (bølgelængden).
- Minustegnet betyder, at bølgen bevæger sig **mod højre**.

Figuren viser den samme bølge med $T = 2\ \text{s}$ og $\lambda = 3\ \text{m}$ på fire tidspunkter.

```python
import numpy as np
import matplotlib.pyplot as plt

T = 2                                    # periode i s
lam = 3                                  # bølgelængde i m
omega = 2*np.pi / T                      # vinkelhastighed i rad/s
k = 2*np.pi / lam                        # bølgetal i rad/m

x = np.linspace(0, 4, 500)               # position i m
tidspunkter = [0, 0.2, 0.7, 1.5]         # s

plt.figure(figsize=(10, 4))
for t in tidspunkter:
    y = np.sin(k*x - omega*t)            # skift - til + for at sende bølgen mod venstre
    plt.plot(x, y, label=f"t = {t} s")

plt.title("Bølgen bevæger sig mod højre: y = sin(kx − ωt)")
plt.xlabel("position x (m)")
plt.ylabel("udsving y")
plt.legend(loc="upper left", bbox_to_anchor=(1, 1))   # forklaringen ude til højre
plt.grid()
plt.show()
```

![Bølgen sin(kx − ωt) til fire tidspunkter: den flytter sig mod højre](/img/python/fysik/boelge-mod-hoejre.svg)

### Forstå figuren

- x-aksen er en **stedakse**: positionen $x$ i meter.
- Se på den blå kurve ($t = 0\ \text{s}$). Afstanden mellem to toppe er bølgelængden $\lambda = 3\ \text{m}$.
- Som tiden går – blå ($0\ \text{s}$), orange ($0{,}2\ \text{s}$), grøn ($0{,}7\ \text{s}$), rød ($1{,}5\ \text{s}$) – flytter toppene sig mod højre.

### Bølgen mod venstre: sin(kx + ωt)

Skifter du minus ud med plus,

$$y = \sin(kx + \omega t)$$

så vandrer bølgen mod **venstre**. Den eneste ændring i koden er linjen med `np.sin`:

```python
import numpy as np
import matplotlib.pyplot as plt

T = 2                                    # periode i s
lam = 3                                  # bølgelængde i m
omega = 2*np.pi / T                      # vinkelhastighed i rad/s
k = 2*np.pi / lam                        # bølgetal i rad/m

x = np.linspace(0, 4, 500)               # position i m
tidspunkter = [0, 0.2, 0.7, 1.5]         # s

plt.figure(figsize=(10, 4))
for t in tidspunkter:
    y = np.sin(k*x + omega*t)            # nu med +
    plt.plot(x, y, label=f"t = {t} s")

plt.title("Bølgen bevæger sig mod venstre: y = sin(kx + ωt)")
plt.xlabel("position x (m)")
plt.ylabel("udsving y")
plt.legend(loc="upper left", bbox_to_anchor=(1, 1))   # forklaringen ude til højre
plt.grid()
plt.show()
```

![Bølgen sin(kx + ωt) til fire tidspunkter: den flytter sig mod venstre](/img/python/fysik/boelge-mod-venstre.svg)

{{% hint info %}}
**Prøv selv**

- Hvor langt flytter en top sig fra $t = 0\ \text{s}$ til $t = 1{,}5\ \text{s}$? Brug det til at finde bølgens fart.
- Sammenlign med bølgeformlen $v = \lambda \cdot f = \frac{\lambda}{T}$.
{{% /hint %}}

{{% details "Svar" %}}
Den blå top ved $x = 0{,}75\ \text{m}$ er flyttet hen til den røde top ved $x = 3{,}0\ \text{m}$. Det er $2{,}25\ \text{m}$ på $1{,}5\ \text{s}$, altså $v = 1{,}5\ \frac{\text{m}}{\text{s}}$.

Bølgeformlen giver det samme: $v = \frac{\lambda}{T} = \frac{3\ \text{m}}{2\ \text{s}} = 1{,}5\ \frac{\text{m}}{\text{s}}$.
{{% /details %}}
