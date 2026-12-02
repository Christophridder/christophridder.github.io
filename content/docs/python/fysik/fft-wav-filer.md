---
title: "Frekvensspektrum af wav-filer (FFT)"
weight: 3
---

# Frekvensspektrum af wav-filer med FFT

Programmet på denne side laver et **frekvensspektrum** (en FFT – Fast Fourier Transformation) af alle lydfiler i en mappe og finder toppene (peaks) i spektret. For hver lydfil

- tegner det spektret og gemmer billedet som en `.png` ved siden af lydfilen,
- skriver det frekvensen af hver top på grafen.

Til sidst gemmer det alle toppene i én `.csv`-fil, som du kan åbne i Excel.

Vil du hellere klikke end programmere, så brug [lydanalyseprogrammet](/lydanalyse.html) i browseren. Se også [Lydanalyse (FFT)]({{< relref "/docs/fysik/Metoder/lydanalyse" >}}).

## 1. Lav dine wav-filer

Optag eller generér lyden i fx Audacity. Vælg **Fil → Eksportér → Eksportér som WAV**.

Har du ingen lydfiler endnu, så hent nogle af disse testlyde:

| Lydfil | Hvad du skal se efter |
|---|---|
| [stemmegaffel_440Hz.wav](/lyd/lydanalyse/stemmegaffel_440Hz.wav) | næsten en ren sinustone – én top |
| [guitar_110Hz.wav](/lyd/lydanalyse/guitar_110Hz.wav) | grundtone og mange overtoner |
| [klarinet_220Hz.wav](/lyd/lydanalyse/klarinet_220Hz.wav) | næsten kun ulige harmoniske |
| [trompet_466Hz.wav](/lyd/lydanalyse/trompet_466Hz.wav) | mange stærke overtoner |

### Filtyper

Computeren kender filer på deres **efternavn** (endelse):

| Filtype | Efternavn |
|---|---|
| Word | `.docx` |
| PDF | `.pdf` |
| Excel | `.xlsx` eller `.csv` |
| tekst | `.txt` |
| Python / Jupyter | `.py` / `.ipynb` |
| billeder | `.png` eller `.jpg` |
| film | `.mp4` eller `.avi` |
| lyd | `.wav` (ukomprimeret) eller `.mp3`, `.ogg`, `.flac` |

Efternavnet er ofte skjult i Stifinder/Finder. Du kan se det ved at højreklikke på filen og vælge *Egenskaber* (Windows) eller *Vis info* (Mac).

{{% hint warning %}}
**Programmet kan kun læse `.wav`-filer.**

Mangler din fil efternavnet efter eksporten, så tilføj `.wav` til filnavnet. Men du kan ikke lave en fil om til en anden type ved at ændre efternavnet – en `.mp3` bliver ikke til en `.wav`, fordi du omdøber den. Eksportér den i stedet igen som WAV.
{{% /hint %}}

## 2. Læg filerne et sted, hvor programmet kan finde dem

Det her er den del, der driller mest. Programmet leder efter wav-filerne i én bestemt mappe. Står filerne et andet sted, finder det ingenting.

**Den nemmeste løsning:** Lav en mappe til projektet, fx `lydprojekt`. Læg din notebook (eller din `.py`-fil) i den, og lav en undermappe `lyd/analyse` til wav-filerne:

```text
lydprojekt/
├── fft.ipynb            ← din notebook (eller fft.py)
└── lyd/
    └── analyse/
        ├── guitar.wav
        └── klarinet.wav
```

Så passer den linje, der står i programmet:

```python
mappe = Path("./lyd/analyse")   # mappen med dine .wav-filer
```

{{% details "Trin for trin: Sådan gemmer du dine wav-filer, så programmet kan finde dem" %}}

### Hvad betyder `./`?

Når Python kører, "står" det i en bestemt mappe. Den kaldes **den aktuelle mappe** (på engelsk *working directory*). Alle stier, der starter med `./`, regnes ud fra den mappe:

| Du skriver | Det betyder |
|---|---|
| `Path(".")` | den aktuelle mappe |
| `Path("./lyd/analyse")` | mappen `lyd`, og inde i den mappen `analyse` – begge inde i den aktuelle mappe |
| `Path("../lyd")` | mappen `lyd`, der ligger **én mappe op** fra den aktuelle mappe |
| `Path("/Users/anna/Documents/lyd")` | en **fuld sti**, der virker uanset hvor Python står (Mac) |
| `Path("C:/Users/anna/Documents/lyd")` | en fuld sti på Windows – brug `/`, ikke `\` |

Spørgsmålet er altså: **Hvilken mappe står Python i?** Det afhænger af, hvilket program du bruger.

### Anaconda: Jupyter Notebook eller JupyterLab

I Jupyter er den aktuelle mappe **den mappe, hvor notebooken ligger**.

1. Åbn Jupyter fra Anaconda Navigator. Til venstre (JupyterLab) eller på forsiden (Notebook) ser du en filoversigt.
2. Gå ind i den mappe, hvor din notebook ligger.
3. Lav mappen `lyd`. I JupyterLab er det mappe-ikonet med et `+` over filoversigten, i Jupyter Notebook er det **New → New Folder**. Omdøb den til `lyd`, gå ind i den og lav mappen `analyse` på samme måde.
4. Gå ind i `analyse` og træk dine wav-filer fra Stifinder/Finder direkte ind i filoversigten. Du kan også bruge **Upload**-knappen (pilen op).
5. Gå tilbage til din notebook og kør programmet.

### VSCodium

I VSCodium afhænger det af, om du bruger en notebook (`.ipynb`) eller en almindelig Python-fil (`.py`):

| Du kører | Den aktuelle mappe er |
|---|---|
| en notebook `.ipynb` | den mappe, hvor notebooken ligger |
| en `.py`-fil med ▷ (Run Python File) | **den mappe, du har åbnet i VSCodium** – ikke nødvendigvis den, hvor filen ligger! |

Derfor:

1. Vælg **File → Open Folder…** og åbn din projektmappe (fx `lydprojekt`). Så står Python det rigtige sted, uanset om du bruger `.ipynb` eller `.py`.
2. Højreklik i filoversigten til venstre og vælg **New Folder**. Lav `lyd` og inde i den `analyse`.
3. Træk dine wav-filer fra Stifinder/Finder ind i mappen `analyse` i VSCodiums filoversigt.

### Tjek, at Python kan se filerne

Kør denne lille celle, **før** du kører hele programmet:

```python
from pathlib import Path

mappe = Path("./lyd/analyse")
print("Python står i:   ", Path.cwd())
print("Jeg leder i:     ", mappe.resolve())
print("Mappen findes:   ", mappe.exists())
print("Wav-filer fundet:", [fil.name for fil in mappe.glob("*.wav")])
```

- **`Mappen findes: False`** → mappen hedder noget andet eller ligger et andet sted. Sammenlign de to stier, der bliver skrevet ud.
- **Mappen findes, men listen er tom `[]`** → filerne ligger ikke i mappen, eller de hedder ikke `.wav` til sidst (fx `.mp3` eller `.WAV`). Se afsnittet om filtyper ovenfor.
- **Du kan se dine filer i listen** → så virker programmet også.

### Nødløsning: brug den fulde sti

Kan du slet ikke få `./` til at virke, så kopiér den fulde sti til mappen med wav-filerne:

- **Mac:** Højreklik på mappen i Finder, hold **Option (⌥)** nede og vælg **Kopiér "analyse" som stinavn**.
- **Windows:** Højreklik på mappen i Stifinder og vælg **Kopiér som sti**. På Windows 10 skal du holde **Shift** nede, mens du højreklikker.

Sæt stien ind i programmet med et `r` foran anførselstegnene:

```python
mappe = Path(r"C:\Users\anna\Documents\lydprojekt\lyd\analyse")    # Windows
mappe = Path(r"/Users/anna/Documents/lydprojekt/lyd/analyse")       # Mac
```

`r` gør, at Windows' `\` ikke bliver misforstået. Windows sætter selv anførselstegn om stien, når du kopierer den, så pas på, at der ikke kommer dobbelte anførselstegn.

{{% /details %}}

{{% hint info %}}
**Prøv først med én wav-fil.** Når det virker, kan du lægge så mange filer i mappen, som du vil – programmet tager dem alle. Programmet skriver også selv, hvor mange wav-filer det har fundet, og i hvilken mappe.
{{% /hint %}}

## 3. Programmet

Kopiér hele cellen ind i Jupyter. Du behøver kun at ændre linjerne i den øverste boks.

```python
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.io import wavfile
from scipy.signal import find_peaks

# ---------- Det her må du gerne ændre ----------
mappe = Path("./lyd/analyse")   # mappen med dine .wav-filer
f_start = 0                     # Hz – zoom: laveste frekvens på grafen
f_slut = 2800                   # Hz – zoom: højeste frekvens på grafen
vis_peaks = True                # True viser peaks, False viser ingen
min_afstand = 100               # Hz – mindste afstand mellem to peaks (10 giver mange, 500 få)
min_hoejde = 5                  # % af den højeste top – lavere peaks ignoreres
# -----------------------------------------------

alle_peaks = []
filer = sorted(mappe.glob("*.wav"))
print(f"Fandt {len(filer)} wav-filer i {mappe.resolve()}")

for fil in filer:
    rate, data = wavfile.read(fil)          # rate = målinger pr. sekund
    if data.ndim > 1:                       # stereo → brug kun venstre kanal
        data = data[:, 0]

    # Fourier-transformation: hvilke frekvenser er der i lyden?
    amplituder = np.abs(np.fft.rfft(data))
    frekvenser = np.fft.rfftfreq(len(data), 1/rate)
    amplituder = amplituder / amplituder.max()     # højeste top = 1

    # Kun det udsnit vi vil se
    udsnit = (frekvenser >= f_start) & (frekvenser <= f_slut)
    f = frekvenser[udsnit]
    A = amplituder[udsnit]

    # Find peaks
    df = f[1] - f[0]                        # Hz mellem to punkter i spektret
    afstand = max(1, round(min_afstand / df))       # min_afstand omregnet til antal punkter
    peaks, _ = find_peaks(A, height=A.max() * min_hoejde/100, distance=afstand)

    # Plot
    plt.figure(figsize=(10, 5))
    plt.plot(f, A, linewidth=1.2)
    if vis_peaks:
        for i in peaks:
            plt.annotate(f"{f[i]:.0f} Hz", (f[i], A[i]), xytext=(8, 0), textcoords="offset points",
                         va="center", fontsize=10, bbox=dict(boxstyle="round", fc="white", ec="gray"))
    plt.title(fil.name)
    plt.xlabel("frekvens (Hz)")
    plt.ylabel("relativ amplitude")
    plt.xlim(f_start, f_slut)
    plt.grid()
    plt.savefig(fil.with_suffix(".png"), dpi=150, bbox_inches="tight")   # gemmes ved siden af lydfilen
    plt.show()

    for i in peaks:
        alle_peaks.append({"filnavn": fil.name, "frekvens_Hz": round(f[i], 1), "amplitude": round(A[i], 3)})

# Gem alle peaks i én CSV-fil, som Excel kan åbne (dansk komma)
csv_fil = mappe / "alle_peaks.csv"
pd.DataFrame(alle_peaks).to_csv(csv_fil, sep=";", decimal=",", index=False)
print(f"CSV med peaks gemt i: {csv_fil}")
```

Sådan ser to af resultaterne ud med testlydene. Guitaren er vist med `f_slut = 1000`, så teksterne ved toppene ikke overlapper:

![Frekvensspektrum af guitar_110Hz.wav med toppe ved 110, 220, 330 Hz osv.](/img/python/fysik/fft-guitar_110Hz.svg)

![Frekvensspektrum af klarinet_220Hz.wav med toppe ved 220, 660, 1100 Hz osv.](/img/python/fysik/fft-klarinet_220Hz.svg)

Og starten af `alle_peaks.csv`:

```text
filnavn;frekvens_Hz;amplitude
guitar_110Hz.wav;110,0;1,0
guitar_110Hz.wav;220,0;0,415
guitar_110Hz.wav;330,0;0,234
...
```

{{% hint info %}}
**Prøv selv**

- Hvilken sammenhæng er der mellem frekvenserne af toppene for guitaren? Og for klarinetten?
- Klarinetten mangler nogle af overtonerne. Hvilke?
{{% /hint %}}

{{% details "Svar" %}}
- Guitaren: alle toppe er hele multipla af grundtonen, $f_n = n \cdot 110\ \text{Hz}$ ($n = 1, 2, 3, \ldots$).
- Klarinetten: kun de **ulige** multipla af $220\ \text{Hz}$ er med, dvs. $220, 660, 1100, \ldots$ Hz ($n = 1, 3, 5, \ldots$). De lige ($440, 880, \ldots$ Hz) er næsten væk. Det skyldes, at klarinetten virker som et rør, der er lukket i den ene ende.
{{% /details %}}

## 4. Det kan du skrue på

| Variabel | Hvad den gør | Prøv |
|---|---|---|
| `f_start`, `f_slut` | zoomer ind på et frekvensområde | `f_start = 400`, `f_slut = 500` for at se én top tæt på |
| `vis_peaks` | slår tekst ved toppene til og fra | `False` |
| `min_afstand` | mindste afstand mellem to toppe i Hz | `10` giver mange toppe, `500` få |
| `min_hoejde` | toppe lavere end denne procentdel af den højeste top ignoreres | `1` giver mange toppe |

Udseendet af grafen kan du også ændre:

- **Tekst ved toppene:** ret `fontsize=10` i linjen med `plt.annotate`. Tilføj fx `rotation=90`, hvis teksterne overlapper.
- **Tallene på akserne:** tilføj `plt.tick_params(labelsize=12)` før `plt.savefig`.
- **Billedkvalitet:** `dpi=150` i `plt.savefig`. Brug fx `300` til print.
- **Grå baggrund med hvide striber:** tilføj `plt.style.use("ggplot")` lige efter `import`-linjerne.
