---
title: "Smeltevarme og fordampningsvarme"
weight: 30
pdf: "pdfs/smeltevarme-og-fordampningsvarme.pdf"
pdf_ny_fane: true
---
**Niveau:** Fysik C · **Emne:** Energi

---

## Introduktion

Når man tilfører et stof energi, sker der to forskellige ting, afhængigt af hvor
i forløbet man er:

- **Opvarmning:** temperaturen stiger, og energien er $E = m \cdot c \cdot \Delta T$.
- **Faseovergang:** temperaturen står stille, mens stoffet skifter tilstand
  (is → vand, vand → damp). Her bruges energien til at bryde bindinger mellem
  molekylerne, ikke til at hæve temperaturen.

Figuren viser, hvad der sker, når man tilfører energi til is, til den er blevet
til damp. Der er med vilje ingen tal på akserne: dem skal I selv finde.

![Opvarmningskurve for vand med is, vand og damp og en formel på hvert stykke](/img/fordampningsvarme/opvarmningskurve.svg)

*Figuren er ikke målfast. Det vandrette stykke ved kogepunktet er i virkeligheden
endnu længere, derfor er der et brud på aksen.*

Brug tid i gruppen på at forklare grafen for hinanden:

- Hvad sker der på de skrå stykker, og hvad sker der på de vandrette stykker?
- Hvilke temperaturer er $T_{\text{smelte}}$ og $T_{\text{kog}}$ for vand?
- *(Svært:)* Hvorfor er hældningen forskellig for opvarmning af is, vand og damp?

De to vandrette stykker er **smeltevarmen** $\boldsymbol{L_s}$ og
**fordampningsvarmen** $\boldsymbol{L_f}$: den energi pr. kilogram, der skal til
for at gennemføre faseovergangen.

$$E = m \cdot L$$

hvor

- $E$ er den energi, der skal til for faseovergangen, $[\text{J}]$
- $m$ er stoffets masse, $[\text{kg}]$
- $L$ er smelte- eller fordampningsvarmen, $\left[\dfrac{\text{J}}{\text{kg}}\right]$

I øvelsen skal I bestemme $L_f$ (eksperiment 1) og $L_s$ (eksperiment 2).

## Materialer

- elkedel
- digital vægt
- energimåler (sættes i stikkontakten)
- termometer
- termokop
- isterninger og køkkenrulle

---

## Eksperiment 1: Fordampningsvarme $L_f$

Her skal I bestemme længden af det **lange vandrette stykke** på grafen: energien
til at fordampe vand, der allerede koger. I fordamper 200 g vand med en elkedel.

![Elkedel på en vægt, tilsluttet en energimåler, med termometer i vandet](/img/fordampningsvarme/elkedel-opstilling.svg)

1. Sæt elkedlen på vægten, og sæt energimåleren i stikkontakten mellem kedel og
   væg. Lad ledningen hænge løst, så den ikke trækker i vægten.
2. Fyld så meget vand i kedlen, at varmelegemet er dækket hele forsøget, også når
   200 g er kogt væk (fx 500–700 g).
3. Sæt termometeret i vandet, og tænd kedlen. Hold låget åbent, så kedlen ikke
   slukker af sig selv, når vandet koger.
4. Når vandet koger kraftigt og temperaturen står stille, aflæser I på samme tid
   vægten $m_1$ og energimåleren $E_1$.
5. Lad vandet koge, til vægten er faldet med 200 g. Aflæs $m_2$ og $E_2$, og
   sluk kedlen.
6. Noter også kedlens effekt $P$ fra energimåleren og tiden $t$ som kontrol.

**Pas på:** Damp giver slemme forbrændinger. Hold hænderne væk fra åbningen.

---

## Eksperiment 2: Smeltevarme $L_s$

Varmt vand afgiver energi til at smelte isen. Bagefter ender det hele på en fælles
sluttemperatur.

![Termokop med varmt vand, to isterninger og et termometer](/img/fordampningsvarme/termokop-is.svg)

1. Vej den tomme termokop: $m_{\text{kop}}$.
2. Hæld 40–60 °C varmt vand i koppen (ca. halvt fyldt), og vej igen: $m_1$.
3. Tag to isterninger op af fryseren nogle minutter før, så de lige er begyndt at
   smelte. Så har de temperaturen 0 °C. Tør dem grundigt af med køkkenrulle.
4. Mål vandets temperatur $T_{\text{start}}$, og kom straks isterningerne i koppen.
5. Rør forsigtigt rundt med termometeret. Aflæs den laveste temperatur
   $T_{\text{slut}}$, når isen lige er smeltet.
6. Vej koppen igen: $m_2$.

Energiregnskabet: Den energi, det varme vand afgiver, bruges dels til at smelte
isen, dels til at varme smeltevandet op fra 0 °C til sluttemperaturen.

$$E_{\text{afgivet-vand}} = E_{\text{smelte}} + E_{\text{opvarm-smeltevand}}$$

$$m_{\text{vand}} \cdot c_{\text{vand}} \cdot \Delta T_{\text{vand}} = m_{\text{is}} \cdot \boldsymbol{L_s} + m_{\text{is}} \cdot c_{\text{vand}} \cdot \Delta T_{\text{smeltevand}}$$

---

## Til journal

**Eksperiment 1**

1. Beregn massen af det fordampede vand og den tilførte energi. Husk, at
   1 kWh = 3600 kJ.
2. Beregn $L_f$, og sammenlign med tabelværdien. Hvor mange procent afviger I?
3. Kontrollér energien med $E = P \cdot t$. Passer det med energimåleren?
4. Hvorfor starter I først målingen, når vandet allerede koger?
5. Bliver jeres $L_f$ for stor eller for lille, når der går varme tabt til
   omgivelserne? Forklar.

**Eksperiment 2**

1. Hvorfor er det ikke nødvendigt at veje isterningerne, før de kommer i koppen?
2. Hvorfor skal isterningerne være tørre, og hvorfor skal de have temperaturen 0 °C?
3. Find $m_{\text{vand}}$, $m_{\text{is}}$, $\Delta T_{\text{vand}}$ og
   $\Delta T_{\text{smeltevand}}$ ud fra jeres målinger.
4. Isolér $L_s$ i energiregnskabet, beregn den, og sammenlign med tabelværdien.
5. Hvilke fejlkilder er der? Tænk fx på koppen selv og på luften omkring den.

**Begge eksperimenter**

- Hvilken er størst, $L_f$ eller $L_s$, og hvor mange gange? Forklar ud fra
  grafen og ud fra, hvad der sker med molekylerne.
