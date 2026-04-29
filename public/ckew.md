<!--
author:    Peter Vennemann
email:     vennemann@fh-muenster.de
version:   0.2.0
date:      29.04.2026
language:  de
attribute: License: [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/)
narrator:  Deutsch Female

comment:   Einführung in die Grundlagen und aktuellen Entwicklungen des Strom-
           versorgungssystems, der Energiemärkte und der Energiewende.

import:    https://raw.githubusercontent.com/LiaTemplates/PyScript/0.0.4/README.md

logo:      ./fig/logo.svg
icon:      ./fig/icon.svg

@style
.lia-responsive-voice {
    display: none;
}
@end

@approx:   <script>
             const value = Number( "@input".trim().replace(',', '.') );
             const solution = Number( "@0" );
             Math.abs(value - solution) <= solution * 0.02;
           </script>

@inList:   <script>
             const value = "@input".trim().toLowerCase(); 
             const list = "@0".split(';').map(s => s.trim());
             list.includes(value);
           </script>
-->

# Crashkurs Energiewende

Willkommen!

Die Energieversorgung, und in besonderem Maß die Stromversorgung, ist Lebensnerv der modernen Gesellschaft, ohne die zivilisiertes Leben nicht mehr vorstellbar ist.

![](./fig/logo.svg)

In diesem Kurs verstehen wir die wesentlichen physikalischen, thermodynamischen, technischen und wirtschaftlichen Grundlagen des Stromversorgungssystems. Wir werden aktuelle Entwicklungen einordnen und künftige Entwicklungen bewerten können.

[PDF-Version des Kursmaterials herunterladen](...)

{{1}}
*****
**Was sind Ihre konkreten Erwartungen an diese Veranstaltung?**

[[___ ___ ___]]

*****

{{2}}
*****
**Geplante Lernziele:**

- physikalische Begriffe wie Energie, Arbeit, Exergie, Entropie, Leistung, Wirkungsgrad und thermodynamische Grenzen korrekt erklären und Größenordnungen einordnen
*****

{{3}}
- wichtige Stromerzeugungstechnologien – konventionell und regenerativ, Vor- und Nachteile kennen

{{4}}
- Aufbau und die Funktionsweise des deutschen Stromversorgungssystems (Erzeugung, Transport, Verteilung, Speicherung) beschreiben

{{5}}
- Funktionsweise der wichtigsten Energiemärkte (Spotmarkt, Terminmarkt, Regelenergiemarkt) und energiewirtschaftlicher Konzepte (*Merit-Order*, *LCOE*, Grenzkostenprinzip, Emissionshandel) verstehen

{{6}}
- wichtige Speichertechnologien (Pumpspeicher, Druckluftspeicher, Batteriespeicher, Wasserstoff, *Power-to-X*, Carnot-Batterie) beschreiben und typische Einsatzbereiche ableiten

{{7}}
- Zukunftsthemen wie Sektorkopplung, Dezentralisierung, *Demand-Side-Management*, *Energy Sharing* und den Einsatz von KI im Energiesystem diskutieren

{{8}}
Den Schwerpunkt bilden **konzeptionell dauerhafte** Grundlagen: ökonomische Prinzipien, Marktmechanismen, energiepolitische Rahmenbedingungen und die Struktur zentraler Energiemärkte. Tagesaktuelle Entwicklungen werden anhand dieser Konzepte bewertbar und Implikationen, z. B. für Siemens Produkte, ableitbar.

{{9}}
*****
**Zeitplan:**

``` ascii
  
        09:00       10:00       11:00       12:00       13:00       14:00       15:00       16:00
    ------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-->


  Tag 1:
          09:00         10:30   10:45        12:15           13:15     14:30   14:45      16:00
          +-----------------+   +----------------+           +-------------+   +--------------+ 
  Anreise |       90        |   |       90       |           |      75     |   |      75      |
          +-----------------+   +----------------+           +-------------+   +--------------+
  Tag 2: 

    8:30          10:00   10:15        11:45           12:45  13:45   14:00  15:00
    +-----------------+   +----------------+           +----------+   +-----------+ 
    |       90        |   |       90       |           |    60    |   |    60     | Abreise
    +-----------------+   +----------------+           +----------+   +-----------+
  

```
*****

---
## Modul 1: Physikalische Grundlagen und Energieflüsse

> **Block 1 – Tag 1, Vormittag (ca. 90 Minuten)**
>
> Dieses Modul legt das begriffliche und physikalische Fundament für alle folgenden Kursmodule. Hier klären wir, wie sich Energie, Arbeit und Leistung unterscheiden, warum Wirkungsgrade fundamental begrenzt sind und in welchen Größenordnungen sich der anthropogene Energieumsatz bewegt.

### 1.1 Energie, Leistung und Einheiten

Wir beginnen mit den grundlegendsten Begriffen der Energiewirtschaft.

#### Energie und Arbeit

{{1}}
**Energie** ist eine **Erhaltungsgröße**, die in **Joule (J)** gemessen wird: Energie kann weder erzeugt noch vernichtet, sondern nur von einer Form in eine andere umgewandelt werden (1. HS der Thermodynamik). Wenn wir umgangssprachlich von »Energieverbrauch« sprechen, meinen wir physikalisch korrekt die **Umwandlung** von einer nutzbaren in eine weniger nutzbare Energieform – am Ende meist in Wärme auf Umgebungstemperaturniveau.

{{2}}
*****
Energie tritt in vielen Formen auf:

**mechanisch -- potenziell**: 50 kg Wasser, 100 m Fallhöhe (in kJ):

[[...]]
[[?]] $W_{grav} = 50 \ \mathrm{kg} \cdot 9,81 \ \mathrm{\frac{m}{s^2}} \cdot 100 \ \mathrm{m}$
@approx(`49.05`)

**mechanisch -- kinetisch**: 1000 kg Auto, 35 km/h (in kJ):

[[...]]
[[?]] $W_{kin} = \frac{1}{2} \cdot 1000 \ \mathrm{kg} \cdot \left( 35 \ \mathrm{\frac{km}{h}} \right)^2$
[[?]] Haben Sie die Einheiten korrekt umgerechnet?
@approx(`47.26`)

**chemisch** Beispiel Zuckerwürfel: 3 g, Brennwert 16,8 MJ/kg (in kJ):

[[...]]
[[?]] $W_{chem} = 3 \ \mathrm{g} \cdot 16,8 \ \mathrm{\frac{MJ}{kg}}$
[[?]] Achten Sie auch hier auf die Einheiten!
@approx(`50.40`)

**elektrochemisch** -- Beispiel 4er Pack Ni-MH AA (Mignon) Zellen: 1,5 V, 2300 mAh (in kJ):

[[...]]
[[?]] $W_{elchem} = 4 \cdot 1,5 \ \mathrm{V} \cdot 2,3 \ \mathrm{Ah}$
[[?]] Auch hier sind die Einheiten wichtig. Zur Erinnerung: VA = W
@approx(`49.68`)

**thermisch** -- Beispiel Tasse Tee: 300 g Wasser, erwärmt von 20 auf 60 $^\circ$C, Wärmekapazität $c_p^{H_2O} =  4184 \ \mathrm{\frac{J}{kg \cdot K}}$ (in kJ):

[[...]]
[[?]] $0,3 \ \mathrm{kg} \cdot 4184 \ \mathrm{\frac{J}{kg \cdot K}} \cdot 40 \mathrm{K}$
@approx(`50.21`)

*****

{{3}}
**Arbeit** wird ebenfalls in Joule gemessen, darf mit Energie aber nicht verwechselt werden. Arbeit oder **Arbeitsfähigkeit** ist keine Erhaltungsgröße. Sie nimmt bei jedem Umwandlungsschritt ab, wird also tatsächlich verbraucht.

{{4}}
*****
Beispiele für das Verrichten von **Arbeit**:

- die Anregung von Elektronen zum Aufbau organischer Verbindungen bei der Photosynthese
- der mechanische Antrieb einer Wäschetrommel
- die Verdichtung von Luft durch eine Lautsprechermembran
- die Anregung von Elektronen zur Abgabe von Licht in einer LED
- die Aufrechterhaltung eines Wärmestroms von einer Heizfläche in einen Wohnraum
*****

{{5}}
*****
Setzen Sie die Begriffe **Energie** und **Arbeit** ein:

Die [[ Energie ]] in einem Kubikmeter Außenluft bei einer Temperatur von 10 °C beträgt $V \cdot \rho \cdot c_p \cdot T = 1\ \mathrm{m^3} \cdot 1,231\ \mathrm{kg/m^3} \cdot 1 ,006\ \mathrm{\frac{kJ}{m^3 \cdot K}} \cdot 283,15\ \mathrm{K} = 351\ \mathrm{kJ}$, aber sie kann keine [[ Arbeit ]] abgeben.
*****

#### Leistung

**Leistung** ist die pro Zeiteinheit umgewandelte Energie:

$$
P = \frac{E}{t}
$$

{{1}}
*****
Die Unterscheidung zwischen Energie und Leistung ist fundamental und eine häufige Fehlerquelle: Eine Photovoltaikanlage hat eine bestimmte, **installierte Leistung** (z. B. 12 MW), die angibt, wie viel Energie sie pro Sekunde liefern könnte. Die tatsächlich gelieferte **Energie** ergibt sich erst aus der **Summe der Produkte der tatsächlichen Leistungen und der jeweiligen Einsatzdauer**.

``` ascii Zusammenhang von Energie und Leistung.

         Leistung P
         (kW)
             ^
             |
         12  |
             |   E = 2 kW · ½ h + 3 kW · ½ h + … = 55,5 kWh
         10  |
             |
          8  |
             |                      **     *
          6  |                 **   ||     |*
             |                 ||*  ||* *  ||*
          4  |             * **|||* |||*|* |||**
             |            *| ||||||*||||||*|||||*
          2  |           *||*|||||||||||||||||||| **
             |           |||||||||||||||||||||||| ||
             +----------------------------------------------->  Zeit
             0   2   4   6   8   10  12  14  16  18  20  22  24 (h)

```
*****

{{2}}
*****
> Mit Hilfe von **Volllaststunden** kann der mögliche Jahresertrag einfacher abgeschätzt werden. Eine Photovoltaikanlage lässt einen Jahresertrag erwarten, wie eine Anlage, die die entsprechenden Volllaststunden mit Nennleistung durch liefe.

![](./fig/killinger2013.png "Photovoltaik Volllaststunden in Deutschland.[^killinger2023]")
*****

[^killinger2013]: Killinger, Sven. Entwicklung und Anwendung eines Modells zur Nutzung von hochaufgelösten Wetterdaten in regionalen Energieszenarien. Diplomarbeit. (2013) [https://doi.org/10.13140/RG.2.1.1538.2648](https://doi.org/10.13140/RG.2.1.1538.2648)

#### SI-Einheiten und gebräuchliche Einheiten

Die SI-Einheit der Energie ist das **Joule** (J) oder die Wattsekunde (Ws), die der Leistung das **Watt** (W). In der Energiewirtschaft sind Einheitenvorsätze gebräuchlich:

| Größe    | SI-Einheit | Gebräuchliche Einheiten    |
|----------|------------|----------------------------|
| Energie  | Joule (J)  | kWh, MWh, GWh, TWh, PJ, EJ |
| Leistung | Watt (W)   | kW, MW, GW, TW             |

{{1}}
*****
Die wichtigste Umrechnung lautet:

$$
1\,\text{kWh} = 3{,}6 \cdot 10^6\,\text{J} = 3{,}6\,\text{MJ}
$$
*****

{{2}}
*****
Gebräuchliche Vorsätze und ihre Bedeutung:

| Vorsatz | Symbol | Faktor    | Beispiel                                |
|---------|--------|-----------|-----------------------------------------|
| Kilo    | k      | $10^3$    | kWh – Haushaltsstromzähler              |
| Mega    | M      | $10^6$    | MW – Leistung einer Windkraftanlage     |
| Giga    | G      | $10^9$    | GW – Leistung eines Kraftwerksparks     |
| Tera    | T      | $10^{12}$ | TWh – Jahresstromverbrauch eines Landes |
| Peta    | P      | $10^{15}$ | PJ – Energiebilanzen von Ländern        |
| Exa     | E      | $10^{18}$ | EJ – Energiebilanzen von Ländern        |
*****

{{3}}
Andere Einheiten, wie z. B. **Steinkohleeinheiten** (SKE) und **Rohöleinheiten** (RÖE, oe): 1 kg SKE ≈ 8,14 kWh, 1 kg RÖE ≈ 11,63 kWh sind mit dem SI System nicht kompatibel und unscharf definiert. Sie sollten nicht mehr verwendet werden. In Deutschland verstößt ihre Verwendung, auch neben den gesetzlichen Einheiten, gegen das Einheiten und Zeitgesetz.

#### Gesetzliche Regelungen

**Einheiten- und Zeitgesetz - EinhZeitG**

- §1 Abs. 1: »Im amtlichen und geschäftlichen Verkehr sind Größen in gesetzlichen Einheiten anzugeben […]

- §10 Abs. 1: »Ordnungswidrig handelt, wer […] nicht in gesetzlichen Einheiten angibt […]«

- $10 Abs. 2: »Die Ordnungswidrigkeit kann mit einer Geldbuße geahndet werden.«


**Einheitenverordnung - EinhV**

- §3: »[…] die zusätzliche Verwendung anderer als der gesetzlichen Einheiten [ist] nur gestattet, wenn die Angabe in der gesetzlichen Einheit hervorgehoben ist.«

- §5: »Ordnungswidrig […] handelt, wer entgegen §3 andere als die gesetzlichen Einheiten zusätzlich verwendet.«

#### Größenordnungen

Ein Gefühl für Größenordnungen ist im Energiebereich unverzichtbar. Die folgende Tabelle gibt Orientierung:

| Größe                                            | Wert                   |
|--------------------------------------------------|------------------------|
| Leistung eines WLAN-Repeaters                    | ca. 5–10 W             |
| Leistung eines Backofens                         | ca. 2.000–4.000 W      |
| Jahresenergiebedarf eines dt. Haushalts (Strom)  | ca. 3.000–4.000 kWh    |
| Leistung einer großen Windkraftanlage            | ca. 5–15 MW            |
| Leistung eines Gaskraftwerks (GuD)               | ca. 400–800 MW         |
| Installierte Leistung Stromerzeugung Deutschland | ca. 260 GW (2024)      |
| Bruttostromverbrauch Deutschland                 | ca. 500 TWh/a          |
| Primärenergieverbrauch Deutschland               | ca. 10.700 PJ/a (2023) |

> Beachten Sie den Unterschied zwischen **installierter Leistung** und **tatsächlich erzeugter Energie**: Deutschland hat über 260 GW installierte Erzeugungsleistung, erzeugt aber *nur* rund 500 TWh Strom pro Jahr – weil viele Anlagen nicht ständig oder nicht unter Volllast laufen.

#### Primär-, Sekundär-, End- und Nutzenergie

Die Energiewirtschaft unterscheidet mehrere Stufen der Energieumwandlung, die sich entlang der Versorgungskette vom Rohstoff bis zur Anwendung ergeben:

``` ascii Energiestufen entlang der Versorgungskette

            Primär-     Umwandlung     Sekundärenergie   Umwandlung    Nutz-
            energie     Raffinerie,    → Transport       Wärmepumpe,   energie
                        Kraftwerk,...  Endenergie        Motor,...

           +----------+               +---------------+               +--------+
           | Rohkohle |    .----.     | Strom         |    .----.     | Licht  |
           | Rohöl    |--->|    |---->| Benzin        |--->|    |---> | Wärme  |
           | Erdgas   |    '----'     | Fernwärme     |    '----'     | Kraft  |
           | Wind     |               | Heizöl        |               | Schall |
           +----------+               +---------------+               +--------+
                |                                                           |
                |<---------- Umwandlungs- und Transportverluste ----------->|

```

{{1}}
**Primärenergie** bezeichnet die in der **Natur vorhandene** Energie vor jeder technischen Umwandlung: Rohöl, Erdgas, Steinkohle, Uranerz, aber auch Windenergie, Solarstrahlung und Wasserkraft. Sie ist der Ausgangspunkt der Energiebilanz.

{{2}}
**Sekundärenergie** entsteht durch die erste Umwandlung von Primärenergie, meist in eine **transportfähige** Form – etwa Strom aus einem Kraftwerk, Benzin aus einer Raffinerie oder Fernwärme aus einem Heizkraftwerk. Oft wird der Begriff Sekundärenergie mit **Endenergie** gleichgesetzt, doch genau genommen bezeichnet Endenergie die Energie, die beim Verbraucher ankommt – also nach Abzug aller Transport- und Verteilungsverluste.

{{3}}
**Endenergie** ist das, was ein Haushalt oder ein Industriebetrieb tatsächlich **bezahlt**: die Kilowattstunden auf der Stromrechnung, die Liter Heizöl im Tank oder die Kubikmeter Gas am Hausanschluss.

{{4}}
**Nutzenergie** schließlich ist das eigentliche Ziel: Licht, Raumwärme, mechanische Kraft, Prozesswärme. Zwischen Endenergie und Nutzenergie stehen erneut Wandlungsverluste – z. B. die Abwärme eines Elektromotors.

{{5}}
Diese Kaskade ist energiewirtschaftlich bedeutsam, weil Effizienzmaßnahmen auf jeder Stufe ansetzen können und weil politische Ziele – etwa Reduktionsziele – je nach verwendeter Bilanzierungsgrenze sehr unterschiedlich ausfallen können.

#### Ursprung der Primärenergie

Ergänzen Sie die Begriffe **Gravitation**, **Windkraft**, **Gezeiten**, **Solarstrahlung** und **Kernspaltung**

<!-- data-show-partial-solution -->
``` ascii Ursprung der Primärenergie
                                        .----------------.               .---------------------.
                                        |    starke      |               |" [[ Gravitation ]] "|
                                        | Wechselwirkung |               |                     |
                                        '-------+--------'               '---------+-----------'
                                                |                                  |
                          .---------------------+-------------------.              |
                          |                                         |              |
                 .--------+----------.                  .-----------+----------.   |
                 |    Kernfusion     |                  |" [[ Kernspaltung ]] "|   |
                 |                   |                  |                      |   |
                 '--------+----------'                  '-----------+----------'   |
                          |                                         |              |
              .-----------+------------.                            |              |
              |" [[ Solarstrahlung ]] "|                            |              |
              |                        |                            |              |
              '-----------+------------'                            |              |
                          |                                         |              |
           .--------------+---------------+------------+---------.  |  .-----------+
           |              |               |            |         |  |  |           |
.----------+--------. .---+------. .------+------. .---+----. .--+--+--+--. .------+-----------.
|" [[ Windkraft ]] "| | Biomasse | | Wellenkraft | | Osmose | | Erdwärme  | |" [[ Gezeiten ]] "|
|                   | |          | |             | |        | |           | |                  |
'-------------------' '----------' '-------------' '--------' '-----------' '------------------'
```

#### Selbsttest

Welche der folgenden Angaben beschreibt eine **Energiemenge**?

[[ ]] 800 MW
[[ ]] 5 GW
[[x]] 3.500 kWh
[[ ]] 1,21 kWh/min
[[x]] 22 MJ
[[x]] 22E6 Ws
[[ ]] 22 MJ/h

In einem Einfamilienhaus werden zwei WLAN-Repeater dauerhaft betrieben. Die Leistungsaufnahme betrage je 8 W. Der Backofen werde zwei mal wöchentlich je eine halbe Stunde lang betrieben und nehme dabei eine Leistung von 2 kW auf. Berechnen Sie die Jahresstromverbräuche.

**WLAN-Repeater (in kWh):**
[[...]]
[[?]] 0,016 kW · 8 760 h = ?
@approx(`140.16`)

**Backofen (in kWh):**

[[...]]
[[?]] 2 kW · 52 h = ?
@approx(`104`)

### 1.2 Thermodynamische Grundlagen und Wirkungsgradgrenzen

Warum können wir Wärme nicht vollständig in Strom umwandeln? Warum haben Kraftwerke typischerweise Wirkungsgrade von 30–60 % und nicht von 95 %? Die Antworten liefern die Hauptsätze der Thermodynamik – sie sind der Schlüssel zum Verständnis vieler Energiewandlungsprozesse und Speichertechnologien.

#### Der erste Hauptsatz: Energieerhaltung

Der **erste Hauptsatz der Thermodynamik** ist das Prinzip der Energieerhaltung: In einem abgeschlossenen System bleibt die Gesamtenergie konstant. Energie kann umgewandelt, aber nicht erzeugt oder vernichtet werden.

$$
\Delta U = Q + W
$$

Hierbei ist $\Delta U$ die Änderung der inneren Energie des Systems, $Q$ die zugeführte Wärme und $W$ die am System verrichtete Arbeit.

{{1}}
Für die Energietechnik bedeutet das: Bei jeder Umwandlung muss die Energiebilanz aufgehen. Was als Nutzenergie herauskommt, plus aller Verluste, entspricht exakt der eingesetzten Energie. Der erste Hauptsatz verbietet ein *Perpetuum mobile erster Art* – eine Maschine, die Energie aus dem Nichts erzeugt.

#### Der zweite Hauptsatz: Grenzen der Umwandlung

Der **zweite Hauptsatz der Thermodynamik** schränkt ein, *in welche Richtung* Energieumwandlungen spontan ablaufen können. Er kann auf vielfältige Art formuliert werden:

{{1}}
- Als Beobachtung: Wärme fließt **von selbst** nur von warm nach kalt, nie umgekehrt.
{{2}}
- Ingenieurmäßig: Es ist unmöglich, eine periodisch arbeitende Maschine zu konstruieren, die **nichts weiter bewirkt** als die Umwandlung von Wärme in Arbeit.
{{3}}
- Thermodynamisch: Ein Prozess läuft nur freiwillig ab, wenn die **Entropie im Gesamtsystem zunimmt**.
{{4}}
- Die **Entropie** (in J/K) kann dabei anschaulich als Maß für die **thermodynamische Gleichverteilung** aufgefasst werden, z. B. gleichmäßige Verteilung von Wärme in der Umgebung.
{{5}}
*****
- Die **Entropiedifferenz** folgt aus der **temperaturbezogenen Wärmebilanz**. Beispiel: Abkühlung einer Kaffeetasse (60 °C) in einer Umgebung (20 °C) – Entropieproduktion für den Übergang von 30 J. 

$$
  \Delta s = \frac{\Delta\dot{Q}}{T_\text{Tasse}} + \frac{\Delta\dot{Q}}{T_\text{Umgebung}} = \frac{-30\ \text{J}}{333\ \text{K}} + \frac{30\ \text{J}}{293\ \text{K}} = 0,0123\ \text{J}/\text{K}
$$
*****
{{6}}
*****
- Die **Entropieproduktion** hilft bei der Unterscheidung technisch möglicher Umwandlungen:
  
  + $\Delta s > 0$ → Irreversibler, freiwillig ablaufender Prozess.
  + $\Delta s = 0$ → Reversibler, theoretisch wichtiger Grenzfall.
  + $\Delta s < 0$ → Prozess läuft nur unter Aufnahme von Exergie (Arbeit) ab, nicht freiwillig.
******
{{7}}
Daraus folgt eine fundamentale Asymmetrie: **Mechanische, elektrische und chemische Energie lassen sich (theoretisch) vollständig ineinander umwandeln. Wärme lässt sich dagegen nur teilweise in Arbeit umwandeln** – der Rest muss als Abwärme an die Umgebung abgegeben werden. Diese Asymmetrie hat weitreichende Konsequenzen für die Energietechnik: Sie erklärt, warum selbst moderne GuD-Kombikraftwerke gerade 60 % Wirkungsgrad erreichen, aber auch, warum Wärmepumpen so effizient sind.

#### Der Carnot-Wirkungsgrad

Der französische Ingenieur Sadi Carnot zeigte 1824, dass der **maximal mögliche Wirkungsgrad** einer Wärmekraftmaschine nur von den Temperaturen der Wärmequelle und der Wärmesenke abhängt:

$$
\eta_\text{Carnot} = 1 - \frac{T_\text{kalt}}{T_\text{heiß}}
$$

Hierbei sind $T_\text{kalt}$ und $T_\text{heiß}$ die absoluten Temperaturen (in Kelvin) der Wärmesenke (z. B. Kühlturm, Umgebung) und der Wärmequelle (z. B. Dampf im Kraftwerk). Dieser Wirkungsgrad ist eine **theoretische Obergrenze**, bei der ein Prozess **thermodynamisch gerade noch freiwillig** abläuft.

{{1}}
*****
Für die Herleitung werden einfach der erste und zweite Hauptsatz gemeinsam in die Formel für den Wirkungsgrad eingesetzt:

- Wirkungsgrad: $ \eta = \frac{{P}_{el.}}{\dot{Q}_{zu}} $

- erster Hauptsatz: $ \dot{Q}_{zu} - \dot{Q}_{ab} - P_{el.} = 0 $

- zweiter Hauptsatz (reversibler Grenzfall): $ \frac{\dot Q_{ab}}{\dot Q_{zu}} = \frac{T_{ab}}{T_{zu}} $

- Carnot-Wirkungsgrad: $ \eta_{Carnot} = 1- \frac{T_{ab}}{T_{zu}} $
*****

{{2}}
*****
**Beispiel:** Ein Biomassekraftwerk erzeugt Dampf bei ca. 550 °C (823 K) und kühlt mit Flusswasser bei ca. 20 °C (293 K):

$$
\eta_\text{Carnot} = 1 - \frac{293}{823} \approx 0{,}644 = 66\,\%
$$

Der tatsächliche Wirkungsgrad liegt bei ca. 38–46 % – deutlich unter der Carnot-Grenze, aber durch diese erklärbar.
*****

{{3}}
*****
Berechnen Sie den Carnot-Wirkungsgrad für ein Gaskraftwerk mit einer Verbrennungstemperatur von 1.200 °C und einer Kühlmitteltemperatur von 25 °C. Geben Sie das Ergebnis in Prozent an.

[[ 80 ]]
[[?]] Umrechnung in Kelvin nicht vergessen: T(K) = T(°C) + 273. Also: $\eta = 1 - \frac{298}{1473}$.
@approx(`79.77`)
*****

#### Exergie und Anergie

Die Hauptsätze führen zu einer **qualitativen** Unterscheidung innerhalb des Energiebegriffs:

{{1}}
*****
- **Exergie** ist der Anteil der Energie, der sich in jede andere Energieform umwandeln lässt (z. B. elektrische Energie, mechanische Energie). Sie ist der *wertvolle* Anteil.
- **Anergie** ist der Anteil, der unter gegebenen Umgebungsbedingungen nicht weiter in Arbeit umgewandelt werden kann (z. B. Wärme auf Umgebungstemperatur).

Es gilt stets: **Energie = Exergie + Anergie**.
*****

{{2}}
``` ascii Exergie und Anergie verschiedener Energieformen.

  Elektrische Energie       ██████████████████████████████████████████████████ 100 % Exergie

  Dampf bei 600 °C          █████████████████████████████████░░░░░░░░░░░░░░░░░ ~66 % Exergie

  Heizungswasser bei 60 °C  █████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  ~18 % Exergie

  Umgebungswärme bei 20 °C  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░    0 % Exergie

                            ████ = Exergie   ░░░░ = Anergie
```

{{3}}
*****
Exergetischer Wert von Wärme bei verschiedenen Temperaturen
(Umgebungstemperatur $T_0$ = 293 K = 20°C)

| T (°C) | Carnot-Faktor | Exergie-Anteil |
|--------|---------------|----------------|
| 20     | 0,00          | 0 %            |
| 60     | 0,12          | 12 %           |
| 100    | 0,21          | 21 %           |
| 200    | 0,38          | 38 %           |
| 500    | 0,61          | 61 %           |
| 1000   | 0,77          | 77 %           |
*****

#### Wärmekraftmaschine und Wärmepumpe

Der Carnot-Wirkungsgrad **begrenzt** nicht nur den Wirkungsgrad von Wärmekraftmaschinen, er **ermöglicht** gleichzeitig den Transport großer Wärmemengen **gegen ein Temperaturgefälle** mit einem geringeren Anteil Exergie in einer **Wärmepumpe**.

{{1}}
``` ascii Wärmekraftmaschine und Wärmepumpe.

   +----------------+    .-------. +------------+   .-------. +----------------+ 
    \                \   |       |  \            \  |       |  \                \ 
     \                \          |   \  Exergie   \ |           \                \ 
      \                \ ^       |   /  Strom     / |       ^    \                \ 
       )    Energie     )|  WKM  |  /            /  |   WP  |     )    Energie     ) 
      /                / |       v +------------+   v       |    /                / 
     /                /  |          \   Anergie  \          |   /                / 
    /                /   |       |  /   Abwärme  /  |       |  /                / 
   +----------------+    '-------' +------------+   '-------' +----------------+

    hohe Temperatur       rl.Prz.  Umgebungstemp.   ll.Prz.    hohe Temperatur
```

{{2}}
*****
Die Effizienz der Wärmepumpe wird nicht als Wirkungsgrad, sondern als **Leistungszahl** (engl. *Coefficient of Performance*, **COP**) angegeben:

$$\text{COP} = \frac{Q_H}{W} = \frac{Q_K + W}{W}$$

Ein COP von 3,5 bedeutet: Für jede eingesetzte Kilowattstunde Strom liefert die Wärmepumpe 3,5 kWh Nutzwärme.
*****

{{3}}
*****
Analog zum Carnot-Wirkungsgrad der Wärmekraftmaschine gibt es eine theoretische Obergrenze, den **Carnot-COP**:

$$\text{COP}_\text{Carnot} = \frac{T_H}{T_H - T_K}$$

Der COP steigt demnach mit sinkendem Temperaturhub ($T_H - T_K$). Das erklärt, warum Wärmepumpen bei milden Außentemperaturen effizienter arbeiten als bei starkem Frost und warum eine niedrige Vorlauftemperatur des Wärmesystems (Fußbodenheizung statt Heizkörper) die Effizienz steigert.
*****

#### Wirkungsgradketten

{{1}}
*****
Reale Energiesysteme bestehen aus mehreren Umwandlungsschritten. Der **Gesamtwirkungsgrad** einer Kette ergibt sich als Produkt der Einzelwirkungsgrade:

$$
\eta_\text{gesamt} = \eta_1 \cdot \eta_2 \cdot \eta_3 \cdot \ldots
$$
*****

{{2}}
*****
**Beispiel: Vom Erdgas zum Licht (konventionell)**

``` ascii Wirkungsgradkette: Erdgas → Licht

  Erdgas ----------------> GuD-Kraftwerk -------------> Übertragung ---------------> LED-Lampe
                           η = 60 %                     η = 95 %                     η = 40 %

  Gesamt: 0,60 × 0,95 × 0,40 = 0,228 = 22,8 %
```
*****

{{3}}
Diese Kettenberechnung ist besonders relevant für die Bewertung von **Speichertechnologien**, wo im Fall der Rückverstromung **zwei** Ketten durchlaufen werden müssen. Man spricht von **Round-Trip-Efficiency** oder **Zykluswirkungsgrad**.

#### Selbsttest

Warum kann man Wärme nicht vollständig in Strom umwandeln?

[[ ]] Weil der erste Hauptsatz der Thermodynamik das verbietet.
[[x]] Weil der zweite Hauptsatz der Thermodynamik das verbietet.
[[ ]] Weil Maschinen immer verlustbehaftet sind.
[[x]] Weil ein thermischer Prozess nur freiwillig abläuft, wenn Wärme an ein niedrigeres Temperaturniveau übertragen werden kann.

Ein Strohkraftwerk (η = 42 %) speist Strom ins Netz (η Übertragung = 96 %). Der Strom wird in einem Batteriespeicher gespeichert und wieder entnommen (η Laden = 95 %, η Entladen = 95 %). Wie hoch ist der Gesamtwirkungsgrad dieser Kette? Geben Sie das Ergebnis in Prozent an.

[[...]]
[[?]] Multiplizieren Sie die Einzelwirkungsgrade: 0,42 × 0,96 × 0,95 × 0,95 = ?
@approx(`36.39`)

**Diskutieren Sie:** Wenn Wärme sich nicht vollständig in Strom umwandeln lässt – was bedeutet das für thermische Speichertechnologien (Speichersalze, Granulate)? Mit welcher Technologie lässt sich dieser Nachteil umgehen?

<script input="submit" default="Lösung">
`LIASCRIPT:
[Carnot-Batterie](https://de.wikipedia.org/wiki/Carnot-Batterie)`
</script>

### 1.3 Anthropogene Energieflüsse

Wie viel Energie wandelt die Menschheit um? Woher kommt sie? Und wie ordnet sich der menschliche Energieumsatz in die natürlichen Energieflüsse der Erde ein?

#### Natürliche Energieflüsse

Die Sonne dominiert den Energiehaushalt der Erde:

![](./fig/trenberth2008.png "Strahlungshaushalt der Erde[^trenberth2008].")

{{1}}
*****
Bei einer Oberfläche von 510 Millionen km² folgt eine solare Einstrahlung auf die Erdoberfläche von:

$$510 \cdot 10^{12}\ \mathrm{m^2} \cdot 161\ \mathrm{W/m^2} = 82 \cdot 10^{15}\ \mathrm{W} = 82\ 000\ \mathrm{TW}$$
*****

{{2}}
*****
Zum Vergleich: Der jährliche, anthropogene Primärenergieumsatz beträgt 186 383 TWh (Stand: 2024).

![](./fig/owd_global_primary_energy.png "Anthropogener Primärenergieumsatz [^owd_prim_e].")
*****

{{3}}
*****
Daraus folgt eine Primärenergieleistung von:

$$186\ 383\ \mathrm{TWh} / 8760\ \mathrm{h} = 21,28 \ \mathrm{TW}$$

Der gesamte menschliche Energieumsatz entspricht also nur etwa **vier Tausendsteln** der auf die Erdoberfläche treffenden Solarstrahlung. Aus rein physikalischer Sicht reicht die Solarstrahlung um ein Vielfaches, um den gesamten menschlichen Energiebedarf zu decken. Die Herausforderung liegt nicht in der *verfügbaren Menge*, sondern in der *Umwandlung, Speicherung und Verteilung*..
*****

[^trenberth2008]: Trenberth, K. E., Fasullo, J. T., & Kiehl, J. (2009). Earth's global energy budget. Bulletin of the american meteorological society, 90(3), 311-324. [https://doi.org/10.1175/2008BAMS2634.1](https://doi.org/10.1175/2008BAMS2634.1)

[^owd_prim_e]: [https://ourworldindata.org/grapher/global-energy-substitution?time=1940..2024](https://ourworldindata.org/grapher/global-energy-substitution?time=1940..2024)

#### Globaler anthropogener Energieumsatz

Der globale Primärenergieumsatz beträgt rund **670 EJ pro Jahr**.

{{1}}
*****
Die Struktur des globalen Primärenergieumsatzes nach Energieträgern zeigt nach wie vor die **Dominanz fossiler Energieträger**:

``` ascii Ungefähre Struktur der globalen Primärenergieumwandlung (gerundet nach IEA).

                    ^
  Erdöl      ~31 %  |------------------------------*                
  Kohle      ~27 %  |--------------------------*                    
  Erdgas     ~23 %  |----------------------*                        
  Erneuerb.  ~14 %  |-------------*                                 
  Kernenergie ~5 %  |----*                                          
                    +---------+---------+---------+--------->       
                    0         10        20        30        %
                                                                    
  Fossile Gesamtanteil: ca. 81 %                                    
                                                                    
```

*****

#### Trends und Prognosen

Die **Internationale Energieagentur (IEA)** veröffentlicht jährlich den World Energy Outlook (WEO), das wichtigste Referenzdokument für Prognosen zur globalen Energienachfrage.[^iea_weo]

{{1}}
*****
> Hinweis: Wir unterscheiden **Prognosen** (wahrscheinliche oder erwartete Entwicklung unter bestimmten Bedingungen), oft unterteilt in **Szenarien** (Variation der Annahmen und Randbedingungen) und **Ziel-Szenarien** (notwendige Entwicklung, um ein bestimmtes Ziel zu erreichen). Prognosen weichen oft stark voneinander ab, weil Annahmen mit großen Unsicherheiten behaftet sind und entsprechend stark variieren können oder bewusst variiert werden, um den Einfluss der Parameter zu untersuchen. 

![](./fig/hoekstra2023.png "Systematische Unterschätzung des Photovoltaikausbaus im World Energy Outlook[^2].")
![](./fig/ansari2020.png "Metastudie verschiedener Primärenergieumsatz-Prognosen[^3].")
*****

{{2}}
*****
Im World Energy Outlook 2025 werden drei Szenarien unterschieden:

- **Current Policies Scenario (CPS):** Berücksichtigt bereits beschlossene und implementierte Politiken.
- **Stated Policies Scenario (STEPS):** Bezieht angekündigte Klimaschutzziele und Maßnahmen ein.
- **Net Zero Emissions by 2050 Scenario (NZE):** Ziel-Szenario, welches den Pfad zur globalen Klimaneutralität bis 2050 beschreibt.
*****

{{3}}
*****
Einige, wichtige Ergebnisse des Energy Outlook 2025:

- Laut IEA hat das  Politik-Szenario enormen Einfluss auf die Frage, ob das **Nachfragemaximum** nach Öl und Gas bald überschritten wird oder nicht. So wurde im STEPS Szenario der Ausbau der regenerativen Stromerzeugungsleistung in den USA Um 30 % und das Wachstum der Elektromobilität um 60 % reduziert. Für Schwellenmärkte ohne China wurde die Entwicklung der E-Mobilität hingegen um 20 % nach oben korrigiert. Das Zeitalter der **Kohleverstromung** scheint in beiden Szenarien allerdings vorüber zu sein. 
- Die IEA prognostiziert in allen Szenarien ein **Maximum der Kohlendioxid-Emissionen**. 
- Das **1,5 °C Ziel** wird im Rahmen aktueller Politik laut IEA allerdings deutlich verfehlt. 
- Die Energienachfrage wird vor allem in Schwellenländern und China steigen, aber mit abnehmender Geschwindigkeit. 
- Regional fällt die Nachfragesteigerung in Regionen mit höherem **Photovoltaikpotenzial**.
- Rechenzentren werden in 2030 fast 1000 TWh konsumieren, das Effizienzsteigerungspotenzial durch den Einsatz **künstlicher Intelligenz** im Energiesektor im Jahr 2035 sieht die IEA hingegen bei fast 4000 TWh.
- Die im Bau befindlichen **LNG Kapazitäten** werden nur im CPS Szenario voll ausgeschöpft.

![](./fig/iea_fossil_2025.png "Nachfrageprognosen nach Kohle, Öl und Gas.")
![](./fig/iea_co2_2025.png "Prognose der Energieumsatz-relatierten Kohlendioxid Emissionen.")
![](./fig/iea_temp_2025.png "Einfluss der Szenarien auf die globale Mitteltemperatur.")
![](./fig/iea_consumption_change_2025.png "Veränderungen der Nachfrage nach Regionen und Energieträgern.")
![](./fig/iea_growth_irradiation_2025.png "Nachfragewachstum trifft auf solares Potential.")
![](./fig/iea_ai_savings_2025.png "Effizienzsteigerungspotenziale im Energiesektor durch künstliche Intelligenz.")
![](./fig/iea_lng_2025.png "Entwicklung de LNG Exportkapazitäten.")
*****

{{4}}
*****
> **Empfehlung:** Neben dem World Energy Outlook stellt die IEA interaktive Grafiken und Daten im »Data Explorer« zur Verfügung: [https://www.iea.org/data-and-statistics](https://www.iea.org/data-and-statistics). Dort lassen sich Zeitreihen nach Region, Sektor und Energieträger filtern und als Grafiken exportieren.
*****

[^iea_weo]: International Energy Agency (IEA). World Energy Outlook. [https://www.iea.org/reports/world-energy-outlook-2025](https://www.iea.org/reports/world-energy-outlook-2025)
[^2]: Hoekstra, A., Steinbuch, M., & Verbong, G. (2017). Creating agent‐based energy transition management models that can uncover profitable pathways to climate change mitigation. Complexity, 2017(1), 1967645. [https://doi.org/10.1155/2017/1967645](https://doi.org/10.1155/2017/1967645)
[^3]: Ansari, D., Holz, F., & Al-Kuhlani, H. (2020). Energy Outlooks Compared. Economics of Energy & Environmental Policy, 9(1), 21-42. [https://doi.org/10.5547/2160-5890.9.1.dans%0A](https://doi.org/10.5547/2160-5890.9.1.dans%0A)

#### Energie, Wirtschaftsleistung und Wohlstand

Empirisch lässt sich ein enger Zusammenhang zwischen dem Energieumsatz einer Gesellschaft und ihrer wirtschaftlichen Leistung (gemessen am BIP) beobachten. Historisch galt: Mehr Energie bedeutete mehr Wirtschaftsleistung. Diese Korrelation ist jedoch keine starre Gesetzmäßigkeit.

![](./fig/consumption-co2-per-capita-vs-gdppc.png "[Konsumbasierte Klimagasemissionen über Bruttosozialprodukt](https://ourworldindata.org/grapher/consumption-co2-per-capita-vs-gdppc) (Our World in Data.)")

{{1}}
*****
Das Konzept der **Entkopplung** beschreibt die Möglichkeit, Wirtschaftswachstum zu erzielen, ohne den Energieumsatz proportional zu steigern. Man unterscheidet:

- **Relative Entkopplung:** Das BIP wächst schneller als der Energieumsatz. Die Energieintensität sinkt.
- **Absolute Entkopplung:** Das BIP wächst, während der absolute Energieumsatz stagniert oder sinkt.

Für einige Industrieländer – darunter Deutschland – lässt sich in den letzten Jahrzehnten eine gewisse relative, in einzelnen Perioden sogar absolute Entkopplung beobachten. Die Ursachen sind vielfältig: struktureller Wandel (weniger energieintensive Industrie, mehr Dienstleistungen), technologischer Fortschritt (effizientere Maschinen, Gebäude, Fahrzeuge) und auch statistische Effekte durch die Verlagerung energieintensiver Produktion in andere Länder.

**Politische Implikation:** Die Frage, ob und wie stark Entkopplung möglich ist, ist zentral für die Energiepolitik. Wenn Wirtschaftswachstum ohne Energieumsatzwachstum möglich ist, öffnet das andere politische Handlungsräume als in einer Welt, in der beides untrennbar verbunden ist.
*****

#### Historische Phasen

{{1}}
**Phase 1 – Vorindustrielle Stabilität (bis ca. 1800):** Der Energieumsatz der Menschheit war über Jahrtausende weitgehend konstant und an die Flächenverfügbarkeit für Biomasse und Weideflächen für Tiere gebunden. Laut [der Grafik auf Our World in Data.](https://ourworldindata.org/grapher/global-energy-substitution) lag der Primärenergieumsatz bei etwa 5 700 TWh oder 20 EJ.

{{2}}
*****
**Phase 2 – Fossile Energieträger:**

**Kohle und Industrialisierung (ca. 1800–1920):** Die Dampfmaschine erlaubte erstmals die großtechnische Nutzung fossiler Energieträger. Kohle ersetzte zunächst Holz in der Eisenverhüttung und im Eisenbahnbetrieb, dann in der Elektrizitätserzeugung. Der globale Primärenergieumsatz verdreifachte sich bis 1920 auf etwa 60–70 EJ. Entscheidend war dabei nicht nur die höhere Energiedichte der Kohle, sondern die Möglichkeit, Energie von der lokalen Biomasseverfügbarkeit zu entkoppeln.

**Öl und Gas, erste Globalisierung (ca. 1920–1970):** Rohöl und Erdgas ergänzten und verdrängten die Kohle in vielen Anwendungen. Das Automobil, die petrochemische Industrie und der Flugverkehr entstanden als energiehungrige Massenmärkte. Die Kernenergie trat ab den 1960er Jahren hinzu. Der Primärenergieumsatz stieg bis 1970 auf etwa 200–220 EJ.

**Beschleunigtes Wachstum und Ölkrisen (ca. 1970–2000):** Die Ölpreisschocks von 1973 und 1979 bremsten das Wachstum kurzfristig und lösten eine erste Welle von Energieeffizienzinvestitionen in den OECD-Ländern aus. Langfristig setzte sich das Wachstum jedoch fort, getragen vor allem durch aufholende Volkswirtschaften. Der Primärenergieumsatz erreichte um 2000 etwa 400–420 EJ.
*****

{{3}}
**Phase 3 – Wachstum in Asien und Energiewende (ca. 2000–heute):** Das erste Jahrzehnt des 21. Jahrhunderts war geprägt von einem rasanten Wachstum in China und anderen asiatischen Schwellenländern. China überholte die USA als größten nationalen Energieverbraucher. Gleichzeitig sanken die Kosten für Photovoltaik und Windkraft dramatisch. Der Primärenergieumsatz überstieg 2019 erstmals 580 EJ, fiel 2020 infolge der COVID-19-Pandemie vorübergehend und erholte sich danach schnell.
	
#### Energiebilanz Deutschland

In Deutschland wurden im Jahr 2025 laut der AG Energiebilanzen 10 553 PJ Primärenergie umgewandelt. 

``` ascii Ungefähre Struktur der globalen Primärenergieumwandlung (gerundet nach AG Energiebilanzen).

                    ^
  Erdöl      ~36 %  |-----------------------------------*           
  Kohle      ~14 %  |-------------*                                 
  Erdgas     ~27 %  |--------------------------*                    
  Erneuerb.  ~23 %  |---------------------*                         
  Kernenergie  0 %  |                                               
                    +---------+---------+---------+--------->       
                    0         10        20        30        %
                                                                    
  Fossile Gesamtanteil: ca. 77 %                                    
                                                                    
```

{{1}}
*****
Ein besonders anschauliches Instrument zur Darstellung nationaler Energiebilanzen ist das **Energieflussbild** (Sankey-Diagramm). Es zeigt, wie Primärenergie durch den Umwandlungssektor fließt und als Endenergie in den verschiedenen Sektoren landet – einschließlich aller Verluste.

![Breite Linien, die von links nach rechts über das Bild laufen.](./fig/energieflussbild_de_2024.png "Energieflussbild (Sankey-Diagramm) für Deutschland 2024.[^ag_ebilanz]")
*****

[^ag_ebilanz]: [https://ag-energiebilanzen.de](https://ag-energiebilanzen.de)

#### Erdölkonsum – Veranschaulichung

![Foto eines Öltankers, darunter ein Grundriss des Campus Steinfurt, darübergelegt, die Silhouette des Tankers, der von einem bis zum anderen Ende des Campus reicht.](./fig/ti_europe.png "Die TI Europe gehört mit einer Tragfähigkeit von 440 000 t zur weltgrößten Tankerklasse, der Hellespont-Alhambra-Klasse (Foto: Marcus Reiche auf [http://shipphotos.wordpress.com](http://shipphotos.wordpress.com)). Der Größenvergleich mit einer OpenStreetmap des Technologie-Campus Steinfurt soll die Dimension verdeutlichen.")

Wenn man einen mittleren Heizwert von 42 MJ/kg für Rohöl annimmt, wie vielen Schiffsladungen entspricht der jährlich Erdölkonsum Deutschlands? 

[[...]]
@approx(`205.58`)

Laut BAfA sind etwa die Hälfte dieser Mineralölprodukte Diesel. Die andere Hälfte teilt sich auf in ähnlich große Teile Heizöl, Rohbenzin und Flugzeugbenzin und einem etwas kleineren Anteil sonstiger Produkte.
#### Die Wirkungsgradmethode – ein statistischer Fallstrick

Aus Mangel an Rechnungsdaten, wird das Primärenergieaufkommen der Stromerzeugung aus Endenergiedaten zurückgerechnet. Dafür stehen im Wesentlichen zwei Verfahren zur Verfügung: Die **Substitutsionsmethode** und das **Wirkungsgradverfahren** welches heute von den meisten Organisationen, wie OECD, IEA, Eurostat und auch der AG Energiebilanzen verwendet wird.

- Substitutionsmethode (partial substitution method): Mittlerer Wirkungsgrad der Stromerzeugung aus Stoffen die einen Heizwert haben für alle Technologien.

- Wirkungsgradverfahren (physical energy content):

  + Kernenergie: 1/0.33
  + Geothermie: 1/0.1
  + Wind, Wasser, Solar: 1/1

{{1}}
*****
**Übung**

Wie viel Primärenergie wird für die Produktion von 10 GWh elektrischer Energie benötigt, wenn 40 % des Stroms aus fossilen Kraftwerken mit einem mittleren Wirkungsgrad von 50 % stammen, 10 % in Kernkraftwerken und 50 % in regenerativen Anlagen (Sonne, Wind, Wasser) produziert werden (ganze Zahlen einsetzen)?

<!-- data-show-partial-solution -->
``` ascii
+------------+------------+------------+-----------+--------------+------------+
|  Menge GWh |  Technik   |  Anteil %  | Faktor    | Primär-E. GJ | Anteil %   |
+------------+------------+------------+-----------+--------------+------------+
|            |  fossil    |     40     |" [[ 2 ]] "| " [[  8 ]] " |" [[ 50 ]] "|
|            |            |            |           |              |            |
|            +------------+------------+-----------+--------------+------------+
|    10      |  nuclear   |     10     |" [[ 3 ]] "| " [[  3 ]] " |" [[ 19 ]] "|
|            |            |            |           |              |            |
|            +------------+------------+-----------+--------------+------------+
|            |  renewable |     50     |" [[ 1 ]] "| " [[  5 ]] " |" [[ 31 ]] "|
|            |            |            |           |              |            |
+------------+------------+------------+-----------+--------------+------------+
                                         Summe:     " [[ 16 ]] "
										 
```
*****

{{1}}
> **Diskussionsimpuls:** *Nur rund 20 % des deutschen Endenergieverbrauchs entfallen auf Strom – der Rest ist Wärme und Verkehr, großteils fossil. Was bedeutet das für den künftigen Strombedarf, wenn Wärmepumpen und Elektroautos fossile Heizungen und Treibstoff ersetzen sollen?*
	
#### Klimawandel

Konkrete Folgen für Europa:

- steigende Mortalitätsrate, z. B. durch Hitzestress und Vektor-Krankheiten (Dengue-Virus, FSME, …)
- Überflutungen von Küstenregionen
- Überflutungen durch Starkregen
- Rückgang der Biodiversität und Lebensmittelproduktion
- Verschärfung von Wasserknappheit

{{1}}
![](https://www.ipcc.ch/report/ar6/syr/downloads/figures/IPCC_AR6_SYR_Figure_3_3_2.png "Folgen des Klimawandels laut IPCC.")

#### Energietransition und Energiewende

Nicht nur die Menge, sondern auch die **Zusammensetzung** des globalen Primärenergiemixes hat sich tiefgreifend verändert. Diese **Energietransition** findet aber nicht überall gleichzeitig statt, sie zeigt auch eine starke Abhängigkeit vom Einkommen. Man spricht vom »energy stack« oder – vereinfachend – von der **Energieleiter** (*energy ladder*), wobei dabei die Überlappungen vereinfachend aufgelöst werden[^van_der_kroon_2013].

{{1}}
``` ascii Der »Energy Stack« – die Energietransition hängt auch vom Einkommen ab.
                                     Moderne Brennstoffe
                                     +----------------------+ ---
                                     |                      |  ^
                                     | Elektrizität         |  | vorwiegend
                                     |                      |  | regenerativ
                                     | LPG                  |  |
                                     | Biokraftstoffe       |  | emissionsarm
                                     |                      |  |
                        Übergangsbrennstoffe                |  v
                        +---------------------+             | ---
                        |            |        |             |  ^
                        | Holzkohle  |        |             |  | vorwiegend
                        | Petroleum  |        |             |  | fossil
                        | Kohle      +----------------------+  | → Feinstaub-
  Primitive Brennstoffe |                     |                v emissionen
  +------------------------------+            |               --- 
  |                     |        |            |                ^
  |                     +--------|------------+                |
  | Brennholz                    |                             | traditionell
  | Landwirtschaftliche Abfälle  |                             | → indoor air
  | Tierdung                     |                             v pollution
  +------------------------------+                            --- 
  
  |<---- niedriges ---->|<--- mittleres --->|<--- hohes --->|
         Einkommen             Einkommen         Einkommen
```

{{2}}
Jede Transition verlief über mehrere Jahrzehnte und vollständig verdrängt wurde kein Energieträger. Kohle, Öl und Gas **koexistieren** heute mit Biomasse, Kernenergie und Erneuerbaren, sogar mit traditionellen Brennstoffen. 

{{3}}
In Abgrenzung zur Energietransition meint die **Energiewende** den Schritt hin zu einer elektrizitätsbasierten, regenerativen Stromerzeugung.

{{4}}
*****
Motivation der **Energiewende**:

- Klimawandel und dessen soziale Kosten begrenzen
- Souveränität von Staaten erhöhen, dessen fossile Energielager limitiert sind
- humantoxische Immissionen reduzieren
- preiswerte und resiliente Energieversorgung sicherstellen
*****

[^van_der_kroon_2023]: Van der Kroon, B., Brouwer, R., & Van Beukering, P. J. (2013). The energy ladder: Theoretical myth or empirical truth? Results from a meta-analysis. Renewable and sustainable energy reviews, 20, 504-513. [https://doi.org/10.1016/j.rser.2012.11.045](https://doi.org/10.1016/j.rser.2012.11.045)

### Zusammenfassung Modul 1

{{1}}
- **Energie** ist eine Erhaltungsgröße und wird nicht verbraucht, sondern umgewandelt. **Leistung** ist die Energie pro Zeiteinheit. Die Unterscheidung ist fundamental.
{{2}}
- Gesetzliche Einheit für Energie ist das Joule (J), gebräuchlicher und erlaubt ist die Verwendung der **Kilowattstunde** (kWh) mit ihren Vielfachen (MWh, GWh, TWh).
{{3}}
- Der **zweite Hauptsatz der Thermodynamik** begrenzt den Wirkungsgrad jeder thermischen Energieumwandlung auf den **Carnot-Wirkungsgrad** $\eta_C = 1 - T_\text{kalt}/T_\text{heiß}$, in dessen Grenzfall ein Prozess gerade nicht zum Erliegen kommt. Der zweite Hauptsatz ermöglicht **hohe COP** einer Wärmepumpe, je niedriger der benötigte Temperaturhub ist.
{{4}}
- **Exergie** (arbeitsfähiger Anteil) und **Anergie** (nicht arbeitsfähiger Anteil) beschreiben die *Qualität* von Energie. Strom ist reine Exergie.
{{5}}
- **Wirkungsgradketten** bestimmen den Gesamtwirkungsgrad: Jeder zusätzliche Umwandlungsschritt multipliziert die Verluste.
{{6}}
- Der globale Primärenergieumsatz liegt bei ca. 670 EJ/a; rund 80 % stammen aus fossilen Quellen.
{{7}}
- Deutschland erzeugt bereits über 50 % seines Stroms aus erneuerbaren Energien, aber erst ca. 20 % der gesamten Endenergie.
{{8}}
- Die **Wirkungsgradmethode** in der Energiestatistik führt dazu, dass der Beitrag erneuerbarer Energien zum Primärenergiemix geringer ausfällt, als in der Endenergiebilanz.
## Modul 2: Stromerzeugung, Netztechnik und Systemführung

> **Block 2 – Tag 1, Vormittag (ca. 75 Minuten), Nachmittag (ca. 75 Minuten)**
>
> Dieses Modul gibt einen Überblick über konventionelle und regenerative Stromerzeugungstechnologien, den Aufbau des Drehstromnetzes mit seinen Netzebenen sowie die Grundlagen der Systemführung und Netzstabilität.

### 2.1 Konventionelle Stromerzeugung

Die konventionelle Stromerzeugung dominierte das Energiesystem über mehr als ein Jahrhundert. 

- Im europäischen Strommix soll ihr Anteil bis Mitte des Jahrhunderts auslaufen.
- Je nach Region, werden konventionelle Technologien langsamer oder schneller auslaufen.
- CCS (*Carbon Capture and Storage*) ermöglicht eventuell einen Weiterbetrieb im Rahmen der Klimaziele.
- Die Dampfturbinentechnik bleibt relevant bei Verwendung biogener Brennstoffe oder brennbarer Abfälle. 
- International sind die Strategien beim Einsatz der Kernenergie sehr unterschiedlich.

#### Thermische Kraftwerke im Überblick

Das Grundprinzip der meisten konventionellen Kraftwerke ist die **Umwandlung chemischer oder nuklearer Energie in thermische Energie**, die über einen **Kreisprozess** 

- mechanische Arbeit an einer Turbine verrichtet, 
- welche wiederum einen Generator antreibt. 
- Die dabei unvermeidlich anfallende Abwärme wird an die Umgebung oder einen Wärmekunden abgegeben – der thermodynamische Wirkungsgrad ist durch den Carnot-Wirkungsgrad nach oben begrenzt (vgl. Modul 1).

``` ascii Energieumwandlungskette eines thermischen Kraftwerks
                                                                    
      +------------+     +--------+     +---------+     +-----------+
      | Brennstoff |---->| Kessel |---->| Turbine |---->| Generator |---->  Strom     
      | (chem. En.)|     | (therm)|     | (mech.) |     | (elektr.) |
      +------------+     +--------+     +---------+     +-----------+
                              |
                              v 
                         Abwärme an
                         Umgebung 
```

#### Dampfprozesse

Für die Nutzung von **Biomasse und Abfällen** zur Stromerzeugung sind Dampfkraftprozesse wegen ihrer **Wärmezufuhr von außen** künftig weiterhin interessant. Der Dampfkraftprozess ist praktisch unabhängig von **Art und Konsistenz des Brennstoffs**.

**Eckdaten:**

- Leistungsbereich $P_{el}$: bis über 1000 MW
- Vergleichsprozess: Clausius-Rankine
- elektrische Wirkungsgrade: 

  * Steinkohle bei 540–620 °C: 38–46 %
  * Braunkohle bei 540–620 °C: 33–43 %
  * Kernenergie bei 280–320 °C: 33–37 %

- Kaltstartzeit: Stunden bis Tage
- bei KWK: immer mit Stromverlust verbunden
- geeignet für Hochtemperaturabwärmenutzung (GuD, siehe unten)

{{1}}
![](./fig/KreisprozessClausiusRankine.png "Einfacher, unterkritischer Dampfturbinenprozess.")
![](./fig/PrinzipschaltbildDampfKWK.png "Einfaches Dampfkraftwerksschema mit Anzapfdampf für KWK Anwendung.")

{{2}}
*****
Der Dampfkraftwerksprozess 

- beginnt mit einer nahezu isentropen Druckerhöhung mittels Speisewasserpumpe, Zustandsänderung 1 -- 2), 
- danach erfolgt eine isobare Erwärmung im Kessel (2 -- 3), 
- in unterkritischen Prozessen ein kurzer Abschnitt der isobaren und isothermen Wärmeaufnahme während der Phasenumwandlung beim Sieden (3 -- 4), 
- die isobare Überhitzung (4 -- 5), 
- die polytrope Entspannung in der Turbine (5 -- 6) 
- und eine nahezu isotherme Wärmeabgabe geringfügig oberhalb der Umgebungstemperatur (6 -- 1), die durch die Phasenänderung bei der Kondensation von Prozessdampf erreicht wird. 

Die **Zustandsänderungen im Kondensator, Zustandsänderung 6 -- 1)** ist thermodynamisch ideal (niedrige Temperatur, isotherm) und die Stärke dieses Prozesses. Daher führt die Wärmeauskopplung aus einem Clausius-Rankine-Kreisprozess unweigerlich zu Verlusten bei der Stromproduktion.

Die Wärmeaufnahme hingegen erfolgt bei Temperaturen von maximal knapp oberhalb von 600 °C (Spitzentemperatur in überkritischen Prozessen), im Mittel deutlich darunter. Bei der Verbrennung können weitaus höhere Temperaturen erreicht werden. Die Übertragung dieser Temperaturen auf das Arbeitsmedium Wasser durch die Wand der Kesselrohre ist jedoch schwierig, da keine Werkstoffe existieren, welche diesen Temperaturen  bei über 280 bar Innendruck standhalten und zu wirtschaftlichen Kosten hergestellt werden können.
*****

{{3}}
*****
**Beispiel: Strohkraftwerk Emlichheim**

![](./fig/Strohkw_Turbine.jpg "Generator, Getriebe und Turbine (8500 Umdrehungen pro Minute) des Strohkraftwerks in Emlichheim. Die Turbine hat zwei Anzapfdampfleitungen und eine Entnahmedampfleitung zur Versorgung einer Kartoffelstärke-Fabrik. Die Nennleistung des Generators beträgt knapp 12 MW.")
![](./fig/Strohkw_Kondensator.jpg "Unterhalb der Turbine befindet sich der Kondensator, hier mit dem Fernwärme-Rücklauf im Vordergrund.")
![](./fig/Strohkw_Lager.jpg "Das Kraftwerk benötigt bei Nennleistungg etwa 12 Tonnen Stroh pro Stunde; das entspricht etwa einer mittleren LKW Ladung. Damit wird eine Feuerungswärmeleistung von knapp 50 MW erreicht. Im Lager kann Stroh für ein Wochenende vorgehalten werden.")
*****

#### Gasturbinen

Eine **Gasturbine** verbrennt Erdgas (oder Heizöl) in einer Brennkammer und treibt mit dem heißen Abgas eine Turbine an. Gasturbinen **im offenen Prozess** zeichnen sich durch **relativ kurze Startzeiten** (Warmstart in Minuten) und hohe Regelbarkeit aus. Sie eignen sich hervorragend als Spitzenlastkraftwerke und zur Bereitstellung von Regelenergie.

**Eckdaten:**

- Leistungsbereich $P_{el}$: bis etwa 450 MW
- Vergleichsprozess: Joule (Brayton)
- elektrische Wirkungsgrade: 

  * unter 10 MW el. Leistung: 20–30 %
  * über 10 MW el. Leistung: 30–40 %

- Kaltstartzeit: Minuten bis Stunden
- geeignet für Spitzenlast, Regelenergie und Kombination mit Dampfprozessen
- sehr hohe Leistungsdichte (etwa Faktor 30 im Vergleich zu Kolbenmaschinen)

{{1}}
Der Wärtsilä RT-flex96C Zweitakt-Schiffsantrieb ist mit 80 MW mechanischer Antriebsleistung eine der leistungsstärksten Kolbenmaschinen der Welt und wiegt 2 300 t. Eine der leistungsstärksten Gasturbinen ist die Siemens SGT5-8000H. Mit 440 t wiegt die Turbine insgesamt etwas mehr als die Kurbelwelle des RT-flex96C, leistet mit 450 MW elektrischer Leistung aber fast sechs mal so viel. Daher können  Gasturbinen für viel größere **Einzelleistungen** angeboten werden als Kolbenmaschinen. 

{{2}}
Das Beispiel Abgasturbolader zeigt, dass Gasturbinen auch **miniaturisiert** werden können. Für KWK Anlagen geeignete Aggregate starten bei einer elektrischen Leistung von 3 kW. Die Miniaturisierung führt wegen der geringen Durchmesser zu sehr hohen Drehzahlen bis in die Größenordnung von 300 000 U/min.

{{3}}
Die Einsatzbereiche überschneiden sich mit dem Einsatzbereich der Kolbenmaschinen, decken prinzipiell aber Anwendungen mit höheren Leistungen ab. Gasturbinen können auch größere **Fernwärmenetze** versorgen.

{{4}}
Gasturbinen haben prinzipiell geringere Ansprüche an die Brennstoffe als Kolbenmaschinen, so dass fast alle flüssigen und gasförmigen Brennstoffe einsetzbar sind, auch bivalent. Sogar Rohöl und Restgase aus Industrieprozessen sind prinzipiell einsetzbar. Durch die kontinuierliche Verbrennung sind die **Flammparameter und Abgaswerte** gut kontrollierbar.

{{5}}

![](./fig/PrinzipschaltbildGT.png "Prinzipschaltbild einer offenen Gasturbinenanlage.")
![](./fig/KreisprozessJoule.png "Der Joule Prozess eignet sich als Vergleichsprozess für Gasturbinenanlagen. Die Prozessschritte sind in die Skizze einer Gasturbine (SGT5-8000H) gekennzeichnet.")
![](./fig/SiemensSGT58000H_Foto.jpg "Eine SGT5-8000H bei der Werksmontage [^vdi2014]")

{{6}}
- Zwischen 1 und 2 wird die Verbrennungsluft in einem Verdichter komprimiert. 
- Zwischen 2 und 4 findet die Verbrennung in der Brennkammer statt. 
- Zwischen 3 und 4 expandiert das Gas in der Turbine. 
- Der letzte Schritt existiert hier nur theoretisch, er wird durch den Austausch der Verbrennungsgase durch Frischluft ersetzt. 

{{7}}
*****
**Carnotisierung:**

Unter **Carnotisierung** versteht man die Erhöhung des Wirkungsgrads, indem die **Temperaturspreizung** zwischen Wärmeaufnahme und Wärmeabgabe erhöht wird. Es gibt mehrere Möglichkeiten:

- Erhöhung der Verbrennungstemperatur (Grenzen durch Materialwahl).
- Optimierung des Druckverhältnisses (Leistungsdichte sinkt).
- mehrstufige Verbrennung (technisch aufwändig).
- innere Wärmeübertragung

![](./fig/KreisprozessJoule_Carnotisierung.png "Carnotisierung durch Temperaturerhöhung und Optimierung des Druckverhältnisses.")
![](./fig/KreisprozessJoule_zweistufig.png "Gasturbinenprozess mit zweistufiger Verbrennung (Beispiel: Alstom GT-26).")
![](./fig/KreisprozessJoule_Rekuperator.png "Gasturbinenprozess mit interner Wärmeübertragung (Caterpillar Solar Turbines Mercury 50.).")
*****

[^vdi2014]: KLEMPERT, Oliver. Der Energie-Riese. *VDI nachrichten* 22, 3 (2014)
 
#### Gas-und-Dampf-Kombikraftwerk

Das **Gas-und-Dampf-Kombikraftwerk** (*GuD*, englisch *Combined Cycle*) kombiniert eine Gasturbine mit einem nachgeschalteten Dampfkraftprozess: Die heiße Abluft der Gasturbine (ca. 500–600 °C) erzeugt in einem Abhitzekessel Dampf, der eine weitere Turbine antreibt. Durch diese Kaskade werden **Wirkungsgrade von 58–63 %** erreicht – die höchsten unter allen thermischen Kraftwerken. GuD-Kraftwerke vereinen relativ hohe Effizienz mit guter Regelbarkeit und gelten als wichtige Übergangstechnologie der Energiewende.

![](./fig/PrinzipschaltbildGuD.png "Prinzipschaltbild einer GuD Anlage mit Wärmeauskopplung.")
![](./fig/KreisprozessGuD.png "Die Verbleichsprozesse für den Gasturbinenprozess und den Dampfturbinenprozess ergänzen sich. Der Gasturbinenprozess bringt die hohe obere und der Dampfturbinenprozess eine niedrige untere Prozesstemperatur ein.")

#### Kolbenmaschinen

Kolbenmaschinen erreichen bei kleinen Leistungen deutlich höhere Wirkungsgrade als Gasturbinen und sind besser regelbar.

**Eckdaten:**

- Leistungsbereich $P_{el}$: unter 10 MW, selten größer 2 MW
- Vergleichsprozess: Seiliger
- elektrische Wirkungsgrade:
  * unter 1 MW el. Leistung: 25–35 %
  * über 1 MW el. Leistung: 35–45 %
- Kaltstartzeit: Minuten
- geeignet für kleinere Wärmenetze und Wärmeauskopplung auf mittlerem Temperaturniveau

{{1}}
![](./fig/PrinzipschaltbildKolbenmaschine.png "Prinzipschaltbild mit Kolbenschaltbild, wie es für ein Blockheizkraftwerk (BHKW) typisch ist.")
![](./fig/KreisprozessSeiliger.png "Als Vergleichsprozess für Diesel- und Otto-Motoren eignet sich der Seiliger-Prozess.")
![](./fig/BHKW_FH_Ansicht.jpg "Blockheizkraftwerk des BLB NRW auf dem Campus Steinfurt der FH-Münster. Baujahr 2012, 12 Zylinder Gas-Ottomotor, 240 kW elektrische Leistung, 36 % Wirkungsgrad, 400 V")

{{2}}
- Zwischen den Punkten 1 und 2 wird das Gemisch (Ottomotor) oder die Verbrennungsluft (Dieselmotor) verdichtet. 
- Der Seiliger-Prozess teilt den Vorgang in eine näherungsweise isochore Explosion (2-2') 
- und eine isobare, langsame Verbrennung (2'-3) auf. Im Ottomotor wird der isochore Anteil überwiegen, im Dieselmotor der isobare. 
- Zwischen 3 und 4 expandieren die heißen Verbrennungsgase nahezu isentrop. 
- Nutzarbeit wird zwichen 2' und 4 verrichtet. 
- Die Abkühlung des Brennstoffs zwischen 4 und 1 ist nur noch theoretisch Teil des Prozesses. Real werden die Verbrennungsgase einfach gegen Umgebungsluft ausgetauscht.

{{3}}
*****
Als Brennstoffe eignen sich:

- Heizöl und flüssige Biokraftstoffe
- Erdgas, Flüssiggas
- Klär- und Deponiegas, Grubengas
- Biogas
- Kokerei- und Synthesegase aus Kohle oder Holz (Hackschnitzel- oder Pellet-BHKW)
*****

#### Kraft-Wärme-Kopplung

Bei der **Kraft-Wärme-Kopplung** (*KWK*, englisch *Combined Heat and Power*, *CHP*) wird die Abwärme des Stromerzeugungsprozesses nicht an die Umgebung abgegeben, sondern als Nutzwärme für Fernwärme, Prozesswärme oder Gebäudeheizung verwendet. Bei Dampfprozessen sinkt dadurch der elektrische Wirkungsgrad gegenüber einem reinen Kondensationskraftwerk, aber der **Gesamtnutzungsgrad** (Strom + Wärme) steigt auf 80–95 %. 

KWK-Anlagen reichen von großen Heizkraftwerken über industrielle Blockheizkraftwerke (*BHKW*) bis zu kleinen Anlagen im Gebäudebereich. Die Wärmeauskopplung wurde in den vorherigen Kapiteln (Strohkraftwerk, BHKW Campus Steinfurt) schon erwähnt.

{{1}}
*****
**Rechnenübung:** Vergleichen Sie die getrennte Erzeugung von Strom- und Wärme (linke Spalte) mit der kombinierten Erzeugung (KWK, rechte Spalte) für die Verbrennung von biogenem Festbrennstoff. In beiden Fällen wird ein Dampfprozess für die Stromerzeugung genuzt. Runden Sie alle Ergebnisse auf **ganze Prozentpunkte**. Runden Sie den Wirkungsgrad bei der Berechnung des KWK Brennstoffbedarfs nicht zu stark.

<!-- data-show-partial-solution -->
``` ascii  Sankey-Diagramm: Getrennte Erzeugung vs. KWK am Beispiel biogener Festbrennstoff, Dampfprozess mit moderaten Dampfparametern (schematisch)

 obere Prozesstemperatur: 480 °C      Strom      |                         Strom          Wärme
 Kühlwassertemperatur: 30 °C          300 kW     |  Wärme: 120 °C          300 kW         500 kW
 Wirkungsgrad etwa 2/3 Carnot           /\       |                                         /\
                                       /  \      |                            /\          /  \
                                      /    \     |                           /  \        /    \
                                     +      +    |                          +    +      +      +
              Kondensationskraftwerk |      |    | KWK-Anlage               |    |      |      |
              +----------------------'      |    | +------------------------'    |      |      |
               \                            |    |  \                            |      |      |
                \                           |    |   \                         --+------'      |
                 \ " [[ 750 ]]kW "     --+--'    |    \ " [[ 941 ]]kW"                         |
                 /                       |       |    /                                        |
                /                        |       |   /                                         |
               /                         |       |  /                   --+--------------------'
              +-----------------.        |       | +-------------------.  |
                                |        |       |                     |  |
                                +        +       |                     +  +
                                 \      /        |                      \/
                                  \    /         |                   Verluste
                                   \  /          |                "  [[ 15 ]]% "
                                    \/           |
                                  Abwärme        |
                                " [[ 450 ]]kW "  |
                                                 |
  Wirkungsgrad Kessel 90 %        Wärme          |
                                " [[ 500 ]]kW"   |
                                                 |
                                     /\          |
                                    /  \         |
                                   /    \        |
                                  +      +       |
              Heizkessel          |      |       |
              +-------------------'      |       |
               \                         |       |
                ) " [[ 556 ]] "          |       |
               /               --+-------'       |
              +---------------.  |               |
                              |  |               |
                              +  +               |
                               \/                |
                                                 |
                             Verluste            |
                           " [[ 56 ]]kW "        |
                                                 |
 ------------------------------------------------+------------------------------------------------ 
 Gesamtbrennstoffleistung: " [[ 1306 ]]kW"       |          "  [[ 941 ]]kW"
                                                 |
 Einsparung:                                     |          "  [[  28 ]]%"


```
[[?]] Wirkungsgrad bei der Berechnung des KWK Brennstoffbedarfs: $300\ \text{kW} / 0,3187 \approx 941\ \text{kW}$
*****

{{2}}
*****
Alternative oder ergänzende Wärmenutzungen können die Gesamtwirtschaftlichkeit erhöhen. Beispiele:

- Trocknungsanlagen, z. B. Holz, Dung
- Absorptionskälteanlage, z. B. für Klimakälte im Sommer
- Organic-Rankine-Cycle, ein Dampfprozess mit organischem Arbeitsmedium (Kältemittel) für besonders niedrige Temperaturen
- Stirling-Maschine, eine Kolbenmaschine mit Wärmezufuhr von außen
*****

#### Kraftwerkspark und Kraftwerksstrategie

Laut [Kraftwerksliste der Bundesnetzagentur](https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/Versorgungssicherheit/Erzeugungskapazitaeten/Kraftwerksliste/start.html) ist in Deutschland (Stand 2026)

- eine Erzeugungskapazität von rund 260 GW in Betrieb,
- knapp 190 GW davon nutzen regenerative Energiequellen.

{{1}}
![](./fig/bnetza_kwliste.png "In Betrieb befindliche Kraftwerkskapazität in Deutschland laut Bundesnetzagentur.")

{{2}}
??[](https://pv238554.fh-muenster.io/energiewirtschaft/kraftwerke-in-deutschland.html "Lage der Kraftwerke in Deutschland ohne Windkraft und Photovoltaik.")

{{3}}
*****
Der deutsche Kraftwerkspark befindet sich in einem Umbruch. 

- Der Kernenergieausstieg wurde 2023 abgeschlossen, 
- der Kohleausstieg ist gesetzlich für spätestens 2038 vorgesehen, 
- politisch wird ein früherer Ausstieg (2030) angestrebt. 
*****

{{4}}
*****
Die **Kraftwerksstrategie** der Bundesregierung sieht vor:

- Ausschreibung von 12 GW steuerbarer Kapazität in 2026,
- davon 10 GW neue Gaskraftwerke zur Überbrückung mehrerer Tage, IBN spätestens für 2031 geplant,
- weitere Ausschreibungen für steuerbare Kapazität in 2027 und 2029/2030, IBN ebenfalls in 2031 (auch Bestand),
- alle Gaskraftwerke sollen wasserstofffähig (*H₂-ready*) sein und nach 2045 ohne fossile Brennstoffe auskommen, 
- 2 GW Kraftwerksleistung sollen 2040 und weitere 2 GW 2043 auf Wasserstoff umgestellt werden.
*****

#### Vergleich konventioneller Kraftwerkstypen

<!-- data-type="none" -->
| Typ          | Wirkungsgrad | Regelbarkeit | CO₂-Intensität           | Typische Rolle           |
|--------------|--------------|--------------|--------------------------|--------------------------|
| Braunkohle   | 33–43 %      | gering       | sehr hoch (~1.000 g/kWh) | Grundlast                |
| Steinkohle   | 38–46 %      | mittel       | hoch (~800 g/kWh)        | Mittellast               |
| Kernkraft    | 33–37 %      | gering       | sehr gering (Betrieb)    | Grundlast                |
| Gasturbine   | 30–40 %      | sehr hoch    | mittel (~500 g/kWh)      | Spitzenlast              |
| GuD (Erdgas) | 58–63 %      | hoch         | mittel (~350 g/kWh)      | Mittellast               |
| KWK (Erdgas) | 38–45 %      | mittel       | mittel                   | Grundlast (wärmegeführt) |

### 2.2 Regenerative Stromerzeugung

Regenerative Energiequellen nutzen Solarstrahlung, Wind, Wasserkraft, Biomasse, Erdwärme, Wellenkraft oder den Tidehub.

#### Photovoltaik

**Photovoltaik** (*PV*) wandelt Sonnenlicht direkt in elektrischen Strom um. Das physikalische Prinzip beruht auf dem **photovoltaischen Effekt**: 

- In einem Halbleitermaterial (meist kristallines Silizium) erzeugen eintreffende Photonen Elektron-Loch-Paare, 
- die durch ein internes elektrisches Feld (p-n-Übergang) getrennt werden 
- und so eine Gleichspannung liefern.

##### Strahlungssituation
<!--
@direkt: [[ (direkt) | reflektiert | diffus ]]
@reflektiert: [[ direkt | (reflektiert) | diffus ]]
@diffus: [[ direkt | reflektiert | (diffus) ]]
-->

Die Strahlung setzt sich zusammen aus **direkter Strahlung**, **diffuser Strahlung** und **reflektierter Strahlung**.

``` ascii
             \           \                    \
              \           \                    \
               \           v                    \
                \           .----.               \
                 \       .-(      )-.             \
                  \     (            )             \"    @direkt      "
                   \     '----------' .             \
                    \                .   .           \
                     \                 .    .         \   /
                      \                  .     .       v /
                       \                   .      .     /
                        \                    .       . /
                         \ "  @diffus        " .      /
                          \                      .   /
                           \                       ./
                            \                      / PV
                             \                    / Modul
                              \                  /
                               \               ./"  @reflektiert     "
                                \            . /
                                 \         .  /
                                  \      .   /
                                   \   .    /
                                    v.     /
                    +------------------------------------------------------------
                    |              Albedo
                    |
                    |
                    |
                                     
```

![](./fig/mertens_albedo.png "Relevanz der Albedo für die Ertragsermittlung.[^mertens]")

[^mertens]: Conrad Mertens *Photovoltaik*

##### Ertragsberechnung und Einflussfaktoren

Der Jahresertrag einer PV-Anlage hängt ab von 

- der **Globalstrahlung** am Standort (in Deutschland ca. 900–1.200 kWh/m²/a), 
- der Modulausrichtung (optimal für maximale Leistung: Süd, ca. 30° Neigung), 
- der Verschattung,
- der Albedo der Umgebung,
- er Temperatur (höhere Temperatur senkt den Wirkungsgrad), 
- dem Modulwirkungsgrad (mono-Si ca. 20–24 %, poly-Si ca. 17–20 %) und 
- Systemverlusten (Leitungen, Wechselrichter, Verschmutzung). 

Als Faustformel gilt: In Deutschland erzeugt 1 kW installierte PV-Leistung ca. **900–1.100 kWh pro Jahr**.

Bei Direktvermarktung kann eine abweichende Ausrichtung sinnvoll sein, da nicht der **Stromertrag** sondern der **monetäre Ertrag** maximiert werden soll.

![](./fig/solargis_pot.png "Photovoltaikpotenzial in Deutschland.[^solargis]")
![](./fig/solargis_eu.png "Photovoltaikpotenzial in Deutschland.[^solargis]")
![](./fig/mertens_ausrichtung.png "Einfluss der Dachausrichtung auf den Ertrag.[^mertens]")
![](./fig/mertens_temperatur.png "Temperatureinfluss auf die Modulleistung.[^mertens]")

[^solargis]: [https://solargis.com/resources/free-maps-and-gis-data](https://solargis.com/resources/free-maps-and-gis-data)

##### Anlagentypen

- **Aufdach-Anlagen:** Auf Gebäudedächern installiert, typischerweise einige kW bis wenige MW; oft mit Eigenverbrauchsoptimierung kombiniert.

- **Freiflächen-Anlagen:** Großflächige Anlagen auf Konversionsflächen, Äckern oder Brachland; Leistung bis in den dreistelligen MW-Bereich.

- **Agri-PV:** Module werden in erhöhter Aufständerung über landwirtschaftlich genutzten Flächen montiert. Die Fläche wird doppelt genutzt – für Stromerzeugung und für Ackerbau oder Tierhaltung. Der Schatten der Module kann in heißen Sommern sogar ertragssteigernd wirken.


##### Systemaufbau und Verschaltung

Eine PV-Zelle liefert typischerweise eine Spannung von 0,5–0,7 V bei einem Strom, der proportional zur bestrahlten Fläche ist. 

- Zellen werden in Serie zu **Modulen** verschaltet (typisch 60–72 Zellen, ca. 30–45 V Leerlaufspannung), 
- Module in Serie zu **Strings** und 
- Strings parallel zu einem **Generatorfeld**. Die Serienschaltung erhöht die Spannung, die Parallelschaltung den Strom.

##### Bypassdioden

Wird eine einzelne Zelle verschattet (Schornstein, Pfahl, Blatt, Vogelkot), kann sie den Strom des gesamten Strings begrenzen und sich als elektrischer Verbraucher erwärmen (*Hot Spot*). **Bypassdioden** überbrücken verschattete Zellgruppen, um diesen Effekt zu minimieren – sie leiten den Strom am verschatteten Abschnitt vorbei, allerdings geht die Leistung dieses Abschnitts verloren.

``` ascii Verschaltung eines PV-Strings mit Bypassdioden
                                                                    
          String (Serienschaltung von Modulen) 
          M1         M2         M3         M4         M5
          +---+      +---+      +---+      +---+      +---+
          |   |      |   |      |░ ░|      |   |      |   |
   -->+---*   *--*---*   *--*---o ░ o--*---*   *--*---*   *--*--> zum
      |   |   |  |   |   |  |   |░  |  |   |   |  |   |   |  |    Wechselrichter       
      |   +---+  |   +---+  v   +---+  ^   +---+  |   +---+  |
      |          |          |          |          |          |
      +----|<----o----|<----*----|<----*----|<----o----|<----+ 
          
          Bypassdioden (leiten bei Verschattung, hier Modul 3)

```

##### Wechselrichter und MPP-Tracking

PV-Module erzeugen Gleichstrom, das öffentliche Netz arbeitet mit Wechselstrom. Der **Wechselrichter** (*Inverter*) übernimmt die Umwandlung und ist zugleich die intelligente Steuereinheit der Anlage. Er implementiert das **MPP-Tracking** (*Maximum Power Point Tracking*): Da die Kennlinie einer PV-Zelle (Strom als Funktion der Spannung) einen ausgeprägten Punkt maximaler Leistung besitzt, der sich mit Einstrahlung und Temperatur verschiebt, regelt der Wechselrichter den Arbeitspunkt kontinuierlich auf dieses Maximum. Moderne Wechselrichter erreichen Umwandlungswirkungsgrade von über 98 %.

``` ascii

          I (A)
            ^
            |
            |
            |    ·       ·       ·       ·        · 
            |                                               · 
            |                                                      ·    MPP
       Iopt |<--------------------------------------------------------->×
            |                                                           ^   ·
            |                                                           |      ·
            |                                                           |        ·
            |                                                           |          ·
            |                         P (W)                             |           ·
            |                                                           |            ·
            |                                                           |             ·
            |                                                           v              ·
            +------------------------------------------------------------------------------> U (V)
                                                                      U_opt
```




##### Prüfverfahren und Qualitätssicherung

PV-Module werden unter **Standard-Testbedingungen** (*STC*: 1.000 W/m² Einstrahlung, 25 °C Zelltemperatur, AM 1,5 Spektrum) charakterisiert. 

Wichtige Prüfverfahren umfassen 

- Elektrolumineszenz-Aufnahmen (Erkennung von Mikrorissen),
- Thermografie (Erkennung von Hot Spots), 
- Leistungsmessung am Flasher und Langzeit-Degradationstests. Typische Degradationsraten liegen bei 0,3–0,5 % Leistungsverlust pro Jahr.


#### Windkraft
##### Windsysteme

Luft oberhalb von Flächen, auf denen die Sonne senkrecht einstrahlt, heizt sich besonders stark auf. Ein **Konvektionssystem** entsteht, welches auf der Erde[^1] **aus insgesamt sechs gürtelartigen Zonen** besteht, jeweils drei auf der Nord- und drei auf der Südhalbkugel.

![](./fig/vertical_wind.png "Vereinfachte Darstellung der vertikalen Konvektionszellen auf der Erde.")

{{1}}
Die **Corioliskraft lenkt Winde ab** – auf der Nordhalbkugel nach rechts, auf der Südhalbkugel nach links. **Tiefdruckgebiete auf der Nordhalbkugel rotieren deshalb linksherum.** Ist das direkt einleuchtend?

{{2-3}}
![](./fig/wi_coriolis1.png "Luft, die sich vom Nordpol aus betrachtet, auf der Nordhalbkugel bewegt...")

{{3-4}}
![](./fig/wi_coriolis2.png "...scheint sich im rotierenden Bezugssystem...")

{{4}}
![](./fig/wi_coriolis3.png ".. nach rechts zu bewegen.")

{{5}}
Strömt Luft auf der Nordhalbkugel von allen Seiten auf ein Tiefdruckgebiet zu und wird dabei nach rechts abgelenkt, so rotiert die Luft im Tiefdruckgebiet automatisch nach links.

{{6}}
![](./fig/wi_coriolis4.png "Ein Tiefdruckgebiet kann man sich wie einen Kreisverkehr vorstellen. Man fährt rechts herum hinein, aber linksherum hindurch.")

{{7}}
![](https://eoimages.gsfc.nasa.gov/images/imagerecords/68000/68992/Iceland.A2003247.1410.1km.jpg "Foto eines Islandtiefs[^nasa].")

{{8}}
Im **Hochdruckgebiet** sinkt die Luft aus höheren Luftschichten nach unten. Dabei erwärmt sie sich. **Wolken können sich nicht bilden.** Die warme Luft strömt Richtung Tiefdruckgebiet und nimmt dabei von der Erdoberfläche Wasser auf. Im Tiefdruckgebiet steigt die Luft wieder nach oben, expandiert und kühlt sich ab. Dabei kondensiert Wasser aus. Es bilden sich Wolken.

{{9}}
Auch auf die großskaligen Windsysteme hat die Corioliskraft Einfluss. Durch die Ablenkung entstehen Westdrift (Westerlies) und Passat (Trade wind).

{{10}}
![](./fig/wi_surface_wind1.png "Westdrift und Passat.")

{{11}}
*****
Wir können also erwarten, dass es auf der Erde für die Windkraft **geeignete Gebiete** und weniger geeignete Gebiete gibt. Darauf gehen wir genauer ein, wenn wir **Ertragsberechnungen** durchführen und **Windkraftpotenziale** ermitteln.

Siehe auch:

- [Global Wind Atlas](https://globalwindatlas.info)
- [European Wind Atlas](https://map.neweuropeanwindatlas.eu/)
*****

[^1]: Die Anzahl der Zonen hängt von vielen Parametern ab, wie dem Durchmesser des Planeten, der Dichte und Dicke der Atmosphäre und der Intensität der Einstrahlung des zentralen Sterns.

[^nasa]: [visibleearth.nasa.gov](https://visibleearth.nasa.gov/images/68992/low-off-iceland)

##### Betzsches Gesetz

Die **kinetische Energie** des Windes folgt aus der bekannten Gleichung der Newtonschen Mechanik $E_{kin}=\frac{1}{2}\cdot m\cdot v^{2}$. In der Gleichung steht die Dichte, $\varrho,$ die Geschwindigkeit, $v$, und die durchströmte Fläche, $A$.

$$ E_\mathrm{kin} = \frac{1}{2} \cdot m \cdot v^{2} $$

mit dem Massenstrom:

$$ \dot{m} = \varrho \cdot v \cdot A $$

folgt die Leistung des Windes:

$$  P = \frac{1}{2} \cdot \varrho \cdot A \cdot v^{3} $$

{{1}}
Die Leistung des Windes hängt also von der **dritten Potenz** seiner Geschwindigkeit ab. Wenn sich die Windgeschwindigkeit verdoppelt, dann verachtfacht sich die Leistung.

{{2}}
Der **Entzug kinetischer Energie reduziert den Massenstrom** durch die Maschine. Darauf folgt eine **Optimierungsaufgabe**. 

{{3}}
*****
Die **Stromröhrentheorie** veranschaulicht die Optimierungsaufgabe.

![](./fig/wi_stream_tube.png "Eine definierte Fläche, durch die kein Fluid strömt, formt eine gedachte Stromröhre.")
*****

{{4}}
*****
Die Leistung eines Windrades folgt aus der Differenz der Windleistung weit vor und weit hinter der Erntefläche.

$$  P_\mathrm{el} = \frac{1}{2} \cdot \dot{m} (v_1^2 - v_2^2) $$

Mit dem Massenstrom im Rad,

$$  \dot{m} = \varrho \cdot A \cdot \frac{v_1 + v_2}{2} $$

folgt

$$  P_\mathrm{el} = \frac{1}{4} \cdot \varrho \cdot A \cdot v_1^3 \cdot \left( 1 + \frac{v_2}{v_1} \right) \cdot \left( 1 - \left( \frac{v_2}{v_1} \right)^2 \right) $$

Diese Leistung wird maximal bei

$$  \frac{v_2}{v_1} = 1/3 $$
*****

{{5}}
Dieser Zusammenhang wird **Betzsches Gesetz** genannt. Die Leistung der Maschine ist genau dann maximal, wenn das Verhältnis von Eintritts- zu Austrittsgeschwindigkeit $1/3$ ist. Die **elektrische Leistung beträgt dann $16/27$ der kinetischen Energie des Windes**. Wir können der Luft somit nicht mehr als knapp 60 % seiner Energie entziehen.

##### Typen von Windkraftanlagen

Unterscheidungsmerkmale:

- aerodynamisches Prinzip: Widerstands- oder Auftriebsläufer
- Orientierung der Welle: horizontal oder vertikal
- Anordnung des Rotor: luv oder lee (upwind / downwind)
- Schnelllaufzahl, $\lambda$ (Verhältnis aus Blattspitzengeschwindigkeit und Auslegungswindgeschwindigkeit)
- Triebstrangkonzept (Direktantrieb oder Getriebestrang
- Regelkonzept (Pitch oder Stall)

##### Aerodynamisches Prinzip

###### Widerstandsläufer

**Widerstandsläufer** bestehen aus **Bechern oder Segeln**, die an einer **vertikalen Welle** befestigt, senkrecht zum Wind ausgerichtet werden.

{{1}}
*****
Mit der Relativgeschwindigkeit

$$ w = v_1 - u $$

und der Widerstandskraft

$$ F_W = c_W \cdot \frac{1}{2} \cdot \varrho \cdot A \cdot w^2 = c_W \cdot \frac{1}{2} \cdot \varrho \cdot A \cdot (v_1 - u)^2 $$

folgt für die Leistung

$$ P = F_W \cdot u = \frac{1}{2} \cdot \varrho \cdot A \cdot v_1^3 \cdot c_W \cdot \left( 1 - \frac{u}{v_1} \right)^2 \cdot \frac{u}{v} $$

und mit der Schnelllaufzahl $\lambda = \frac{u}{v_1}$ folgt der Leistungsbeiwert $c_p$:

$$ c_p(\lambda) = c_W \cdot \lambda \cdot (1- \lambda)^2 $$
*****

{{2}}
*****
Wir plotten den Leistungsbeiwert $C_p$ der persischen Windmühle als Funktion der Schnelllaufzahl $\lambda$.

Ausgewählte Widerstandskoeffizienten:

| Körper             | $c_W$ |
|--------------------|-------|
| Kreisplatte        | 1,11  |
| Quadratplatte      | 1,10  |
| Kugelschale konvex | 0,34  |
| Kugelschale konkav | 1,33  |

``` python @PyScript.repl
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
nx = 100
lmbd = [x/nx for x in range(nx)]
cw = 1.0
cp = [cw*x*(1-x)**2 for x in lmbd]
ax.plot(lmbd, cp)
ax.grid(True)
ax.set_xlabel('Schnelllaufzahl $\lambda$')
ax.set_ylabel('Leistungsbeiwert $c_p$')
fig
```
*****

###### Auftriebsläufer

**Auftriebsprofile** funktionieren wie Turbinenschaufeln, **Flugzeugtragflügel** oder Schratsegel. Durch die reibungsarme und ablösungsfreie **Umlenkung** der Strömung am Rotorblatt, wird auf das Rotorblatt eine Kraft ausgeübt. Das Blatt weicht zurück und entzieht der strömenden Luft kinetische Energie.

{{1}}
*****
Die Auftriebskraft, $F_A$ folgt aus:

$$ F_A = c_A \cdot \frac{1}{2} \cdot \varrho \cdot A \cdot w'^2 \cdot z $$

Darin sind $c_A$ der Auftriebskoeffizient und $w'$ die relative Anströmgeschwindigkeit des Profils. Um die Auftriebskraft für einen ganzen Rotor zur erhalten, wird der Ausdruck noch mit der Blattanzahl $z$ multipliziert.
*****

{{2}}
*****
Wir sehen, dass der Rotor bei gegebenem Auftriebskoeffizienten $c_A$ nur **schnell genug bewegt** oder die **richtige Blattanzahl** $z$ gewählt werden muss, um die Kraft $F_A$ so einzustellen, dass das Betzsche Maximum getroffen wird.

Übliche Schnelllaufzahlen von Auftriebsläufern liegen bei 5 bis über 10 für Offshore-Anlagen mit nur zwei Rotorblättern.
*****

##### Regelkonzept

**Stall-Regelung:**

Bei dieser **passiven Regelung** wird die Rotorblattgeometrie so gestaltet, dass bei Erreichen der Nennleistung die Strömung abreißt (stall) und so die Rotorleistung ohne aktive Blattverstellung begrenzt ist. Stall-Anlagen waren vor allem in der Anfangszeit bei Anlagen > 1.5 MW verbreitet (z. B. Vestas).

![](./fig/wi_nm60.jpg "Stall geregelte Windkraftanlage NEG-Micon NM60.")
![](./fig/wi_nm60_blattspitze.jpg "Verstellbare Blattspitze einer NEG-Micon NM60.")

{{1}}
*****
**Pitch-Regelung:**

Die Rotorblätter werden **aktiv** verstellt, um die Anströmung und damit die aufgenommene Leistung zu regeln. Dies erlaubt eine kontinuierliche Anpassung an die Windverhältnisse, heute Standard.
*****

##### Übersicht der Anlagentypen
<!--
@lambda0: $ \lambda < 1 $
@lambda1: $ \lambda \le 2 $
@lambda2: $ 2 < \lambda \le 10 $
@lambda3: $ 10 < \lambda $
@AeroPrzA: [[ ( Auftrieb ) | Widerstand ]]
@AeroPrzW: [[ Auftrieb | ( Widerstand ) ]]
@AusrWllv: [[ horizontal | ( vertikal ) ]]
@AusrWllh: [[ ( horizontal ) | vertikal ]]
-->

Wir können die Unterscheidungsmerkmale in einem Schema zusammenfassen. Wählen Sie oben das aerodynamische Prinzip und in der zweiten Zeile die zum restlichen Schema passende Wellenausrichtung.

<!-- data-show-partial-solution -->
``` ascii
.-----------------------.      .-----------------------.
| " @AeroPrzW          "|      | " @AeroPrzA          "|
|                       |      |                       |
'-----------------------'      '-----------------------'
      |                                /      \
      |                               /        \
      |                              /          \ 
      V                             V            V 
.---------------------. .----------------------..----------------------.
| " @AusrWllv        "| | " @AusrWllh         "|| " @AusrWllv         "|
|                     | |                      ||                      |
'---------------------' '----------------------''----------------------'
      |                       /            \      | 
      |                      /      .-------\-----'
      |                     V       |        V 
      |               .------.      |      .------. 
      |               | luv  |      |      | lee  | 
      |               '------'      |      '------' 
      |                /    \       |       /    \ 
      1               2      3      6      4      5
      |              /        \     |     /        \
      V             V          V    V    V          V
.-----------..-----------..-------------------..------------. 
|" @lambda0"||" @lambda1"||" @lambda2        "||" @lambda3 "| 
|           ||           ||                   ||            | 
'-----------''-----------''-------------------''------------' 
      |            |                 |              |
      V            V                 V              V
.-------------..-------------..------------------------------.
| Messgeräte  || vorwiegend  ||      Stromerzeugung          |
| Dachlüfter  || mechanische ||                              |
| Werbetafeln || Anwendungen || onshore/offshore/airborne    |
| Kleinanlagen|| Kleinanlagen||                              |
'-------------''-------------''------------------------------'
```

{{1}}
*****
Ordnen Sie die Ziffern im Schema oben den Abbildungen zu.

<!-- data-show-partial-solution -->
![](./fig/wi_quiz_typen_h.jpg "[[ 6 ]] H-Rotor bei Billerbeck. Foto: Julius Gau")
![](./fig/wi_quiz_typen_lee.jpg "[[ 5 ]] Offshore Prototyp 2B6, Eemshaven. Blattspitzengeschwindigkeit 131,9 m/s, Auslegungswindgeschwindigkeit 13 m/s.")
![](./fig/wi_quiz_typen_luv3.jpg "[[ 3 ]] Nordex N131, Temming, Altenberge.")
![](./fig/wi_quiz_typen_muehle.jpg "[[ 2 ]] Hollicher Mühle, Burgstenfurt.")
![](./fig/wi_quiz_typen_savonius.jpg "[[ 1 ]] Kleinwindkraftanlage LS Helix 3.0, rechts ein Schalenkreuzanemometer. Foto: [LuvSide GmbH](https://www.luvside.de)")
![](./fig/wi_quiz_typen_western.jpg "[[ 2 ]] Westernrad Eigenbau, Kümper, Altenberge")
[[?]] Für eine Ziffer gibt es kein Beispiel, für eine andere zwei.
[[?]] Hollicher Mühle und Westernrad sind Beispiele für die Ziffer 2.
[[?]] Der Rotor mit den zwei Rotorblättern läuft hinter dem Turm. Das erkennt man an der Ausrichtung der runden Anströmkante der Rotorblätter.
*****

##### Nacelle

Können Sie die Beschriftungen im Schema raten? 

Azimutantrieb, Bremse, Direktantrieb, Generator, Getriebe, Getriebeanlage,  Kupplung, Maschinenträger, Nabe, Schleifringübertrager, Welle 

<!-- data-show-partial-solution -->
``` ascii


                                  " [[ Getriebeanlage ]] "

"                          ![](./fig/wi_windpowerplant_empty.png)                         "

                " [[  Kupplung  ]] " " [[  Getriebe  ]] " " [[  Welle  ]] " " [[  Nabe  ]] "
                             
                        *                    *                *                 * 
                        |                    |                |                 |
                        |                    |                |                 |
                        |                    |                |                 |
                        |                    |                |                 |
                        |                    |                |                 |
                        |                    |                |                 |
                        |                    |                |                 |
                        |                    |                |                 v
                        |                    v                v
                        v
                         
                           
                                 
                                 
                                ^
         ^                      |
         |                      |
         |                      |
         |                      |                        <-------.
         |                      |                                |
         |                      |                                |
         |                      |                                |
         |                      |                                |
         |                      |                                |
         *                      *                                *
" [[  Generator  ]] " " [[ Schleifringübertrager ]] " " [[  Azimutantrieb  ]] "


```

{{1}}
*****
Zum Vergleich noch das Schema einer direktangetriebenen (getriebelosen, gearless) Anlage.

![](./fig/wi_windpowerplant_gearless.png "Layout einer Anlae ohne Getriebe.")
*****

{{2}}
*****
Getriebe einer 5 MW Offshore-Anlage.

![](./fig/wi_winergy_5630kw.jpg "Winergy Getriebe, Antriebsseite: 12,5 Umdrehungen pro Minute, Abtriebsseite 1212 Umdrehungen pro Minute, Gewicht: 63 Tonnen, Ölfüllung: 850 Liter.")
![](./fig/wi_schleifringuebertrager_bard.jpg "Schleifringübertrager am Getriebe einer Offshore-Anlage.")
*****

##### Rotorblatt

Rotorblätter werden aus verschiedenen Materialien (z. B. Stahl, Aluminium, Kunststoffschäume, Holz, Glas- und Kohlefasern, Epoxidharz, PE-Folien) hergestellt.

![](./fig/wi_rotorblatt_aufbau.png "Prinzipieller Aufbau eines Rotorblattes.")
![](./fig/wi_e115_rotorblattansatz.jpg "Rotorblattansatz einer Enercon E115.")
![](./fig/wi_e115_blattanschluss.jpg "Blattanschluss-Bolzen einer Enercon E115")
![](./fig/wi_e115_blatt_aussen.jpg "Außenblatt eines geteilten Rotorblatts einer Enercon E115.")
![](./fig/wi_e115_blattfuge_unten.jpg "Blattverbindung einer Enercon E115, Innenblatt.")
![](./fig/wi_e115_blattfuge_aussen.jpg "Blattverbindung einer Enercon E115, Außenblatt.")
![](./fig/wi_e115_serrations.jpg "Trailing Edge Serrations einer Enercon E115.")
![](./fig/wi_schraegrollenblattlager.jpg "Rotorblattlager mit Schrägrollenlagerung.")
![](./fig/wi_kugelblattlager.jpg "Rotorblattlager mit Kugellager. Innen- und Außenschale haben in diesem Fall keine Trennfuge. Die Kugeln werden über einen verschließbaren Kanal in das Lager geschoben. (Mit Dank an Frau May, die sich auf der Exkursion Energietechnik 2022 freundlicherweise als Größenmaßstab zur Verfügung stellte.)")

{{1}}
Um eine Rotorblattschale in einem faserverstärkten Verbundsystem zu fertigen, legt man eine Form mit Vakuumfolie aus. Darauf werden die Glasfasermatten, Holz und Schaum, wieder Glasfasermatten und zum Schluss eine weitere Vakuumfolie aufgelegt. In die Glasfaserschichten ragen Röhrchen, über die später das Harz eindringen kann. Zuvor werden die beiden Vakuumfolien miteinander verklebt und der **Zwischenraum evakuiert**. Nun werden die Harzventile geöffnet und die fest aufeinandergepressten Glasfaserschichten **mit Harz getränkt**. Rotorblätter können am Stück oder auch **geteilt in Innen- und Außenblatt** hergestellt werden. Blattmodifikationen wie **Trailing Edge Serrations** reduzieren Schallemissionen. **Vortex Generatoren** erhöhen den Auftrieb und erlauben die Reduktion der Blatttiefe, dabei erhöht sich allerdings der Profilwiderstand.

##### Auslegung

Das Verhältnis von Rotorleistung zu Generatorleistung muss im **aktuellen Marktumfeld** sorgfältig gewählt werden. Werden Anlagen ausschließlich an der Strombörse finanziert, kann es sich lohnen, einen im Verhältnis zum Rotor kleine Triebstrangleistung zu wählen. Ein aktuelles Beispiel ist die Anlage »maxcap« des Entwicklers windwise aus Münster mit einem

- Rotordurchmesser von 141 m und
- einer Nennleistung von 2,3 MW.

Branchenüblich ist bei diesem Rotordurchmesser etwas die doppelte, elektrische Leistung.

![](./fig/wi_windwise_maxcap.jpg "Windwise Prototyp mit reduzierter Triebstrangleistung. Bild: windwise GmbH https://www.windwise.eu") 

##### Türme

Grundsätzlich eignen sich verschiedene Materialien:

- freitragende Stahlrohrtürme

- abgespannte Stahlrohrtürme

- Gittertürme

- Betontürme

  + Fertigteile

  + Ortbeton

  + vergossene Fertigteile

- Holztürme

{{1}}
*****
Türme aus Betonfertigteilen mit freitragendem Stahlrohraufsatz **(Hybrindtürme)** sind sind zur Zeit die favorisierte Bauart an Land. Die Betonteile werden mit Harz verklebt oder trocken aufeinandergestapelt. Durch Leerrohre oder entlang der Innenwand verlaufen Stahlseile, welche in einem **Spannkeller** geführt und vorgespannt werden.

![](./fig/wi_spannkeller.jpg "Leerrohre für die Spannseile eines Betonturms.")
![](./fig/wi_tower_elements.jpg "Betonturmelemente.")
![](./fig/wi_e115_betonturm.jpg "Turm aus verspannten Betonfertigteilen für eine Enercon E115.")
![](./fig/wi_e115_stahlturmspitze.jpg "Turmspitze aus Stahl einer Enercon E115.")
![](./fig/wi_gittermast.jpg "Gittermast in Veltrup, Emsdetten.")
*****

{{2}}
*****
Bei Offshore-Anlagen liegt die aufwändigere Gründung auf der Hand. Gründungsvarianten, von links nach rechts: 

- Tension Leg Platform mit Saugeimer (suction bucket) Verankerung,
- Schwimmende Strukturen (floating moored platforms), 
- Tripod, 
- Jacket, 
- Tripile, 
- Schwergewichtsgründung (gravity foundation) und 
- Monopile.

![](./fig/wi_offshore_foundations.png "Gründungsvarianten für Offshore Windkraftanlagen.")
![](./fig/wi_transition_piece.jpg "Tripile Transition Piece, BARD Offshore 1")
*****

##### Ertragsermittlung

###### Windgeschwindigkeitsverteilung

Die mittlere Windgeschwindigkeit allein reicht zur Abschätzung des zu erwartenden Ertrags nicht aus. Wichtig ist auch die **Häufigkeit**, mit der verschiedene Windgeschwindigkeiten auftreten. 

{{1}}
*****
Ein häufig genutztes Modell, um gemessene Windgeschwindigkeitsverteilungen durch eine Funktion anzunähern, ist die **Weibull-Verteilung**. Im Europäischen Windatlas können Weibull-Parameter nachgeschlagen werden.

$$ \Theta(v_w) = \frac{k}{v_m} \cdot \left(\frac{v}{v_m}\right)^{k-1} \cdot e^{-(v/v_m)^k}$$

mit:

- $v_w$ Windgeschwindigkeit
- $k$ Formfaktor (bei $k=2$: Rayleigh-Verteilung)
- $v_m$ mittlere Windgeschwindigkeit
*****

{{2}}
*****
Untersuchen Sie den Einfluss der mittleren Windgeschwindigkeit und des Formparameters auf die Verteilung.

$v_m =$ <script input="number" value="6.0"  output="v_m">@input</script>,
$k =$ <script input="number" value="2.0"  output="k">@input</script>,

<script modify="false" run-once style="display: inline-block; width: 100%">
"LIASCRIPT: ### $$ \\Theta(v_w) = \\frac{ @input(`k`) }{ @input(`v_m`) } \\cdot \\left( \\frac{ v }{ @input(`v_m`) } \\right)^{ @input(`k`) - 1 } \\cdot e^{ -( v / @input(`v_m`) )^{ @input(`k`) }}$$"
</script>

<script run-once style="display: inline-block; width: 100%">
function func(v) {
    return @input(`k`) / @input(`v_m`) * Math.pow( (v / @input(`v_m`) ), ( @input(`k`) - 1 )) * Math.exp( -1 * Math.pow(( v / @input(`v_m`)), @input(`k`)));
}

function generateData() {
    let data = [];
    for (let i = 0.0; i <= 18.0; i += 0.01) {
        data.push([i, func(i)]);
    }
    return data;
}

let option = {
    animation: false,
    grid: { top: 40, left: 50, right: 40, bottom: 50 },
    xAxis: {
        name: 'v',
        minorTick: {
            show: true
        },
        splitLine: {
            lineStyle: {
                color: '#999'
            }
        },
        minorSplitLine: {
            show: true,
            lineStyle: {
                color: '#ddd'
            }
        }
    },
    yAxis: {
        name: 'Häufigkeit', min: 0, max: 0.2,
        minorTick: {
            show: true
        },
        splitLine: {
            lineStyle: {
                color: '#999'
            }
        },
        minorSplitLine: {
            show: true,
            lineStyle: {
                color: '#ddd'
            }
        }
    },
    dataZoom: [{
        show: true,
        type: 'inside',
        filterMode: 'none',
        xAxisIndex: [0],
        startValue: -20,
        endValue: 20
    }, {
        show: true,
        type: 'inside',
        filterMode: 'none',
        yAxisIndex: [0],
        startValue: -20,
        endValue: 20
    }],
    series: [
        {
            type: 'line',
            showSymbol: false,
            clip: true,
            data: generateData()
        }
    ]
}
"HTML: <lia-chart option='" + JSON.stringify(option) + "'></lia-chart>"
</script>
*****

{{3}}
*****
Wie, denken Sie, verändert sich der Formparameter der Windgeschwindigkeitsverteilung in größerer Höhe?

[[x]] er steigt
[[ ]] er sinkt
*****

###### Vertikales Windprofil

Wie für alle festen Strömungsbegrenzungen gilt auch auch für die Grenzfläche zwischen Atmosphäre und Erdoberfläche die **Haftbedingung**. Das Strömungsprofil nimmt demnach von oben nach unten ab, bis auf Null unmittelbar auf der Erdoberfläche. Deshalb muss die mittlere Windgeschwindigkeit auf die projektierte Nabenhöhe umgerechnet werden. Dazu muss eine Annahme über das mittlere **Geschwindigkeitsprofil** oberhalb der Erdoberfläche getroffen werden. Diese hängt von zahlreichen Parametern wie Lufttemperatur und -feuchtigkeit, im statistischen Mittel allerdings hauptsächlich von der Rauheit der Oberfläche ab. Diese wird mit der Rauheitslänge, $z_0$, ausgedrückt. Ein einfacher Ansatz zur Berechnung des vertikalen Geschwindigkeitsprofils, ist das logarithmische Windprofil.

{{1}}
*****
$$ v(z) = v_r \cdot \frac{ln\left( \frac{z}{z_0} \right)}{ln\left( \frac{z_r}{z_0} \right)} $$

mit:

- $z_0$ Rauheitslänge
- $v_r$ Referenzgeschwindigkeit
- $z_r$ Referenzhöhe
*****

{{2}}
![](./fig/wi_rauheitslaenge1989.png "Rauheitslänge, Oberflächenbeschreibung und Rauhheitsklasse wie im European Wind Atlas von 1989 angegeben.")

{{3}}
*****
Untersuchen Sie den Einfluss der Rauheitslänge auf das vertikale Windprofil.

$z_0 =$ <script input="number" value="0.02"  output="z_0">@input</script>,
$v_r =$ <script input="number" value="6.0"  output="v_r">@input</script>,
$z_r =$ <script input="number" value="80.0"  output="z_r">@input</script>,

<script modify="false" run-once style="display: inline-block; width: 100%">
"LIASCRIPT: ### $$ v(z) = @input(`v_r`) \\cdot \\frac{\\mathrm{ln}\\left( \\frac{z}{ @input(`z_0`) } \\right)}{\\mathrm{ln}\\left( \\frac{ @input(`z_r`) }{ @input(`z_0`) } \\right)} $$"
</script>

<script run-once style="display: inline-block; width: 100%">
function func(z) {
    return @input(`v_r`) * Math.log( z / @input(`z_0`) ) / Math.log( @input(`z_r`) / @input(`z_0`) );
}

function generateData() {
    let data = [];
    for (let i = 0.0; i <= 140.0; i += 0.2) {
        data.push([i, func(i)]);
    }
    return data;
}

let option = {
    animation: false,
    grid: { top: 40, left: 50, right: 50, bottom: 50 },
    xAxis: {
        name: 'z (m)', min: 0, max: 140,
        minorTick: {
            show: true
        },
        splitLine: {
            lineStyle: {
                color: '#999'
            }
        }, 
        minorSplitLine: {
            show: true,
            lineStyle: {
                color: '#ddd'
            }
        }
    },
    yAxis: {
        name: 'v (m/s)', min: 0, max: 8,
        minorTick: {
            show: true
        },
        splitLine: {
            lineStyle: {
                color: '#999'
            }
        },
        minorSplitLine: {
            show: true,
            lineStyle: {
                color: '#ddd'
            }
        }
    },
    dataZoom: [{
        show: true,
        type: 'inside',
        filterMode: 'none',
        xAxisIndex: [0],
        startValue: -20,
        endValue: 20
    }, {
        show: true,
        type: 'inside',
        filterMode: 'none',
        yAxisIndex: [0],
        startValue: -20,
        endValue: 20
    }],
    series: [
        {
            type: 'line',
            showSymbol: false,
            clip: true,
            data: generateData()
        }
    ]
}
"HTML: <lia-chart option='" + JSON.stringify(option) + "'></lia-chart>"
</script>
*****

{{4}}
*****
Bei gleicher Referenzwindgeschwindigkeit auf einer Höhe von 80 m. Wie verändert sich die Windgeschwindigkeit auf einer Höhe von 120 m, wenn die Rauheitslänge steigt?

[[ ]] sie sinkt
[[x]] sie steigt

Wie verändert sich die Windgeschwindigkeit in diesem Fall auf Höhen unterhalb der Referenzhöhe?

[[x]] sie sinkt
[[ ]] sie steigt
*****

###### Leistungskurve und Ertragsberechnung

Führen Sie das Script unten aus, um eine typische Leistungskurve und eine Windgeschwindigkeitsverteilung zu plotten.

``` python @PyScript.repl
from math import exp
from math import log
import matplotlib.pyplot as plt

# variables
v_m = 6     # mean wind speed in m/s
z = 0.1     # roughness length
k = 2       # pdf exponent
h_ref = 80  # reference height in m
h = 120     # hub height in m
p = []      # power in kW
v = []      # wind speed in m/s
n = []      # wind speed distribution im h
w = 0       # work in kWh

# power and wind speed (kW, m/s)
v = [i+1 for i in range(25)]
p = [0.3400,0.8121,35.04,136.8,319.1,626.2,1042,1524,2101,2541,2913, \
     3000,3000,3000,3000,3000,3000,3000,3000,3000,3000,3000,3000,3000,3000]

# v_m at h_ref (m/s)
if h != h_ref:
    v_m = v_m * log(h/z) / log(h_ref/z)

# pdf (hours)
for i in v:
    n.append( int(round(k/v_m * (i/v_m)**(k-1) * exp(-(i/v_m)**k) * 8760, 0)) )

# work (kWh)
for i in range( len(p) ):
    w = w + p[i] * n[i]

# plot
fig, ax = plt.subplots()
ax.bar(v, p, fill=False,
        edgecolor='grey',
        align='center')
ax.bar(v, n, fill=False,
        align='center')
# axis label
ax.set_xlabel(r'$v_1 \ \mathrm{\left(\frac{m}{s}\right)}$')
ax.set_ylabel(r'$P \ \mathrm{(kW)}$, $\Theta \ \mathrm{(h)}$')
# data label
for t in zip(v,p,n):
    ax.text(t[0], t[1], str(int(t[1])),
             rotation=90,
             horizontalalignment='right',
             verticalalignment='top')
    ax.text(t[0], t[2], str(t[2]),
             rotation=90,
             horizontalalignment='left',
             verticalalignment='bottom')
fig
```

{{1}}
*****
Sie können jetzt den **Ertrag** mit dem Taschenrechner berechnen, indem Sie alle Leistungswerte mit den Stunden der Windgeschwindigkeitsverteilung multiplizieren und summieren.

Natürlich wird der Ertrag oben im Script schon berechnet. In **welcher Variablen** wird der Ertrag gespeichert? Ersetzen Sie die »0« durch die Variable, und geben Sie das Ergebnis aus.

``` python @PyScript.repl
ertrag = 0 # Ersetzen Sie die Null durch die korrekte Variable.
print( 'Ertrag: {:.2f} GWh'.format(ertrag/1E6) )
```
*****

#### Wasserkraft

Weltweit ist die Wasserkraft die **bedeutendste** Technologie zur Stromerzeugung. Etwa **ein Sechstel** der weltweit erzeugten elektrischen Energie **stammt aus Wasserkraftwerken**. 

{{1}}
In Deutschland liegt ihr Anteil unter 2 %. Dennoch gibt es kaum einen Energieversorger, der nicht auch ein kleines oder auch mehrere mittelgroße Wasserkraftwerke im Portfolio haben. Hier ist besonders die **Instandhaltung und Modernisierung**, besonders die Automatisierung interessant. Zudem gibt es für Ingenieurinnen und Ingenieure interessante Aufgaben im Bereich der Verbesserung der **ökologischen Durchgängigkeit**. 

{{2}}
Auch **große Wasserkraftmaschinen** mit Maschinenleistungen von bis zu etwa 300 MW trifft man in Deutschland an. Hier handelt es sich aber nicht um regenerative Kraftwerke, sondern um Pumpspeicherkraftwerke – wichtige Regelorgane im Stromnetz.

##### Überblick

Einen ersten Eindruck der regenerativen Wasserkraft in Deutschland erhält man in der folgenden, interaktiven Karte:

??[](https://pv238554.fh-muenster.io/energiewirtschaft/Wasserkraft-in-DE.html "Lage der Wasserkraftwerke in DE")

Das nördlichste Wasserkraftwerk auf der Karte liegt in [[ Bremen ]]. Es hat eine Leistung von knapp [[ 10 ]] (Ganzzahl) Megawatt und wurde im Jahr [[ 2011 ]] in Betrieb genommen.

Das größte Kraftwerk in der Eifel ist das im Jugendstil erbaute Kraftwerk [[ Heimbach ]] aus dem Jahr [[ 1905 ]]. Es wird über einen Druckstollen durch den Kermeter (bewaldeter Höhenzug südöstlich des Rursees) mit Wasser aus dem [[ Urftsee ]] versorgt.

Das größte regenerative Wasserkraftwerk Deutschlands liegt am [[ Rhein ]] bei [[ Iffezheim ]] und hat eine Leistung von [[ 148 ]] MW.

Daneben reihen sich an sechs Flüssen Ketten größerer Wasserkraftwerke aneinander. Diese sind, linksrheinisch die [[ Mosel ]], die südlichen Seitenflüsse der Donau, von West nach Ost der [[ Lech ]], die [[ Isar ]] und der [[ Inn ]] sowie der [[ Rhein ]] oberhalb von Basel und die [[ Donau ]] bei Ingolstadt.

##### Einführung – am Beispiel Itaipu

Zwölf der [zwanzig größten Kraftwerkskomplexe der Welt](https://en.wikipedia.org/wiki/List_of_largest_power_stations) sind Wasserkraftwerke. Das Kraftwerk Itaipu im Río Paraná erzeugt mit mehr als 80 TWh jährlich mehr Strom als jeder andere Kraftwerksstandort weltweit. Zum Vergleich: Das entspricht fast einem Fünftel des Stromkonsums Deutschlands.

![](./fig/wa_itaipu_dam.jpg "Kraftwerk Itaipu am Río Paraná auf der Grenze zwischen Brasilien und Paraguay. Foto: http://www.itaipu.gov.py")
![](./fig/wa_itaipu_section.png "Vertikalschnitt durch das Itaipu-Krafthaus. Quelle: http://www.itaipu.gov.py")

{{1}}
*****
Technische Daten der Turbinen im Kraftwerk Itaipu[^1]. 

| Anzahl                    | 20              |
| Typ                       | Francis         |
| Nennleistung              | 715 MW          |
| Drehzahl (50/60 Hz)       | 90,9/92,3 U/min |
| Nettonennfallhöhe         | 118,4 m         |
| Nenndurchfluss            | 645 m³/s        |
| Gewicht                   | 3360 t/Einheit  |
| Schwerstes Teil (Laufrad) | 296 t           |
*****

[^1]: http://www.itaipu.gov.py

##### Systematik

Wasserkraftwerke können hinsichtlich einer **Vielzahl von Kriterien** unterschieden werden. 

![](./fig/wa_systematik.png "Einteilungsmöglichkeiten von Wasserkraftwerken.")

{{1}}
*****
Hinsichtlich des Speichervermögens unterscheidet man Speicherkraftwerke und Laufwasserkraftwerke. Speicherkraftwerke verfügen über ein Reservoir, das große Wasserspiegelschwankungen zulässt. Die Stauhaltungen von Laufwasserkraftwerken erlauben nur geringe Pegelschwankungen, so
dass anfallendes Wasser mehr oder weniger direkt abgearbeitet werden muss.

Bei einer Unterscheidung nach der Primärenergieform dominieren die Gefällekraftwerke. Freistromkraftwerke, wie zum Beispiel Schiffsmühlen, gibt es nur mit sehr kleinen Leistungen von wenigen kW. Gezeitenkraftwerke wurden bisher nur wenige errichtet. Mit dem Tidehub arbeitende Anlagen, wie zum Beispiel in St. Malo, sind ein erheblicher Eingriff in empfindliche Mündungs- und Wattgebiete. Freistromanalgen sind technisch und wirtschaftlich anspruchsvoll und befinden sich in der Entwicklung. Wellen- und Osmosekraftwerke wurden bisher nur als Prototypanlagen gebaut. 

Hinsichtlich der Hydraulik dominieren die Schnellläufer-Maschinen, wie Francis- und Kaplan-Turbinen. Unter den Widerstandsläufern dominieren die Pelton-Turbinen bei sehr großen Fallhöhen jenseits der 800 m und Wasserräder in der Kleinwasserkraft.

Die Unterscheidung nach Größe ist uneinheitlich. Das EEG 2009 unterschied zum Beispiel Anlagen unter und ab 5 MW. Das EEG 2012 unterscheidet bis 50 MW acht verschiedene Leistungsklassen. In vielen internationalen Statistiken ist die Unterscheidung in Zehnerpotenzen üblich.

Strömungsmechanisch unterscheidet man, ob die Maschinen vollständig eingetaucht (Überdruckmaschinen) oder mit einer offenen Wasseroberfläche arbeiten (Gleichdruckmaschinen).

Eine Vielzahl von Unterscheidungsmöglichkeiten bieten der wasserwirtschaftliche oder der energiewirtschaftliche Zweck der Anlage. Ebenso die Anordnung einer Anlage im Fluss.

Eine ebenfalls nicht genormte, aber häufig anzutreffende Unterscheidung betrifft die Fallhöhe der Kraftwerke. Unter 15 m spricht man von Niederdruckanlagen, zwischen etwa 15 und 50 m von Mitteldruckanlagen und darüber von Hochdruckanlagen.
*****

##### Turbinentypen

In der Wasserkraft werden Fallhöhen von wenigen Metern bis zu über 1000 m und Volumenströme von einigen Litern pro Sekunde bis zu mehreren hundert Kubikmetern pro Sekunde in **verschiedensten Kombinationen** genutzt. Dafür wurde eine Vielzahl von Maschinentypen entwickelt. 

![](./fig/wa_giesecke_einsatzbereiche_hydr_masch.png "Einsatzbereiche hydraulischer Maschinen nach Andritz[^andritz] aus Giesecke et al.[^giesecke].")
![](./fig/wa_mannheim_klaerwerk.jpg "Mittelschlächtiges Wasserrad der Stadtentwässerung Mannheim aus dem Jahr 2012 im Klärwerks-Ablauf zum Rhein. Die Jahresstromerzeugung beträgt etwa 60 MWh. Foto: Stadtentwässerung Mannheim")
![](./fig/wa_laufrad_mosel.jpg "Laufrad der Kaplan-Rohrturbine eines Laufwasserkraftwerks der Mosel, Ansicht vom Unterwasser. Die Maschine verarbeitet bis zu 100 m³ Wasser pro Sekunde.")
![](./fig/wa_dive_kran.jpg "Lieferung einer Propellermaschine für das Dotierkraftwerk am Laufwasserkraftwerk Koblenz.")
![](./fig/wa_via11_schaufel.jpg "Laufradschaufel des Pumpturbinenrades der Maschine 11 des Pumpspeicherkraftwerks Vianden bei der Vorbereitung einer Farbeindringprüfung.")
![](./fig/wa_peltonlaufrad.jpg "Ein gefrästes Pelton-Laufrad bei Stellba-Hydro.")
![](./fig/wa_vlh_montage.jpg "Montage einer VLH Turbine. Foto: http://www.stellba-hydro.de")

[^andritz]: Sulzer Hydro, Ravensburg: Einsatzbereiche von Sulzer Hydro Wasserturbinen, 1998.
[^giesecke]: Giesecke, J., Mosonyi, E., & Heimerl, S. (2009). Wasserkraftanlagen: Planung, Bau und Betrieb. Springer, 5. Auflage


##### Komponenten

Von der Wasserhaltung bis zum Unterwasser bestehen Wasserkraftanlagen im Allgemeinen aus den folgenden Komponenten: 

{{1}}
*****
- Wasserhaltung

  + Sperrbauwerke
  + Hochwasserentlastungen
  + Grundablässe
*****

{{2}}
*****
- Wasserführung

  + Wasserfassungen
  + Geschiebeabweisung und Rechenanlagen
  + Freispiegelleitungen und offene Gerinne
  + Druckrohrleitungen, -stollen, und -schächte
  + Wasserschlösser
  + Verschlussorgane
*****

{{3}}
*****
- Krafthaus

  + hydraulische Maschinen
  + elektrotechnische Ausrüstung
  + Leit- und Fernwirktechnik
*****

{{4}}
![](./fig/wa_hochwasserentlastung_urfttalsperre.jpg "Urfttalsperre, Luftseite zur Stauwurzel des Rursees, im Hintergrund treppenförmig die Hochwasserentlastung.")
![](./fig/wa_vianden_unterwasserbauwerk.png "Bau des Ein- und Auslaufbauwerks im Unterbecken für die elfte Maschine im Kraftwerk Vianden. Von oben links nach unten rechts: Eintiefung des Unterbeckens. Bau des Kastenfangedamms (Baugrubenumschließung). Ansicht der betonierten vier Rechenfelder. Betonierung der Aufteilung von zwei auf vier Züge. Fotos: SEO")
![](./fig/wa_limberg_klappe.jpg "Zur Erhöhung der Sicherheit wurden zwei Klappen hintereinander eingebaut, die mit Gewichten geschlossen werden können. Lieferant war der slowenische Schwermaschinenbauer Litostroy Power.")
![](./fig/wa_herdecke_kugelschieber.jpg "Kugelschieber im Pumpspeicherkraftwerk Herdecke")

##### Generatoren

Wegen der geringen Drehzahlen handelt es sich in der Wasserkraft meist um vielpolige Schenkelpolmaschinen.

![](./fig/wa_stator_via10.jpg "Stator des 200 MW Generators der Maschine 10 in Vianden.")
![](/fig/wa_polo_hammerkoepfe_via10.jpg "Hammerköpfe zur Befestigung von Generatorpolen der Maschine 10 in Vianden.")

#### Volatilität und Systemintegration

Eine Herausforderung bei der Stromerzeugung aus Wind und PV ist ihre **Volatilität**: Die Einspeisung schwankt mit Wetter, Tages- und Jahreszeit. Die **Residuallast** – die Differenz zwischen der gesamten Last und der Einspeisung aus erneuerbaren Quellen – muss durch steuerbare Leistung, Speicher, Lastmanagement oder Im-/Exporte gedeckt werden.

{{1}}
In Kalifornien wurde dieses Phänomen als **[Duck Curve](https://en.wikipedia.org/wiki/Duck_curve)** bekannt: Die Netto-Residuallast fällt um die Mittagszeit stark ab (hohe PV-Einspeisung), um am Abend steil anzusteigen (PV-Einspeisung fällt weg, Last bleibt hoch). Diese Herausforderung ist einer der Hauptgründe für den Bedarf an Speichern und **intelligenter Steuerung**.

{{2}}
Tendenziell führt der Ausbau regenerativer Stromerzeugung tendenziell zu höheren **Residuallasttransienten**.
![](./fig/schill2014_loadgradients.png "Stündliche Residuallasttransienten. [^schill2014]")

[^schill2014]: Schill, Wolf-Peter. "Residual load, renewable surplus generation and storage requirements in Germany." Energy Policy 73 (2014): 65-79.

### 2.3 Drehstromnetz und Netzebenen

#### Grundprinzip Drehstrom

Das europäische Verbundnetz arbeitet mit **Dreiphasen-Wechselstrom** (*Drehstrom*) bei einer Frequenz von 50 Hz. 

- Drehstrom besteht aus **drei Wechselspannungen**, die zeitlich um **jeweils 120°** (ein Drittel einer Periode) gegeneinander versetzt sind.

- Die drei Phasen ergänzen sich zu einer **gleichmäßigen Leistungsübertragung**.

- Drei symmetrische Phasen erzeugen in elektrischen Maschinen ein **rotierendes Magnetfeld**, das Motoren direkt antreiben und in Synchrongeneratoren direkt erzeugt werden kann.

- Die Verkettungsspannung (zwischen zwei Phasen) beträgt im Niederspannungsnetz 400 V, die Strangspannung (Phase gegen Neutralleiter) 230 V. Der Faktor zwischen beiden ist $\sqrt{3} \approx 1{,}732$.

#### Netzebenen

Die Übertragung von Strom verursacht Übertragungsverluste $\Delta P$. Im einfachsten Fall

$$ 
  \Delta P = \Delta U \cdot I
$$

mit dem Spannungsfall $\Delta U$ entlang der Leitung.

{{1}}
*****
Mit dem Ohmschen-Gesetz $\Delta U = R \cdot I$ folgt daraus:

$$ 
  \Delta P = R \cdot I^2
$$

Die Verluste in diesem einfachen Modell sind proportional **zum Quadrat des Stroms**. Höhere Spannungen ermöglichen also die deutlich **verlustärmere** Übertragung großer Leistungen über weite Strecken.

Hohe Spannungen sind allerdings **schwer zu schalten und zu isolieren** weshalb sie nicht überall praktikabel sind.
*****

{{2}}
*****
Das deutsche Stromnetz ist daher hierarchisch in **Spannungsebenen** gegliedert. 
``` ascii Netzebenen des deutschen Stromnetzes.
                                                                    
       +-------------------------------------------------------+         
       |  Höchstspannung (HöS): 380/220 kV                     |         
       |  Übertragungsnetz (TSO)                               |         
       |  Großkraftwerke, Offshore-Wind, Kuppelstellen         |         
       +-------------------------------------------------------+         
                               |                                         
                         Umspannwerk                                     
                               |                                         
       +-------------------------------------------------------+         
       |  Hochspannung (HS): 110 kV                            |         
       |  Regionale Verteilung, große Windparks                |         
       |  Großindustrie                                        |         
       +-------------------------------------------------------+         
                               |                                         
                         Umspannwerk                                     
                               |                                         
       +-------------------------------------------------------+         
       |  Mittelspannung (MS): 10-30 kV                        |         
       |  Stadtwerke, mittelgroße PV-Parks, Gewerbe            |         
       +-------------------------------------------------------+         
                               |                                         
                         Trafostation                                    
                               |                                         
       +-------------------------------------------------------+         
       |  Niederspannung (NS): 400/230 V                       |         
       |  Haushalte, Kleingewerbe, PV-Dachanlagen              |         
       +-------------------------------------------------------+         
```
*****

{{3}}
- Die vier Netzebenen umfassen insgesamt ca. 1,8 Millionen Kilometer Leitungslänge in Deutschland. 
- Die Übertragungsnetze (380/220 kV) werden von vier **Übertragungsnetzbetreibern** (*Transmission System Operators*, *TSO*) betrieben: 50Hertz, Amprion, TenneT und TransnetBW. 
- Die Verteilnetze werden von über 800 **Verteilnetzbetreibern** (*Distribution System Operators*, *DSO*) betrieben, darunter große Regionalversorger und kommunale Stadtwerke.

{{4}}
![](./fig/vde_netz.png "Interaktive Karte des Höchstspannungsnetzes des VDE [^vde_netz].")

[^vde_netz]: [Karte des Übertragungsnetzes in Deutschland](https://www.vde.com/de/fnn/dokumente/karte-deutsches-hoechstspannungsnetz)

#### Netzengpässe und Redispatch

{{1}}
![](./fig/netzengpaesse_karte.png "Netzengpässe nach [^bnetza_nep]")
Da das Netz nicht unbegrenzt Leistung transportieren kann, treten **Netzengpässe** auf – insbesondere auf den großen Nord-Süd-Trassen, die Windstrom aus Norddeutschland in die Verbrauchszentren im Süden transportieren.

{{2}}
![](./fig/bnetza_redispatch.png "Reduzierte oder erhöhte Einspeisung in 2022 in GWh.")
Wenn eine Leitung an ihre thermische Belastungsgrenze stößt (häufig etwa 90 °C), muss der Übertragungsnetzbetreiber **Redispatch** anordnen: Kraftwerke nördlich des Engpasses werden heruntergefahren, Kraftwerke südlich hochgefahren. Die Kosten für Redispatch betrugen in Deutschland 2022 3.1 Milliarden Euro[^bnetza_nep].

[^bnetza_nep]: [https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/Versorgungssicherheit/Netzengpassmanagement/start.html](https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/Versorgungssicherheit/Netzengpassmanagement/start.html)

#### Blindleistung

Der Momentanwert der übertragenen Leistung im Drehstromnetz ist das Produkt aus Strom und Spannung.

- Sind Strom und Spannung in Phase, ist die übertragene Leistung immer positiv.
- Sind Strom und Spannung *nicht* in Phase, entsteht **Blindleistung**.
- Damit noch die gleiche **Wirkleistung** übertragen werden kann, nehmen die Ströme zu.

Verändern Sie im Modell den Phasenwinkel, um sich vom Konzept der Blindleistung zu überzeugen.

$\varphi$ (Phasenverschiebung, in Grad) =
<script input="number" value="0"  output="phi">@input</script>

<script modify="false" run-once style="display: inline-block; width: 100%">
"LIASCRIPT: ### Spannung, Strom und Leistung bei Phasenverschiebung $$\\varphi = " + @input(`phi`) + "^\\circ$$"
</script>

<script run-once style="display: inline-block; width: 100%">

// --- feste Parameter ---
const f = 50;                // Frequenz in Hz
const T = 1.0 / f;           // Periodendauer
const omega = 2 * Math.PI * f;

const Urms = 230.0;          // Effektivwert Spannung [V]
const P_wirk = 2000.0;       // gewünschte Wirkleistung [W]

// --- Phasenverschiebung aus Eingabe (in Grad) ---
let phi_deg = @input(`phi`);
let phi = phi_deg * Math.PI / 180.0;  // in Radiant

// cos(phi) absichern, damit es nicht genau 0 wird
let cosphi = Math.cos(phi);
if (Math.abs(cosphi) < 0.01) {
    // Verhindert "explodierende" Ströme bei phi ~ 90°
    cosphi = (cosphi >= 0 ? 0.01 : -0.01);
}

// --- Amplituden berechnen ---
// Urms = 230 V fest
let Umax = Math.sqrt(2.0) * Urms;

// P_wirk = U_rms * I_rms * cos(phi)  =>  I_rms = P_wirk / (U_rms * cos(phi))
let Irms = P_wirk / (Urms * cosphi);
let Imax = Math.sqrt(2.0) * Irms;

// --- Funktionen für u(t), i(t) und p(t) ---
function u_of_t(t) {
    return Umax * Math.sin(omega * t);
}

function i_of_t(t) {
    return Imax * Math.sin(omega * t - phi);
}

function p_of_t(t) {
    return u_of_t(t) * i_of_t(t);
}

// --- Daten erzeugen ---
function generateData() {
    let data_u = [];
    let data_i = [];
    let data_p = [];

    let N = 400;                 // Anzahl Punkte über eine Periode
    let dt = T / N;
    let t;

    // Numerische Integration für Mittelwert der Leistung (Check)
    let integral_p = 0.0;

    for (let k = 0; k <= N; k++) {
        t = k * dt;
        let u = u_of_t(t);
        let i = i_of_t(t);
        let p = u * i;

        data_u.push([t * 1000.0, u]);    // Zeit in ms
        data_i.push([t * 1000.0, i]);
        data_p.push([t * 1000.0, p]);

        if (k > 0) {
            integral_p += p * dt;        // Rechteckregel
        }
    }

    let P_avg = integral_p / T;  // numerischer Mittelwert der Leistung

    return {
        u: data_u,
        i: data_i,
        p: data_p,
        P_avg: P_avg
    };
}

let data = generateData();

// --- Achsenskalierung variabel oder fix ---
//let maxU = Umax * 1.1;
let maxU = 335;
let maxI = Imax * 1.1;
// let maxP = Umax * Imax * 1.1;
let maxP = 5000;

// --- ECG-Option für 3 Kurven (u, i, p) ---
let option = {
    animation: false,
    grid: { top: 60, left: 60, right: 60, bottom: 60 },
    legend: {
        data: ['Spannung u(t) [V]', 'Strom i(t) [A]', 'Leistung p(t) [W]'],
        top: 10
    },
    title: {
        text: 'Wechselspannung, -strom und -leistung',
        left: 'center',
        top: 30,
        subtext: 'φ = ' + phi_deg.toFixed(1) + '°   |   P_wirk ≈ ' + data.P_avg.toFixed(1) + ' W | I_max = ' + maxI.toFixed(2) + ' A'
    },
    tooltip: {
        trigger: 'axis',
        axisPointer: {
            type: 'cross'
        },
        valueFormatter: function (value) {
            return value.toFixed(2);
        }
    },
    xAxis: {
        name: 'Zeit t [ms]',
        type: 'value',
        min: 0,
        max: T * 1000.0,
        minorTick: { show: true },
        splitLine: { lineStyle: { color: '#999' } },
        minorSplitLine: {
            show: true,
            lineStyle: { color: '#ddd' }
        }
    },
    yAxis: [
        {
            name: 'Spannung [V] / Strom [A]',
            type: 'value',
            min: -Math.max(maxU, maxI),
            max:  Math.max(maxU, maxI),
            position: 'left',
            minorTick: { show: true },
            splitLine: { lineStyle: { color: '#999' } },
            minorSplitLine: {
                show: true,
                lineStyle: { color: '#ddd' }
            }
        },
        {
            name: 'Leistung [W]',
            type: 'value',
            min: -maxP,
            max:  maxP,
            position: 'right',
            minorTick: { show: true },
            splitLine: { show: false }
        }
    ],
    dataZoom: [{
        show: true,
        type: 'inside',
        filterMode: 'none',
        xAxisIndex: [0],
        startValue: 0,
        endValue: T * 1000.0
    }],
    series: [
        {
            name: 'Spannung u(t) [V]',
            type: 'line',
            yAxisIndex: 0,
            showSymbol: false,
            clip: true,
            lineStyle: { width: 2 },
            data: data.u
        },
        {
            name: 'Strom i(t) [A]',
            type: 'line',
            yAxisIndex: 0,
            showSymbol: false,
            clip: true,
            lineStyle: { width: 2 },
            data: data.i
        },
        {
            name: 'Leistung p(t) [W]',
            type: 'line',
            yAxisIndex: 1,
            showSymbol: false,
            clip: true,
            lineStyle: { width: 2 },
            data: data.p,
            areaStyle: {
                opacity: 0.15
            }
        }
    ]
}

"HTML: <lia-chart option='" + JSON.stringify(option) + "'></lia-chart>"
</script>

{{1}}
*****
**Ursachen für positive oder negative Phasenwinkel**

- **Kapazitive Lasten:** Erst muss Strom fließen, damit die Spannung steigen kann. Die Spannung läuft dem Strom nach.
- **Induktive Lasten:** Erst muss eine Spannung anliegen, bevor ein Strom fließen kann. Der Strom läuft der Spannung nach.
*****

{{2}}
*****
**Folgen:**

- Höhere Ströme verursachen **mehr Verluste** und eine **stärkere Aufheizung** der Leitung. Die übertragbare Kapazität sinkt.
- Ein höherer Strom führt bei konstantem Widerstand zu **höherem Spannungsabfall**.
*****

{{3}}
*****
**Verursacher:**

- Antriebe (Motoren) belegen das Netz mit indiuktiver Last.
- Die Leitungen selbst wirken wir Kapazitäten. In welcher Höhe, hängt von vielen Faktoren ab, wie Luftfeuchtigkeit, Leiterabstand, Verdrillung, Kompensationsmaßnahmen, …
- Wechselstromerdkabel haben eine vielfach höhere Kapazität und sind nur für kurze Strecken (Ortsumgehungen) üblich.
*****

{{4}}
*****
> **Exkurs: Drehstromgrundlagen**
>
> Für das Verständnis der folgenden Kursmodule ist er nicht zwingend erforderlich und kann übersprungen werden.
>
> **Zeigerdarstellung und Phasenbeziehungen**
>
> In der Wechselstromtechnik werden sinusförmige Größen als **rotierende Zeiger** in der komplexen Ebene dargestellt. Eine Wechselspannung $u(t) = \hat{U} \cdot \sin(\omega t + \varphi)$ wird durch den Zeiger $\underline{U} = U \cdot e^{j\varphi}$ repräsentiert, wobei $U = \hat{U}/\sqrt{2}$ der Effektivwert ist. Im Drehstromsystem bilden die drei Phasenspannungen ein symmetrisches Zeigersystem, bei dem die Zeiger jeweils um 120° versetzt sind.
>
> **Leistung im Drehstromsystem**
>
> Die elektrische Leistung im Wechselstromsystem setzt sich aus drei Komponenten zusammen:
>
> - **Wirkleistung** $P$ (in W): Die tatsächlich in Nutzarbeit oder Wärme umgesetzte Leistung. $P = U \cdot I \cdot \cos\varphi$ (einphasig) bzw. $P = \sqrt{3} \cdot U_{verk} \cdot I \cdot \cos\varphi$ (Drehstrom).
>
> - **Blindleistung** $Q$ (in var): Leistung, die zwischen Erzeuger und Verbraucher pendelt, ohne Arbeit zu verrichten. Sie entsteht durch Phasenverschiebung zwischen Strom und Spannung, verursacht durch induktive Lasten (Motoren, Transformatoren: Strom eilt der Spannung nach) oder kapazitive Lasten (Kondensatoren, Kabel: Strom eilt voraus). $Q = U \cdot I \cdot \sin\varphi$.
>
> - **Scheinleistung** $S$ (in VA): Die geometrische Summe aus Wirk- und Blindleistung. $S = \sqrt{P^2 + Q^2} = U \cdot I$.
>
> Das **Leistungsdreieck** fasst diese Beziehungen zusammen:
>
> ``` ascii "Leistungsdreieck im Drehstromnetz"
>                                                                     
>                      S (Scheinleistung, VA)                         
>                     /|                                              
>                    / |                                              
>                   /  |                                              
>                  /   |  Q (Blindleistung, var)                      
>                 /    |                                              
>                / φ   |                                              
>               +------+                                              
>            P (Wirkleistung, W)                                      
>                                                                     
>         cos φ = P / S  (Leistungsfaktor)                            
> ```
>
> Der **Leistungsfaktor** $\cos\varphi$ (auch *Power Factor*, *PF*) gibt an, welcher Anteil der Scheinleistung tatsächlich als Wirkleistung genutzt wird. Netzbetreiber fordern typischerweise $\cos\varphi > 0{,}9$, da Blindleistung die Leitungen belastet, ohne Nutzarbeit zu verrichten. Große Industriekunden müssen Blindleistung durch **Kompensationsanlagen** (Kondensatorbänke) ausgleichen – andernfalls drohen Strafzahlungen.
>
> **Problematik bei Erdkabeln**
>
> Erdkabel haben gegenüber Freileitungen eine wesentlich höhere **Kapazität pro Länge** (der Leiter ist von einer Isolierschicht umgeben, die wie ein Kondensator wirkt). Diese Kapazität erzeugt einen erheblichen **kapazitiven Ladestrom**, der die Übertragungskapazität für Wirkleistung reduziert. Bei Drehstrom-Erdkabeln auf Höchstspannungsebene (380 kV) wird der kapazitive Ladestrom so groß, dass bei Längen über ca. 60–80 km die gesamte Übertragungskapazität für Blindleistungskompensation aufgebraucht wird. Aus diesem Grund werden **Höchstspannungskabel** (sowohl Erdkabel als auch Seekabel) über große Distanzen bevorzugt als **HGÜ-Verbindungen** ausgeführt – Gleichstrom kennt keine kapazitiven Blindleistungsprobleme.
>
> Im Mittel- und Niederspannungsbereich hingegen werden Erdkabel standardmäßig eingesetzt (kurze Distanzen, geringere Spannungen). Hier ist der Spannungshaltungseffekt der Kabelkapazität sogar erwünscht, da Kabel in Schwachlastzeiten die Spannung stützen.
>
> **Phasenschieberbetrieb**
>
> Synchronmaschinen (z. B. große Generatoren in konventionellen Kraftwerken oder Pumpspeicherkraftwerken) können durch Anpassung ihrer **Erregung** gezielt Blindleistung aufnehmen oder abgeben, ohne dabei Wirkleistung zu erzeugen. Dieser Betriebsmodus wird als **Phasenschieberbetrieb** bezeichnet. Im Zuge der Energiewende und der Abschaltung großer konventioneller Kraftwerke gehen dem Netz Blindleistungsquellen verloren. Einige stillgelegte Kraftwerke werden daher als reine Phasenschieber weiterbetrieben – sie erzeugen keinen Strom, stabilisieren aber die Spannung im Netz.
>
> Moderne Wechselrichter von PV-Anlagen und Batteriespeichern können ebenfalls Blindleistung bereitstellen (*Q(U)*-Regelung) und so zur Spannungshaltung beitragen – ein zunehmend wichtiger Systembeitrag und eine potenzielle Funktion des Microgrid Controllers.
>
> Ein Motor hat eine Wirkleistungsaufnahme von 80 kW und einen Leistungsfaktor von cos φ = 0,8. Wie groß ist die Scheinleistung? (Antwort in kVA)
>
> [[ 100 ]]
> [[?]] S = P / cos φ = 80 kW / 0,8 = ?
*****

#### Hochspannungsgleichstromübertragung

Für den Transport großer Leistungen über weite Strecken und insbesondere als Seekabel bietet die **Hochspannungsgleichstromübertragung** (*HGÜ*, englisch *HVDC – High Voltage Direct Current*) Vorteile gegenüber der Drehstromübertragung:

- **Geringere Übertragungsverluste** auf langen Strecken (keine kapazitiven und induktiven Blindleistungsverluste).
- **Keine Stabilitätsprobleme** bei langen Leitungen (kein Synchronisationsproblem).
- **Seekabel realisierbar:** Drehstrom-Seekabel haben aufgrund hoher kapazitiver Ladeströme eine praktische Längengrenze von ca. 60–80 km; für HGÜ besteht diese Begrenzung nicht.

{{1}}
*****
Die Umwandlung zwischen Dreh- und Gleichstrom erfolgt in **Konverterstationen** an beiden Enden der HGÜ-Strecke. 

- Aktuelle Konverter basieren auf der *VSC*-Technologie (*Voltage Source Converter*) mit IGBTs (*Insulated Gate Bipolar Transistors*) und können Wirk- und Blindleistung unabhängig regeln. 
- Ältere Thyristor-basierte Konverter (*LCC*, *Line Commutated Converter*) benötigen ein stabiles Wechselspannungsnetz an beiden Enden.
*****

{{2}}
In Deutschland werden derzeit mehrere große HGÜ-Trassen gebaut (z. B. SuedLink, SuedOstLink), um Windstrom aus dem Norden zu den Lastzentren im Süden zu transportieren. International sind HGÜ-Verbindungen für die Anbindung von Offshore-Windparks (z. B. NordLink zwischen Norwegen und Deutschland) und für interkontinentale Verbindungen etabliert.

{{3}}
*****
**Schalten von Gleichstromstrecken:**

Ein technisches Problem der HGÜ ist das **Schalten unter Last**: 

- Gleichstrom hat **keinen natürlichen Nulldurchgang** wie Wechselstrom, was das Löschen von Lichtbögen in Leistungsschaltern erschwert. 
- Für HGÜ-Netze mit Abzweigungen (*Multi-Terminal-HGÜ*) werden spezielle **DC-Leistungsschalter** benötigt, die derzeit noch eine technologische Herausforderung darstellen. 
- Für Punkt-zu-Punkt-Verbindungen wird das Problem umgangen, indem die Konverterstationen die Leistung herunterregeln, bevor geschaltet wird oder die Wechselstromseite geschaltet wird.
*****

### 2.4 Systemführung und Netzstabilität

Die **Systemführung** umfasst alle Maßnahmen, die notwendig sind, um den sicheren und stabilen Betrieb des Stromnetzes zu gewährleisten. Zwei zentrale Regelgrößen stehen dabei im Mittelpunkt: 

- die **Frequenz** (systemweit einheitlich, Sollwert 50,000 Hz) und 
- die **Spannung** (lokal unterschiedlich, abhängig von der Netzebene und der Last).

#### Frequenzhaltung

Die Netzfrequenz ist ein unmittelbarer Indikator für das Gleichgewicht zwischen eingespeister und entnommener Leistung im Verbundnetz. Wird mehr Leistung entnommen als eingespeist, sinkt die Frequenz; wird mehr eingespeist als entnommen, steigt sie. Die zulässige Abweichung beträgt im Normalbetrieb nur ±0,2 Hz – ein extrem enges Band angesichts eines Netzes mit hunderten Gigawatt Last.

Die Frequenzhaltung erfolgt in mehreren zeitlich gestaffelten Stufen:

``` ascii Zeitliche Staffelung der Frequenzregelung
                                                                    
  Leistung ^                                                        
           |                                                        
           |  Momentan-  Primär-    Sekundär-     Tertiär-          
           |  reserve    regelung   regelung      regelung          
           |                                                        
           |  |<-->|                                                 
           |    |<------>|                                           
           |              |<------------>|                           
           |                              |<--------------->|       
           +--+---+------+---------+-----+----------+------+--->    
           0  0,5  5     30        5     15         60     min      
              s    s     s        min    min        min              
```

**Momentanreserve (*Inertia*):**

In den ersten Sekunden nach einer Störung reagiert das System rein physikalisch: Die in den rotierenden Massen der Synchrongeneratoren (Turbinen, Generatoren) gespeicherte kinetische Energie wird freigesetzt oder aufgenommen. Diese **Schwungmasse** (*Inertia*) bremst die Frequenzänderung und gibt den Regelungssystemen Zeit, einzugreifen. Die in einer rotierenden Masse gespeicherte kinetische Energie beträgt:

$$E_{kin} = \frac{1}{2} \cdot J \cdot \omega^2$$

mit dem Trägheitsmoment $J$ und der Winkelgeschwindigkeit $\omega = 2\pi f$. Wenn die Frequenz sinkt (z. B. weil ein Kraftwerk ausfällt), wird kinetische Energie aus den Rotoren in das Netz eingespeist – die Generatoren werden langsamer, aber sie stützen dabei die Frequenz.

**Primärregelung (*Frequency Containment Reserve*, *FCR*):**

Innerhalb von 30 Sekunden muss die Primärregelung aktiviert sein. Alle am Primärregelmarkt teilnehmenden Kraftwerke und Speicher ändern automatisch ihre Leistung proportional zur Frequenzabweichung (Statik-Kennlinie). Die Primärregelung stabilisiert die Frequenz, bringt sie aber nicht auf den Sollwert zurück – es bleibt eine stationäre Abweichung.

**Sekundärregelung (*Automatic Frequency Restoration Reserve*, *aFRR*):**

Die Sekundärregelung wird vom Übertragungsnetzbetreiber automatisch über einen zentralen Regler aktiviert. Sie gleicht die verbleibende Frequenzabweichung innerhalb von 5–15 Minuten vollständig aus und löst die Primärregelung ab.

**Tertiärregelung / Minutenreserve (*Manual Frequency Restoration Reserve*, *mFRR*):**

Die Minutenreserve wird manuell aktiviert und löst die Sekundärregelung ab. Sie steht innerhalb von 15 Minuten zur Verfügung und wird bei länger anhaltenden Leistungsungleichgewichten eingesetzt.

#### Spannungshaltung

Die drei Begriffe 

- **Phasenschieberbetrieb**,
- **Blindleistungskomptensation** und 
- **Spannungshaltung**

addressieren das selbe physikalische Phänomen.

#### N-1-Kriterium

Das **N-1-Kriterium** ist ein fundamentaler Grundsatz der Netzsicherheit: 

> Das Netz muss so betrieben werden, dass der Ausfall eines beliebigen Betriebsmittels (Leitung, Transformator, Kraftwerk) ohne Versorgungsunterbrechung beherrscht werden kann. 

Praktisch bedeutet dies, dass Leitungen nie vollständig ausgelastet werden dürfen – es muss stets Reservekapazität für den Ausfall *einer* parallelen Leitung vorgehalten werden.

#### Bilanzkreismanagement

Das deutsche Stromsystem ist in **Bilanzkreise** gegliedert – virtuelle Konten, in denen ein **Bilanzkreisverantwortlicher** (*BKV*) dafür sorgt, 

> dass Einspeisung und Entnahme in seinem Bilanzkreis über jede Viertelstunde ausgeglichen sind.

{{1}}
Weicht die tatsächliche Bilanz von der prognostizierten ab, muss der BKV **Ausgleichsenergie** (*Imbalance Settlement*) bezahlen oder erhält eine Vergütung – je nachdem, ob seine Abweichung systemschädlich oder systemdienlich war. Das Ausgleichsenergiepreissystem setzt damit finanzielle Anreize für möglichst genaue Prognosen und ausgeglichene Fahrpläne.

#### Systemdienstleistungen

**Systemdienstleistungen** (*SDL*, englisch *Ancillary Services*) sind die Leistungen, die notwendig sind, um den sicheren Netzbetrieb zu gewährleisten. Sie umfassen:

{{1}}
- **Frequenzhaltung:** Bereitstellung von Primär-, Sekundär- und Tertiärregelleistung (siehe oben).

{{2}}
- **Spannungshaltung:** Bereitstellung von Blindleistung zur Aufrechterhaltung der Spannung in allen Netzebenen. Traditionell durch Synchrongeneratoren, Kompensationsanlagen und Transformatoren mit Stufenschaltern; zunehmend auch durch Wechselrichter von PV-Anlagen und Batteriespeichern.

{{3}}
- **Versorgungswiederaufbau (*Schwarzstart*):** Fähigkeit bestimmter Kraftwerke, ohne externe Stromversorgung hochzufahren und das Netz nach einem vollständigen Zusammenbruch (*Blackout*) schrittweise wieder aufzubauen.

{{4}}
- **Betriebsführung:** Einsatzplanung, Engpassmanagement, Redispatch.

{{5}}
- **Momentanreserve:** Energiespeicher z. B. aus Massenträgheiten, die Zeitkonstanten von Frequenzantworten des Netzes erhöhen. Nicht zu verwechseln mit **Primärregelleistung**. 

#### Energiewende und Systemstabilität

Die Energiewende verändert die Systemführung:

{{1}}
- **Sinkende Schwungmasse:** PV-Anlagen und moderne Windkraftanlagen speisen über Wechselrichter ein und sind vom Netz durch Leistungselektronik entkoppelt – sie stellen keine natürliche Schwungmasse (Momentanreserve) bereit (*Inertia-Problem*). Dadurch ändert sich die Frequenz bei Störungen schneller, was höhere Anforderungen an die Regelgeschwindigkeit stellt. Abhilfe können **synthetische Inertia** (Wechselrichter simulieren das Verhalten einer rotierenden Masse) und schnelle Batteriespeicher bieten.

{{2}}
- **Dezentrale Einspeisung:** Immer mehr Erzeugung findet in den Verteilnetzen statt (PV-Dachanlagen, kleine Windparks), während die Systemführung traditionell auf das Übertragungsnetz ausgerichtet ist. Die Koordination zwischen *TSO* und *DSO* wird komplexer.

{{3}}
- **Neue Akteure:** Batteriespeicher, Elektrolyseure, Wärmepumpen und Ladeinfrastruktur für E-Mobilität werden zu aktiven Teilnehmern der Systemführung.

#### Selbsttest

Welche Aussagen zur Systemführung und Netzstabilität sind korrekt?

- [[x]] Die Netzfrequenz sinkt, wenn mehr Leistung entnommen als eingespeist wird.
- [[x]] Batteriespeicher können aufgrund ihrer schnellen Reaktionszeit hervorragend Primärregelleistung bereitstellen.
- [[x]] Das N-1-Kriterium verlangt, dass der Ausfall eines beliebigen Betriebsmittels beherrscht werden kann.
- [[ ]] PV-Anlagen mit Wechselrichtern tragen automatisch zur Schwungmasse des Netzes bei.
- [[x]] Sinkende Schwungmasse durch den Wegfall konventioneller Kraftwerke ist eine Herausforderung der Energiewende.

Die Momentanreserve eines Synchrongenerators basiert auf seiner rotierenden Masse. Berechnen Sie die gespeicherte kinetische Energie eines Generators mit einem Trägheitsmoment von $J = 20.000\,\text{kg·m}^2$ bei einer Drehzahl von $n = 3.000\,\text{min}^{-1}$ (entspricht 50 Hz bei einem zweipoligen Generator). Geben Sie das Ergebnis in MJ an, gerundet auf ganze MJ.

[[ 987 ]]
[[?]] Rechnen Sie zunächst die Drehzahl in rad/s um: $\omega = 2\pi \cdot n/60$. Dann $E = \frac{1}{2} J \omega^2$. Bei $n = 3.000\,\text{min}^{-1}$ ergibt sich $\omega \approx 314{,}16\,\text{rad/s}$ und $E \approx 986{,}96\,\text{MJ} \approx 987\,\text{MJ}$.

### Zusammenfassung Modul 2

Modul 2 hat die technische Seite des Stromversorgungssystems behandelt – von der Erzeugung über den Transport bis zur Systemführung. Die wichtigsten Erkenntnisse:

- **Konventionelle Kraftwerke** liefern gesicherte Leistung und Systemdienstleistungen, werden aber zunehmend durch erneuerbare Energien und Speicher ersetzt. GuD-Kraftwerke und KWK-Anlagen bleiben als flexible Ergänzung relevant.

- **Photovoltaik und Windkraft** sind die Zugpferde der Energiewende, stellen das System aber vor Herausforderungen: Residuallastschwankungen, Überschüsse und das *Inertia*-Problem.

- Das **Drehstromnetz** ist hierarchisch in Spannungsebenen gegliedert. HGÜ-Verbindungen ergänzen das Drehstromnetz für den Langstreckentransport und die Anbindung von Offshore-Windparks.

- Die **Systemführung** muss Frequenz und Spannung im engen Toleranzband halten. Batteriespeicher können hier als schnelle Regelenergielieferanten einen Beitrag leisten.

Diese Grundlagen bilden die Voraussetzung für die folgenden Module: Modul 3 vertieft die Speichertechnologien, Modul 4 die Energiemärkte, auf denen Erzeugung, Speicherung und Systemdienstleistungen gehandelt werden.
## Modul 2: Stromerzeugung, Netztechnik und Systemführung

> **Block 2 – Tag 1, Vormittag (ca. 75 Minuten), Nachmittag (ca. 75 Minuten)**
>
> Dieses Modul gibt einen Überblick über konventionelle und regenerative Stromerzeugungstechnologien, den Aufbau des Drehstromnetzes mit seinen Netzebenen sowie die Grundlagen der Systemführung und Netzstabilität.

### 2.1 Konventionelle Stromerzeugung

Die konventionelle Stromerzeugung dominierte das Energiesystem über mehr als ein Jahrhundert. 

- Im europäischen Strommix soll ihr Anteil bis Mitte des Jahrhunderts auslaufen.
- Je nach Region, werden konventionelle Technologien langsamer oder schneller auslaufen.
- CCS (*Carbon Capture and Storage*) ermöglicht eventuell einen Weiterbetrieb im Rahmen der Klimaziele.
- Die Dampfturbinentechnik bleibt relevant bei Verwendung biogener Brennstoffe oder brennbarer Abfälle. 
- International sind die Strategien beim Einsatz der Kernenergie sehr unterschiedlich.

#### Thermische Kraftwerke im Überblick

Das Grundprinzip der meisten konventionellen Kraftwerke ist die **Umwandlung chemischer oder nuklearer Energie in thermische Energie**, die über einen **Kreisprozess** 

- mechanische Arbeit an einer Turbine verrichtet, 
- welche wiederum einen Generator antreibt. 
- Die dabei unvermeidlich anfallende Abwärme wird an die Umgebung oder einen Wärmekunden abgegeben – der thermodynamische Wirkungsgrad ist durch den Carnot-Wirkungsgrad nach oben begrenzt (vgl. Modul 1).

``` ascii Energieumwandlungskette eines thermischen Kraftwerks
                                                                    
      +------------+     +--------+     +---------+     +-----------+
      | Brennstoff |---->| Kessel |---->| Turbine |---->| Generator |---->  Strom     
      | (chem. En.)|     | (therm)|     | (mech.) |     | (elektr.) |
      +------------+     +--------+     +---------+     +-----------+
                              |
                              v 
                         Abwärme an
                         Umgebung 
```

#### Dampfprozesse

Für die Nutzung von **Biomasse und Abfällen** zur Stromerzeugung sind Dampfkraftprozesse wegen ihrer **Wärmezufuhr von außen** künftig weiterhin interessant. Der Dampfkraftprozess ist praktisch unabhängig von **Art und Konsistenz des Brennstoffs**.

**Eckdaten:**

- Leistungsbereich $P_{el}$: bis über 1000 MW
- Vergleichsprozess: Clausius-Rankine
- elektrische Wirkungsgrade: 

  * Steinkohle bei 540–620 °C: 38–46 %
  * Braunkohle bei 540–620 °C: 33–43 %
  * Kernenergie bei 280–320 °C: 33–37 %

- Kaltstartzeit: Stunden bis Tage
- bei KWK: immer mit Stromverlust verbunden
- geeignet für Hochtemperaturabwärmenutzung (GuD, siehe unten)

{{1}}
![](./fig/KreisprozessClausiusRankine.png "Einfacher, unterkritischer Dampfturbinenprozess.")
![](./fig/PrinzipschaltbildDampfKWK.png "Einfaches Dampfkraftwerksschema mit Anzapfdampf für KWK Anwendung.")

{{2}}
*****
Der Dampfkraftwerksprozess 

- beginnt mit einer nahezu isentropen Druckerhöhung mittels Speisewasserpumpe, Zustandsänderung 1 -- 2), 
- danach erfolgt eine isobare Erwärmung im Kessel (2 -- 3), 
- in unterkritischen Prozessen ein kurzer Abschnitt der isobaren und isothermen Wärmeaufnahme während der Phasenumwandlung beim Sieden (3 -- 4), 
- die isobare Überhitzung (4 -- 5), 
- die polytrope Entspannung in der Turbine (5 -- 6) 
- und eine nahezu isotherme Wärmeabgabe geringfügig oberhalb der Umgebungstemperatur (6 -- 1), die durch die Phasenänderung bei der Kondensation von Prozessdampf erreicht wird. 

Die **Zustandsänderungen im Kondensator, Zustandsänderung 6 -- 1)** ist thermodynamisch ideal (niedrige Temperatur, isotherm) und die Stärke dieses Prozesses. Daher führt die Wärmeauskopplung aus einem Clausius-Rankine-Kreisprozess unweigerlich zu Verlusten bei der Stromproduktion.

Die Wärmeaufnahme hingegen erfolgt bei Temperaturen von maximal knapp oberhalb von 600 °C (Spitzentemperatur in überkritischen Prozessen), im Mittel deutlich darunter. Bei der Verbrennung können weitaus höhere Temperaturen erreicht werden. Die Übertragung dieser Temperaturen auf das Arbeitsmedium Wasser durch die Wand der Kesselrohre ist jedoch schwierig, da keine Werkstoffe existieren, welche diesen Temperaturen  bei über 280 bar Innendruck standhalten und zu wirtschaftlichen Kosten hergestellt werden können.
*****

{{3}}
*****
**Beispiel: Strohkraftwerk Emlichheim**

![](./fig/Strohkw_Turbine.jpg "Generator, Getriebe und Turbine (8500 Umdrehungen pro Minute) des Strohkraftwerks in Emlichheim. Die Turbine hat zwei Anzapfdampfleitungen und eine Entnahmedampfleitung zur Versorgung einer Kartoffelstärke-Fabrik. Die Nennleistung des Generators beträgt knapp 12 MW.")
![](./fig/Strohkw_Kondensator.jpg "Unterhalb der Turbine befindet sich der Kondensator, hier mit dem Fernwärme-Rücklauf im Vordergrund.")
![](./fig/Strohkw_Lager.jpg "Das Kraftwerk benötigt bei Nennleistungg etwa 12 Tonnen Stroh pro Stunde; das entspricht etwa einer mittleren LKW Ladung. Damit wird eine Feuerungswärmeleistung von knapp 50 MW erreicht. Im Lager kann Stroh für ein Wochenende vorgehalten werden.")
*****

#### Gasturbinen

Eine **Gasturbine** verbrennt Erdgas (oder Heizöl) in einer Brennkammer und treibt mit dem heißen Abgas eine Turbine an. Gasturbinen **im offenen Prozess** zeichnen sich durch **relativ kurze Startzeiten** (Warmstart in Minuten) und hohe Regelbarkeit aus. Sie eignen sich hervorragend als Spitzenlastkraftwerke und zur Bereitstellung von Regelenergie.

**Eckdaten:**

- Leistungsbereich $P_{el}$: bis etwa 450 MW
- Vergleichsprozess: Joule (Brayton)
- elektrische Wirkungsgrade: 

  * unter 10 MW el. Leistung: 20–30 %
  * über 10 MW el. Leistung: 30–40 %

- Kaltstartzeit: Minuten bis Stunden
- geeignet für Spitzenlast, Regelenergie und Kombination mit Dampfprozessen
- sehr hohe Leistungsdichte (etwa Faktor 30 im Vergleich zu Kolbenmaschinen)

{{1}}
Der Wärtsilä RT-flex96C Zweitakt-Schiffsantrieb ist mit 80 MW mechanischer Antriebsleistung eine der leistungsstärksten Kolbenmaschinen der Welt und wiegt 2 300 t. Eine der leistungsstärksten Gasturbinen ist die Siemens SGT5-8000H. Mit 440 t wiegt die Turbine insgesamt etwas mehr als die Kurbelwelle des RT-flex96C, leistet mit 450 MW elektrischer Leistung aber fast sechs mal so viel. Daher können  Gasturbinen für viel größere **Einzelleistungen** angeboten werden als Kolbenmaschinen. 

{{2}}
Das Beispiel Abgasturbolader zeigt, dass Gasturbinen auch **miniaturisiert** werden können. Für KWK Anlagen geeignete Aggregate starten bei einer elektrischen Leistung von 3 kW. Die Miniaturisierung führt wegen der geringen Durchmesser zu sehr hohen Drehzahlen bis in die Größenordnung von 300 000 U/min.

{{3}}
Die Einsatzbereiche überschneiden sich mit dem Einsatzbereich der Kolbenmaschinen, decken prinzipiell aber Anwendungen mit höheren Leistungen ab. Gasturbinen können auch größere **Fernwärmenetze** versorgen.

{{4}}
Gasturbinen haben prinzipiell geringere Ansprüche an die Brennstoffe als Kolbenmaschinen, so dass fast alle flüssigen und gasförmigen Brennstoffe einsetzbar sind, auch bivalent. Sogar Rohöl und Restgase aus Industrieprozessen sind prinzipiell einsetzbar. Durch die kontinuierliche Verbrennung sind die **Flammparameter und Abgaswerte** gut kontrollierbar.

{{5}}

![](./fig/PrinzipschaltbildGT.png "Prinzipschaltbild einer offenen Gasturbinenanlage.")
![](./fig/KreisprozessJoule.png "Der Joule Prozess eignet sich als Vergleichsprozess für Gasturbinenanlagen. Die Prozessschritte sind in die Skizze einer Gasturbine (SGT5-8000H) gekennzeichnet.")
![](./fig/SiemensSGT58000H_Foto.jpg "Eine SGT5-8000H bei der Werksmontage [^vdi2014]")

{{6}}
- Zwischen 1 und 2 wird die Verbrennungsluft in einem Verdichter komprimiert. 
- Zwischen 2 und 4 findet die Verbrennung in der Brennkammer statt. 
- Zwischen 3 und 4 expandiert das Gas in der Turbine. 
- Der letzte Schritt existiert hier nur theoretisch, er wird durch den Austausch der Verbrennungsgase durch Frischluft ersetzt. 

{{7}}
*****
**Carnotisierung:**

Unter **Carnotisierung** versteht man die Erhöhung des Wirkungsgrads, indem die **Temperaturspreizung** zwischen Wärmeaufnahme und Wärmeabgabe erhöht wird. Es gibt mehrere Möglichkeiten:

- Erhöhung der Verbrennungstemperatur (Grenzen durch Materialwahl).
- Optimierung des Druckverhältnisses (Leistungsdichte sinkt).
- mehrstufige Verbrennung (technisch aufwändig).
- innere Wärmeübertragung

![](./fig/KreisprozessJoule_Carnotisierung.png "Carnotisierung durch Temperaturerhöhung und Optimierung des Druckverhältnisses.")
![](./fig/KreisprozessJoule_zweistufig.png "Gasturbinenprozess mit zweistufiger Verbrennung (Beispiel: Alstom GT-26).")
![](./fig/KreisprozessJoule_Rekuperator.png "Gasturbinenprozess mit interner Wärmeübertragung (Caterpillar Solar Turbines Mercury 50.).")
*****

[^vdi2014]: KLEMPERT, Oliver. Der Energie-Riese. *VDI nachrichten* 22, 3 (2014)
 
#### Gas-und-Dampf-Kombikraftwerk

Das **Gas-und-Dampf-Kombikraftwerk** (*GuD*, englisch *Combined Cycle*) kombiniert eine Gasturbine mit einem nachgeschalteten Dampfkraftprozess: Die heiße Abluft der Gasturbine (ca. 500–600 °C) erzeugt in einem Abhitzekessel Dampf, der eine weitere Turbine antreibt. Durch diese Kaskade werden **Wirkungsgrade von 58–63 %** erreicht – die höchsten unter allen thermischen Kraftwerken. GuD-Kraftwerke vereinen relativ hohe Effizienz mit guter Regelbarkeit und gelten als wichtige Übergangstechnologie der Energiewende.

![](./fig/PrinzipschaltbildGuD.png "Prinzipschaltbild einer GuD Anlage mit Wärmeauskopplung.")
![](./fig/KreisprozessGuD.png "Die Verbleichsprozesse für den Gasturbinenprozess und den Dampfturbinenprozess ergänzen sich. Der Gasturbinenprozess bringt die hohe obere und der Dampfturbinenprozess eine niedrige untere Prozesstemperatur ein.")

#### Kolbenmaschinen

Kolbenmaschinen erreichen bei kleinen Leistungen deutlich höhere Wirkungsgrade als Gasturbinen und sind besser regelbar.

**Eckdaten:**

- Leistungsbereich $P_{el}$: unter 10 MW, selten größer 2 MW
- Vergleichsprozess: Seiliger
- elektrische Wirkungsgrade:
  * unter 1 MW el. Leistung: 25–35 %
  * über 1 MW el. Leistung: 35–45 %
- Kaltstartzeit: Minuten
- geeignet für kleinere Wärmenetze und Wärmeauskopplung auf mittlerem Temperaturniveau

{{1}}
![](./fig/PrinzipschaltbildKolbenmaschine.png "Prinzipschaltbild mit Kolbenschaltbild, wie es für ein Blockheizkraftwerk (BHKW) typisch ist.")
![](./fig/KreisprozessSeiliger.png "Als Vergleichsprozess für Diesel- und Otto-Motoren eignet sich der Seiliger-Prozess.")
![](./fig/BHKW_FH_Ansicht.jpg "Blockheizkraftwerk des BLB NRW auf dem Campus Steinfurt der FH-Münster. Baujahr 2012, 12 Zylinder Gas-Ottomotor, 240 kW elektrische Leistung, 36 % Wirkungsgrad, 400 V")

{{2}}
- Zwischen den Punkten 1 und 2 wird das Gemisch (Ottomotor) oder die Verbrennungsluft (Dieselmotor) verdichtet. 
- Der Seiliger-Prozess teilt den Vorgang in eine näherungsweise isochore Explosion (2-2') 
- und eine isobare, langsame Verbrennung (2'-3) auf. Im Ottomotor wird der isochore Anteil überwiegen, im Dieselmotor der isobare. 
- Zwischen 3 und 4 expandieren die heißen Verbrennungsgase nahezu isentrop. 
- Nutzarbeit wird zwichen 2' und 4 verrichtet. 
- Die Abkühlung des Brennstoffs zwischen 4 und 1 ist nur noch theoretisch Teil des Prozesses. Real werden die Verbrennungsgase einfach gegen Umgebungsluft ausgetauscht.

{{3}}
*****
Als Brennstoffe eignen sich:

- Heizöl und flüssige Biokraftstoffe
- Erdgas, Flüssiggas
- Klär- und Deponiegas, Grubengas
- Biogas
- Kokerei- und Synthesegase aus Kohle oder Holz (Hackschnitzel- oder Pellet-BHKW)
*****

#### Kraft-Wärme-Kopplung

Bei der **Kraft-Wärme-Kopplung** (*KWK*, englisch *Combined Heat and Power*, *CHP*) wird die Abwärme des Stromerzeugungsprozesses nicht an die Umgebung abgegeben, sondern als Nutzwärme für Fernwärme, Prozesswärme oder Gebäudeheizung verwendet. Bei Dampfprozessen sinkt dadurch der elektrische Wirkungsgrad gegenüber einem reinen Kondensationskraftwerk, aber der **Gesamtnutzungsgrad** (Strom + Wärme) steigt auf 80–95 %. 

KWK-Anlagen reichen von großen Heizkraftwerken über industrielle Blockheizkraftwerke (*BHKW*) bis zu kleinen Anlagen im Gebäudebereich. Die Wärmeauskopplung wurde in den vorherigen Kapiteln (Strohkraftwerk, BHKW Campus Steinfurt) schon erwähnt.

{{1}}
*****
**Rechnenübung:** Vergleichen Sie die getrennte Erzeugung von Strom- und Wärme (linke Spalte) mit der kombinierten Erzeugung (KWK, rechte Spalte) für die Verbrennung von biogenem Festbrennstoff. In beiden Fällen wird ein Dampfprozess für die Stromerzeugung genuzt. Runden Sie alle Ergebnisse auf **ganze Prozentpunkte**. Runden Sie den Wirkungsgrad bei der Berechnung des KWK Brennstoffbedarfs nicht zu stark.

<!-- data-show-partial-solution -->
``` ascii  Sankey-Diagramm: Getrennte Erzeugung vs. KWK am Beispiel biogener Festbrennstoff, Dampfprozess mit moderaten Dampfparametern (schematisch)

 obere Prozesstemperatur: 480 °C      Strom      |                         Strom          Wärme
 Kühlwassertemperatur: 30 °C          300 kW     |  Wärme: 120 °C          300 kW         500 kW
 Wirkungsgrad etwa 2/3 Carnot           /\       |                                         /\
                                       /  \      |                            /\          /  \
                                      /    \     |                           /  \        /    \
                                     +      +    |                          +    +      +      +
              Kondensationskraftwerk |      |    | KWK-Anlage               |    |      |      |
              +----------------------'      |    | +------------------------'    |      |      |
               \                            |    |  \                            |      |      |
                \                           |    |   \                         --+------'      |
                 \ " [[ 750 ]]kW "     --+--'    |    \ " [[ 941 ]]kW"                         |
                 /                       |       |    /                                        |
                /                        |       |   /                                         |
               /                         |       |  /                   --+--------------------'
              +-----------------.        |       | +-------------------.  |
                                |        |       |                     |  |
                                +        +       |                     +  +
                                 \      /        |                      \/
                                  \    /         |                   Verluste
                                   \  /          |                "  [[ 15 ]]% "
                                    \/           |
                                  Abwärme        |
                                " [[ 450 ]]kW "  |
                                                 |
  Wirkungsgrad Kessel 90 %        Wärme          |
                                " [[ 500 ]]kW"   |
                                                 |
                                     /\          |
                                    /  \         |
                                   /    \        |
                                  +      +       |
              Heizkessel          |      |       |
              +-------------------'      |       |
               \                         |       |
                ) " [[ 556 ]] "          |       |
               /               --+-------'       |
              +---------------.  |               |
                              |  |               |
                              +  +               |
                               \/                |
                                                 |
                             Verluste            |
                           " [[ 56 ]]kW "        |
                                                 |
 ------------------------------------------------+------------------------------------------------ 
 Gesamtbrennstoffleistung: " [[ 1306 ]]kW"       |          "  [[ 941 ]]kW"
                                                 |
 Einsparung:                                     |          "  [[  28 ]]%"


```
[[?]] Wirkungsgrad bei der Berechnung des KWK Brennstoffbedarfs: $300\ \text{kW} / 0,3187 \approx 941\ \text{kW}$
*****

{{2}}
*****
Alternative oder ergänzende Wärmenutzungen können die Gesamtwirtschaftlichkeit erhöhen. Beispiele:

- Trocknungsanlagen, z. B. Holz, Dung
- Absorptionskälteanlage, z. B. für Klimakälte im Sommer
- Organic-Rankine-Cycle, ein Dampfprozess mit organischem Arbeitsmedium (Kältemittel) für besonders niedrige Temperaturen
- Stirling-Maschine, eine Kolbenmaschine mit Wärmezufuhr von außen
*****

#### Kraftwerkspark und Kraftwerksstrategie

Laut [Kraftwerksliste der Bundesnetzagentur](https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/Versorgungssicherheit/Erzeugungskapazitaeten/Kraftwerksliste/start.html) ist in Deutschland (Stand 2026)

- eine Erzeugungskapazität von rund 260 GW in Betrieb,
- knapp 190 GW davon nutzen regenerative Energiequellen.

{{1}}
![](./fig/bnetza_kwliste.png "In Betrieb befindliche Kraftwerkskapazität in Deutschland laut Bundesnetzagentur.")

{{2}}
??[](https://pv238554.fh-muenster.io/energiewirtschaft/kraftwerke-in-deutschland.html "Lage der Kraftwerke in Deutschland ohne Windkraft und Photovoltaik.")

{{3}}
*****
Der deutsche Kraftwerkspark befindet sich in einem Umbruch. 

- Der Kernenergieausstieg wurde 2023 abgeschlossen, 
- der Kohleausstieg ist gesetzlich für spätestens 2038 vorgesehen, 
- politisch wird ein früherer Ausstieg (2030) angestrebt. 
*****

{{4}}
*****
Die **Kraftwerksstrategie** der Bundesregierung sieht vor:

- Ausschreibung von 12 GW steuerbarer Kapazität in 2026,
- davon 10 GW neue Gaskraftwerke zur Überbrückung mehrerer Tage, IBN spätestens für 2031 geplant,
- weitere Ausschreibungen für steuerbare Kapazität in 2027 und 2029/2030, IBN ebenfalls in 2031 (auch Bestand),
- alle Gaskraftwerke sollen wasserstofffähig (*H₂-ready*) sein und nach 2045 ohne fossile Brennstoffe auskommen, 
- 2 GW Kraftwerksleistung sollen 2040 und weitere 2 GW 2043 auf Wasserstoff umgestellt werden.
*****

#### Vergleich konventioneller Kraftwerkstypen

<!-- data-type="none" -->
| Typ          | Wirkungsgrad | Regelbarkeit | CO₂-Intensität           | Typische Rolle           |
|--------------|--------------|--------------|--------------------------|--------------------------|
| Braunkohle   | 33–43 %      | gering       | sehr hoch (~1.000 g/kWh) | Grundlast                |
| Steinkohle   | 38–46 %      | mittel       | hoch (~800 g/kWh)        | Mittellast               |
| Kernkraft    | 33–37 %      | gering       | sehr gering (Betrieb)    | Grundlast                |
| Gasturbine   | 30–40 %      | sehr hoch    | mittel (~500 g/kWh)      | Spitzenlast              |
| GuD (Erdgas) | 58–63 %      | hoch         | mittel (~350 g/kWh)      | Mittellast               |
| KWK (Erdgas) | 38–45 %      | mittel       | mittel                   | Grundlast (wärmegeführt) |

### 2.2 Regenerative Stromerzeugung

Regenerative Energiequellen nutzen Solarstrahlung, Wind, Wasserkraft, Biomasse, Erdwärme, Wellenkraft oder den Tidehub.

#### Photovoltaik

**Photovoltaik** (*PV*) wandelt Sonnenlicht direkt in elektrischen Strom um. Das physikalische Prinzip beruht auf dem **photovoltaischen Effekt**: 

- In einem Halbleitermaterial (meist kristallines Silizium) erzeugen eintreffende Photonen Elektron-Loch-Paare, 
- die durch ein internes elektrisches Feld (p-n-Übergang) getrennt werden 
- und so eine Gleichspannung liefern.

##### Strahlungssituation
<!--
@direkt: [[ (direkt) | reflektiert | diffus ]]
@reflektiert: [[ direkt | (reflektiert) | diffus ]]
@diffus: [[ direkt | reflektiert | (diffus) ]]
-->

Die Strahlung setzt sich zusammen aus **direkter Strahlung**, **diffuser Strahlung** und **reflektierter Strahlung**.

``` ascii
             \           \                    \
              \           \                    \
               \           v                    \
                \           .----.               \
                 \       .-(      )-.             \
                  \     (            )             \"    @direkt      "
                   \     '----------' .             \
                    \                .   .           \
                     \                 .    .         \   /
                      \                  .     .       v /
                       \                   .      .     /
                        \                    .       . /
                         \ "  @diffus        " .      /
                          \                      .   /
                           \                       ./
                            \                      / PV
                             \                    / Modul
                              \                  /
                               \               ./"  @reflektiert     "
                                \            . /
                                 \         .  /
                                  \      .   /
                                   \   .    /
                                    v.     /
                    +------------------------------------------------------------
                    |              Albedo
                    |
                    |
                    |
                                     
```

![](./fig/mertens_albedo.png "Relevanz der Albedo für die Ertragsermittlung.[^mertens]")

[^mertens]: Conrad Mertens *Photovoltaik*

##### Ertragsberechnung und Einflussfaktoren

Der Jahresertrag einer PV-Anlage hängt ab von 

- der **Globalstrahlung** am Standort (in Deutschland ca. 900–1.200 kWh/m²/a), 
- der Modulausrichtung (optimal für maximale Leistung: Süd, ca. 30° Neigung), 
- der Verschattung,
- der Albedo der Umgebung,
- er Temperatur (höhere Temperatur senkt den Wirkungsgrad), 
- dem Modulwirkungsgrad (mono-Si ca. 20–24 %, poly-Si ca. 17–20 %) und 
- Systemverlusten (Leitungen, Wechselrichter, Verschmutzung). 

Als Faustformel gilt: In Deutschland erzeugt 1 kW installierte PV-Leistung ca. **900–1.100 kWh pro Jahr**.

Bei Direktvermarktung kann eine abweichende Ausrichtung sinnvoll sein, da nicht der **Stromertrag** sondern der **monetäre Ertrag** maximiert werden soll.

![](./fig/solargis_pot.png "Photovoltaikpotenzial in Deutschland.[^solargis]")
![](./fig/solargis_eu.png "Photovoltaikpotenzial in Deutschland.[^solargis]")
![](./fig/mertens_ausrichtung.png "Einfluss der Dachausrichtung auf den Ertrag.[^mertens]")
![](./fig/mertens_temperatur.png "Temperatureinfluss auf die Modulleistung.[^mertens]")

##### Anlagentypen

- **Aufdach-Anlagen:** Auf Gebäudedächern installiert, typischerweise einige kW bis wenige MW; oft mit Eigenverbrauchsoptimierung kombiniert.

- **Freiflächen-Anlagen:** Großflächige Anlagen auf Konversionsflächen, Äckern oder Brachland; Leistung bis in den dreistelligen MW-Bereich.

- **Agri-PV:** Module werden in erhöhter Aufständerung über landwirtschaftlich genutzten Flächen montiert. Die Fläche wird doppelt genutzt – für Stromerzeugung und für Ackerbau oder Tierhaltung. Der Schatten der Module kann in heißen Sommern sogar ertragssteigernd wirken.


##### Systemaufbau und Verschaltung

Eine PV-Zelle liefert typischerweise eine Spannung von 0,5–0,7 V bei einem Strom, der proportional zur bestrahlten Fläche ist. 

- Zellen werden in Serie zu **Modulen** verschaltet (typisch 60–72 Zellen, ca. 30–45 V Leerlaufspannung), 
- Module in Serie zu **Strings** und 
- Strings parallel zu einem **Generatorfeld**. Die Serienschaltung erhöht die Spannung, die Parallelschaltung den Strom.

##### Bypassdioden

Wird eine einzelne Zelle verschattet (Schornstein, Pfahl, Blatt, Vogelkot), kann sie den Strom des gesamten Strings begrenzen und sich als elektrischer Verbraucher erwärmen (*Hot Spot*). **Bypassdioden** überbrücken verschattete Zellgruppen, um diesen Effekt zu minimieren – sie leiten den Strom am verschatteten Abschnitt vorbei, allerdings geht die Leistung dieses Abschnitts verloren.

``` ascii Verschaltung eines PV-Strings mit Bypassdioden
                                                                    
          String (Serienschaltung von Modulen) 
          M1         M2         M3         M4         M5
          +---+      +---+      +---+      +---+      +---+
          |   |      |   |      |░ ░|      |   |      |   |
   -->+---*   *--*---*   *--*---o ░ o--*---*   *--*---*   *--*--> zum
      |   |   |  |   |   |  |   |░  |  |   |   |  |   |   |  |    Wechselrichter       
      |   +---+  |   +---+  v   +---+  ^   +---+  |   +---+  |
      |          |          |          |          |          |
      +----|<----o----|<----*----|<----*----|<----o----|<----+ 
          
          Bypassdioden (leiten bei Verschattung, hier Modul 3)

```

##### Wechselrichter und MPP-Tracking

PV-Module erzeugen Gleichstrom, das öffentliche Netz arbeitet mit Wechselstrom. Der **Wechselrichter** (*Inverter*) übernimmt die Umwandlung und ist zugleich die intelligente Steuereinheit der Anlage. Er implementiert das **MPP-Tracking** (*Maximum Power Point Tracking*): Da die Kennlinie einer PV-Zelle (Strom als Funktion der Spannung) einen ausgeprägten Punkt maximaler Leistung besitzt, der sich mit Einstrahlung und Temperatur verschiebt, regelt der Wechselrichter den Arbeitspunkt kontinuierlich auf dieses Maximum. Moderne Wechselrichter erreichen Umwandlungswirkungsgrade von über 98 %.

``` ascii

          I (A)
            ^
            |
            |
            |    ·       ·       ·       ·        · 
            |                                               · 
            |                                                      ·    MPP
       Iopt |<--------------------------------------------------------->×
            |                                                           ^   ·
            |                                                           |      ·
            |                                                           |        ·
            |                                                           |          ·
            |                         P (W)                             |           ·
            |                                                           |            ·
            |                                                           |             ·
            |                                                           v              ·
            +------------------------------------------------------------------------------> U (V)
                                                                      U_opt
```




##### Prüfverfahren und Qualitätssicherung

PV-Module werden unter **Standard-Testbedingungen** (*STC*: 1.000 W/m² Einstrahlung, 25 °C Zelltemperatur, AM 1,5 Spektrum) charakterisiert. Wichtige Prüfverfahren umfassen Elektrolumineszenz-Aufnahmen (Erkennung von Mikrorissen), Thermografie (Erkennung von Hot Spots), Leistungsmessung am Flasher und Langzeit-Degradationstests. Typische Degradationsraten liegen bei 0,3–0,5 % Leistungsverlust pro Jahr.

[^solargis]: [https://solargis.com/resources/free-maps-and-gis-data](https://solargis.com/resources/free-maps-and-gis-data)

#### Windkraft

**Windkraftanlagen** (*WKA*, englisch *Wind Turbines*) wandeln die kinetische Energie des Windes in elektrische Energie um. Die Rotorblätter wirken dabei als aerodynamische Profile: Der Wind erzeugt auf der gewölbten Seite des Blatts einen Unterdruck und auf der flachen Seite einen Überdruck – die resultierende Kraft treibt den Rotor an (Auftriebsprinzip, ähnlich einem Flugzeugflügel).

**Betzsches Gesetz:**

Albert Betz zeigte 1919, dass eine ideale Windturbine maximal **16/27 ≈ 59,3 %** der kinetischen Energie des Windes entnehmen kann. Würde sie dem Wind die gesamte Energie entziehen, käme die Luft hinter der Turbine zum Stillstand und könnte nicht mehr abströmen – es käme kein neuer Wind nach. Der **Betz-Faktor** von 59,3 % ist die theoretische Obergrenze; reale Anlagen erreichen aerodynamische Wirkungsgrade (*Leistungsbeiwert* $c_p$) von 40–50 %.

Die im Wind enthaltene Leistung ist proportional zur **dritten Potenz der Windgeschwindigkeit** und zur überstrichenen Rotorfläche:

$$P_{Wind} = \frac{1}{2} \cdot \rho \cdot A \cdot v^3$$

mit der Luftdichte $\rho$ (ca. 1,225 kg/m³ auf Meereshöhe), der Rotorfläche $A = \pi r^2$ und der Windgeschwindigkeit $v$. Die kubische Abhängigkeit von der Windgeschwindigkeit hat enorme praktische Konsequenzen: **Verdopplung der Windgeschwindigkeit verachtfacht die verfügbare Leistung.** Deshalb sind Standortwahl und Nabenhöhe entscheidend für die Wirtschaftlichkeit.

**Komponenten einer modernen Windkraftanlage (Horizontalachser):**

``` ascii Schnittbild einer Windkraftanlage (schematisch)
                                                                    
                    Rotorblatt                                      
                   /                                                
                  /                                                 
      -----------*-----------                                       
                  \   +-----------------------------+               
                   \  |  Gondel (Nacelle)           |               
                      |  +--------+   +-----------+ |               
                      |  |Getriebe|-->| Generator | |               
                      |  +--------+   +-----------+ |               
                      |  Pitch-System, Windmessung  |               
                      +-----------------------------+               
                              |                                     
                              |  Turm (80-170 m)                    
                              |                                     
                      ~~~~~~~~|~~~~~~~~                             
                       Fundament                                    
```

- **Rotorblätter:** Aus glasfaser- oder kohlefaserverstärktem Kunststoff (*GFK*, *CFK*), Länge bis über 80 m bei Offshore-Anlagen. Die **Pitch-Regelung** dreht die Blätter um ihre Längsachse, um bei starkem Wind die Leistung zu begrenzen und bei Sturm die Anlage zu schützen.

- **Gondel (*Nacelle*):** Beherbergt das Getriebe (bei getriebelosen Anlagen: Direktantrieb mit Ringgenerator), den Generator, die Steuerungselektronik und das Windmesssystem. Ein **Azimutantrieb** dreht die gesamte Gondel in den Wind.

- **Turm:** Stahlrohr- oder Betonhybridturm; die Nabenhöhe moderner Onshore-Anlagen liegt bei 80–170 m.

- **Generator:** Meist Doppelt gespeister Asynchrongenerator (*DFIG*) oder permanenterregter Synchrongenerator mit Vollumrichter. Der Vollumrichter entkoppelt die Drehzahl des Rotors von der Netzfrequenz und ermöglicht die Einspeisung von netzkonformem Wechselstrom.

**Ertragsberechnung und Volllaststunden:**

Der Jahresertrag einer Windkraftanlage wird durch die Windverhältnisse am Standort bestimmt. Die **Volllaststundenzahl** gibt an, wie viele Stunden die Anlage bei Nennleistung laufen müsste, um den tatsächlichen Jahresertrag zu erzeugen. Typische Werte:

- Onshore (Binnenland): 1.600–2.200 Volllaststunden
- Onshore (Küstennähe): 2.200–3.000 Volllaststunden
- Offshore: 3.500–4.500 Volllaststunden

Eine moderne 6-MW-Onshore-Anlage an einem guten Binnenlandstandort (2.000 Volllaststunden) erzeugt somit ca. 12.000 MWh = 12 GWh pro Jahr.

#### Wasserkraft, Biomasse und Geothermie

**Wasserkraft** nutzt die potenzielle Energie von Wasser. In Deutschland sind die großen Potenziale weitgehend erschlossen (installiert ca. 5,6 GW). Laufwasserkraftwerke liefern gleichmäßig Bandstrom und dienen der Grundlastversorgung. Eine aktuelle Herausforderung ist der **Fischschutz**: Moderne Anlagen müssen Fischauf- und -abstiegsanlagen integrieren und fischschonende Turbinenkonzepte einsetzen.

**Biomasse** (Holz, Biogas, Pflanzenöl) ist die einzige erneuerbare Quelle, die sowohl speicherbar als auch regelbar ist – ein wichtiger Systembeitrag. Die installierte Leistung beträgt in Deutschland ca. 9,5 GW. Biomasse steht jedoch in Konkurrenz zur Nahrungsmittelproduktion und ist in ihrem Ausbaupotenzial begrenzt.

**Geothermie** nutzt Erdwärme zur Strom- und Wärmeerzeugung. In Deutschland ist die tiefe Geothermie (Stromerzeugung ab ca. 120 °C Reservoirtemperatur) auf wenige Standorte beschränkt (z. B. Oberrheingraben, bayerisches Molassebecken). Die oberflächennahe Geothermie ist vor allem für Wärmepumpen relevant (vgl. Modul 5, Sektorkopplung).

#### Volatilität und Systemintegration

Das zentrale Problem der Stromerzeugung aus Wind und PV ist ihre **Volatilität**: Die Einspeisung schwankt mit Wetter, Tages- und Jahreszeit und ist nicht bedarfsgerecht steuerbar. Die **Residuallast** – die Differenz zwischen der gesamten Last und der Einspeisung aus erneuerbaren Quellen – muss durch steuerbare Kraftwerke, Speicher, Lastmanagement oder Im-/Exporte gedeckt werden.

``` ascii Residuallast an einem sonnigen Frühlingstag (schematisch)
                                                                    
  Last/                                                             
  Erzeugung                                                         
  (GW)                                                              
   70 +                                                             
      |          .......                                             
   60 +         .       .          Gesamtlast                       
      |        .         .        ............                       
   50 +       .           ..     .            .                      
      |      .              .   .              .                     
   40 +     .     PV + Wind  . .                .                    
      |    .   ****          ..                  .                   
   30 +   .   **    ***       *                   .                  
      |  .   *        **    **                     .                 
   20 + .  **           *  *                        .               
      | . *              **                          .              
   10 +  *                          Residuallast =                  
      | *                           Gesamtlast - EE                 
    0 +--+-----+-----+-----+-----+-----+-----+--                   
      0   4     8    12    16    20    24   h                        
```

Mit steigendem Anteil erneuerbarer Energien treten Situationen auf, in denen die erneuerbare Einspeisung die Last übersteigt – es entstehen **Überschüsse** und potenziell **negative Strompreise**. In Kalifornien wurde dieses Phänomen als **Duck Curve** bekannt: Die Netto-Residuallast fällt um die Mittagszeit stark ab (hohe PV-Einspeisung), um am Abend steil anzusteigen (PV-Einspeisung fällt weg, Last bleibt hoch). Diese Herausforderung ist einer der Hauptgründe für den Bedarf an Speichern und intelligenter Steuerung – und damit ein zentrales Einsatzfeld des Microgrid Controllers.

Welche Aussagen zur regenerativen Stromerzeugung treffen zu?

- [[x]] Die im Wind enthaltene Leistung steigt mit der dritten Potenz der Windgeschwindigkeit.
- [[ ]] Der Betz-Faktor besagt, dass eine Windturbine maximal 100 % der kinetischen Windenergie nutzen kann.
- [[x]] Bypassdioden in PV-Modulen dienen dazu, die Auswirkungen von Teilverschattung zu reduzieren.
- [[ ]] Biomassekraftwerke sind wie Wind- und PV-Anlagen volatile Erzeuger.
- [[x]] Die Residuallast ist die Differenz zwischen der Gesamtlast und der Einspeisung aus erneuerbaren Quellen.
- [[x]] MPP-Tracking optimiert den Arbeitspunkt eines PV-Wechselrichters auf maximale Leistung.
[[?]] Denken Sie an das Betzsche Gesetz und die Eigenschaften von Biomasse als Energieträger.

Ein PV-Modul hat eine Nennleistung von 400 Wp. Wie viele kWh erzeugt es in Deutschland ungefähr pro Jahr? (Antwort in ganzen kWh, Faustformel: ca. 1.000 kWh pro kWp und Jahr)

[[ 400 ]]
[[?]] 400 Wp = 0,4 kWp. Bei ca. 1.000 kWh pro kWp und Jahr ergibt sich …

### 2.3 Drehstromnetz und Netzebenen

Elektrische Energie lässt sich nicht in nennenswertem Umfang direkt im Netz speichern – Erzeugung und Last müssen zu jedem Zeitpunkt im Gleichgewicht sein. Das **Stromnetz** ist die physische Infrastruktur, die Erzeuger und Verbraucher verbindet und dieses Gleichgewicht ermöglicht. Für den Microgrid Controller ist das Netz die Umgebung, in der er operiert: Er muss Netzrestriktionen, Netzentgelte und Netzdienstleistungen berücksichtigen.

#### Grundprinzip Drehstrom

Das europäische Verbundnetz arbeitet mit **Dreiphasen-Wechselstrom** (*Drehstrom*) bei einer Frequenz von 50 Hz. Drehstrom besteht aus drei Wechselspannungen, die zeitlich um jeweils 120° (ein Drittel einer Periode) gegeneinander versetzt sind. Diese Anordnung hat entscheidende Vorteile gegenüber einphasigem Wechselstrom:

- **Konstante Momentanleistung:** Die drei Phasen ergänzen sich so, dass die Gesamtleistung zeitlich konstant ist – es gibt kein Pulsieren der Leistung wie bei Einphasenstrom.

- **Drehfeld für Motoren:** Drei symmetrische Phasen erzeugen in elektrischen Maschinen ein rotierendes Magnetfeld, das Motoren direkt antreiben kann (Grundlage der Asynchronmaschine).

- **Effiziente Übertragung:** Bei symmetrischer Belastung kann der Neutralleiter entfallen, was den Materialaufwand reduziert.

``` ascii Drei Phasen des Drehstroms (zeitlich versetzt um 120°)
                                                                    
  Spannung                                                          
      ^      L1           L2           L3                           
      |    .    .                                                   
   +  |   .      .      .    .                                      
      |  .        .    .      .      .    .                          
   0  +--.---------.--.---------.--.---------.----> Zeit             
      |              .            .            .                     
   -  |               .            .            .                   
      |                                                             
                                                                    
         |<-- 120° -->|<-- 120° -->|                                
```

Die Verkettungsspannung (zwischen zwei Phasen) beträgt im Niederspannungsnetz 400 V, die Strangspannung (Phase gegen Neutralleiter) 230 V. Der Faktor zwischen beiden ist $\sqrt{3} \approx 1{,}732$.

#### Netzebenen

Das deutsche Stromnetz ist hierarchisch in **Spannungsebenen** gegliedert. Höhere Spannungen ermöglichen die verlustarme Übertragung großer Leistungen über weite Strecken (die Verluste sind proportional zum Quadrat des Stroms; bei gleicher Leistung reduziert eine höhere Spannung den Strom und damit die Verluste).

``` ascii Netzebenen des deutschen Stromnetzes
                                                                    
  +-------------------------------------------------------+        
  |  Höchstspannung (HöS): 380/220 kV                     |        
  |  Übertragungsnetz (TSO)                                |        
  |  Großkraftwerke, Offshore-Wind, Kuppelstellen          |        
  +-------------------------------------------------------+        
                          |                                         
                    Umspannwerk                                     
                          |                                         
  +-------------------------------------------------------+        
  |  Hochspannung (HS): 110 kV                             |        
  |  Regionale Verteilung, große Windparks                  |        
  |  Großindustrie                                         |        
  +-------------------------------------------------------+        
                          |                                         
                    Umspannwerk                                     
                          |                                         
  +-------------------------------------------------------+        
  |  Mittelspannung (MS): 10-30 kV                         |        
  |  Stadtwerke, mittelgroße PV-Parks, Gewerbe             |        
  +-------------------------------------------------------+        
                          |                                         
                    Trafostation                                    
                          |                                         
  +-------------------------------------------------------+        
  |  Niederspannung (NS): 400/230 V                        |        
  |  Haushalte, Kleingewerbe, PV-Dachanlagen               |        
  +-------------------------------------------------------+        
```

Die vier Netzebenen umfassen insgesamt ca. 1,8 Millionen Kilometer Leitungslänge in Deutschland. Die Übertragungsnetze (380/220 kV) werden von vier **Übertragungsnetzbetreibern** (*Transmission System Operators*, *TSO*) betrieben: 50Hertz, Amprion, TenneT und TransnetBW. Die Verteilnetze werden von über 800 **Verteilnetzbetreibern** (*Distribution System Operators*, *DSO*) betrieben, darunter große Regionalversorger und kommunale Stadtwerke.

#### Netzengpässe und Redispatch

Da das Netz nicht unbegrenzt Leistung transportieren kann, treten **Netzengpässe** auf – insbesondere auf den großen Nord-Süd-Trassen, die Windstrom aus Norddeutschland in die Verbrauchszentren im Süden transportieren. Wenn eine Leitung an ihre thermische Belastungsgrenze stößt, muss der Übertragungsnetzbetreiber **Redispatch** anordnen: Kraftwerke nördlich des Engpasses werden heruntergefahren, Kraftwerke südlich hochgefahren. Die Kosten für Redispatch betrugen in Deutschland 2022 über 4 Milliarden Euro – ein erheblicher volkswirtschaftlicher Aufwand, der den Netzausbaubedarf unterstreicht.

#### Hochspannungsgleichstromübertragung

Für den Transport großer Leistungen über weite Strecken und insbesondere als Seekabel bietet die **Hochspannungsgleichstromübertragung** (*HGÜ*, englisch *HVDC – High Voltage Direct Current*) Vorteile gegenüber der Drehstromübertragung:

- **Geringere Übertragungsverluste** auf langen Strecken (keine kapazitiven und induktiven Blindleistungsverluste).
- **Keine Stabilitätsprobleme** bei langen Leitungen (kein Synchronisationsproblem).
- **Seekabel realisierbar:** Drehstrom-Seekabel haben aufgrund hoher kapazitiver Ladeströme eine praktische Längengrenze von ca. 60–80 km; für HGÜ besteht diese Begrenzung nicht.

Die Umwandlung zwischen Dreh- und Gleichstrom erfolgt in **Konverterstationen** an beiden Enden der HGÜ-Strecke. Moderne Konverter basieren auf der *VSC*-Technologie (*Voltage Source Converter*) mit IGBTs (*Insulated Gate Bipolar Transistors*) und können Wirk- und Blindleistung unabhängig regeln. Ältere Thyristor-basierte Konverter (*LCC*, *Line Commutated Converter*) benötigen dagegen ein stabiles Wechselspannungsnetz an beiden Enden.

In Deutschland werden derzeit mehrere große HGÜ-Trassen gebaut (z. B. SuedLink, SuedOstLink), um Windstrom aus dem Norden zu den Lastzentren im Süden zu transportieren. International sind HGÜ-Verbindungen für die Anbindung von Offshore-Windparks (z. B. NordLink zwischen Norwegen und Deutschland) und für interkontinentale Verbindungen etabliert.

**Schalten von Gleichstromstrecken:**

Ein technisches Problem der HGÜ ist das **Schalten unter Last**: Gleichstrom hat keinen natürlichen Nulldurchgang wie Wechselstrom, was das Löschen von Lichtbögen in Leistungsschaltern erschwert. Für HGÜ-Netze mit Abzweigungen (*Multi-Terminal-HGÜ*) werden spezielle **DC-Leistungsschalter** benötigt, die derzeit noch eine technologische Herausforderung darstellen. Für Punkt-zu-Punkt-Verbindungen wird das Problem umgangen, indem die Konverterstationen die Leistung herunterregeln, bevor geschaltet wird.

Ordnen Sie die Spannungsebenen korrekt zu. Auf welcher Spannungsebene ist ein typischer Offshore-Windpark angeschlossen?

[( )] Niederspannung (400/230 V)
[( )] Mittelspannung (10–30 kV)
[(x)] Höchstspannung (380/220 kV), ggf. über HGÜ-Anbindung
[( )] Hochspannung (110 kV)
[[?]] Offshore-Windparks haben Leistungen von mehreren hundert MW und speisen über lange Seekabel ein.

> **Exkurs 2.3-E: Drehstromgrundlagen (vertiefend)**
>
> Dieser Exkurs richtet sich an Teilnehmende mit Interesse an den mathematischen Grundlagen des Drehstroms. Für das Verständnis der folgenden Kursmodule ist er nicht zwingend erforderlich und kann übersprungen werden.
>
> #### Zeigerdarstellung und Phasenbeziehungen
>
> In der Wechselstromtechnik werden sinusförmige Größen als **rotierende Zeiger** in der komplexen Ebene dargestellt. Eine Wechselspannung $u(t) = \hat{U} \cdot \sin(\omega t + \varphi)$ wird durch den Zeiger $\underline{U} = U \cdot e^{j\varphi}$ repräsentiert, wobei $U = \hat{U}/\sqrt{2}$ der Effektivwert ist. Im Drehstromsystem bilden die drei Phasenspannungen ein symmetrisches Zeigersystem, bei dem die Zeiger jeweils um 120° versetzt sind.
>
> #### Leistung im Drehstromsystem
>
> Die elektrische Leistung im Wechselstromsystem setzt sich aus drei Komponenten zusammen:
>
> - **Wirkleistung** $P$ (in W): Die tatsächlich in Nutzarbeit oder Wärme umgesetzte Leistung. $P = U \cdot I \cdot \cos\varphi$ (einphasig) bzw. $P = \sqrt{3} \cdot U_{verk} \cdot I \cdot \cos\varphi$ (Drehstrom).
>
> - **Blindleistung** $Q$ (in var): Leistung, die zwischen Erzeuger und Verbraucher pendelt, ohne Arbeit zu verrichten. Sie entsteht durch Phasenverschiebung zwischen Strom und Spannung, verursacht durch induktive Lasten (Motoren, Transformatoren: Strom eilt der Spannung nach) oder kapazitive Lasten (Kondensatoren, Kabel: Strom eilt voraus). $Q = U \cdot I \cdot \sin\varphi$.
>
> - **Scheinleistung** $S$ (in VA): Die geometrische Summe aus Wirk- und Blindleistung. $S = \sqrt{P^2 + Q^2} = U \cdot I$.
>
> Das **Leistungsdreieck** fasst diese Beziehungen zusammen:
>
> ``` ascii Leistungsdreieck
>                                                                     
>                      S (Scheinleistung, VA)                         
>                     /|                                              
>                    / |                                              
>                   /  |                                              
>                  /   |  Q (Blindleistung, var)                      
>                 /    |                                              
>                / φ   |                                              
>               +------+                                              
>            P (Wirkleistung, W)                                      
>                                                                     
>         cos φ = P / S  (Leistungsfaktor)                            
> ```
>
> Der **Leistungsfaktor** $\cos\varphi$ (auch *Power Factor*, *PF*) gibt an, welcher Anteil der Scheinleistung tatsächlich als Wirkleistung genutzt wird. Netzbetreiber fordern typischerweise $\cos\varphi > 0{,}9$, da Blindleistung die Leitungen belastet, ohne Nutzarbeit zu verrichten. Große Industriekunden müssen Blindleistung durch **Kompensationsanlagen** (Kondensatorbänke) ausgleichen – andernfalls drohen Strafzahlungen.
>
> #### Problematik bei Erdkabeln
>
> Erdkabel haben gegenüber Freileitungen eine wesentlich höhere **Kapazität pro Länge** (der Leiter ist von einer dünnen Isolierschicht umgeben, die wie ein Kondensator wirkt). Diese Kapazität erzeugt einen erheblichen **kapazitiven Ladestrom**, der die Übertragungskapazität für Wirkleistung reduziert. Bei Drehstrom-Erdkabeln auf Höchstspannungsebene (380 kV) wird der kapazitive Ladestrom so groß, dass bei Längen über ca. 60–80 km die gesamte Übertragungskapazität für Blindleistungskompensation aufgebraucht wird. Aus diesem Grund werden **Höchstspannungskabel** (sowohl Erdkabel als auch Seekabel) über große Distanzen bevorzugt als **HGÜ-Verbindungen** ausgeführt – Gleichstrom kennt keine kapazitiven Blindleistungsprobleme.
>
> Im Mittel- und Niederspannungsbereich hingegen werden Erdkabel standardmäßig eingesetzt (kurze Distanzen, geringere Spannungen). Hier ist der Spannungshaltungseffekt der Kabelkapazität sogar erwünscht, da Kabel in Schwachlastzeiten die Spannung stützen.
>
> #### Phasenschieberbetrieb
>
> Synchronmaschinen (z. B. große Generatoren in konventionellen Kraftwerken) können durch Anpassung ihrer **Erregung** gezielt Blindleistung aufnehmen oder abgeben, ohne dabei Wirkleistung zu erzeugen. Dieser Betriebsmodus wird als **Phasenschieberbetrieb** bezeichnet. Im Zuge der Energiewende und der Abschaltung großer konventioneller Kraftwerke gehen dem Netz Blindleistungsquellen verloren. Einige stillgelegte Kraftwerke werden daher als reine Phasenschieber weiterbetrieben – sie erzeugen keinen Strom, stabilisieren aber die Spannung im Netz.
>
> Moderne Wechselrichter von PV-Anlagen und Batteriespeichern können ebenfalls Blindleistung bereitstellen (*Q(U)*-Regelung) und so zur Spannungshaltung beitragen – ein zunehmend wichtiger Systembeitrag und eine potenzielle Funktion des Microgrid Controllers.
>
> Ein Motor hat eine Wirkleistungsaufnahme von 80 kW und einen Leistungsfaktor von cos φ = 0,8. Wie groß ist die Scheinleistung? (Antwort in kVA)
>
> [[ 100 ]]
> [[?]] S = P / cos φ = 80 kW / 0,8 = ?

#### Verteilnetz in Deutschland
https://www.vde.com/de/fnn/dokumente/karte-deutsches-hoechstspannungsnetz

### 2.4 Systemführung und Netzstabilität

Die **Systemführung** umfasst alle Maßnahmen, die notwendig sind, um den sicheren und stabilen Betrieb des Stromnetzes zu gewährleisten. Zwei zentrale Regelgrößen stehen dabei im Mittelpunkt: die **Frequenz** (systemweit einheitlich, Sollwert 50,000 Hz) und die **Spannung** (lokal unterschiedlich, abhängig von der Netzebene). Für den Microgrid Controller ist das Verständnis der Systemführung von hoher Relevanz, weil Batteriespeicher und steuerbare Lasten als Anbieter von **Systemdienstleistungen** (*SDL*) auf den Regelenergiemärkten Erlöse erzielen können.

#### Frequenzhaltung: Das Gleichgewicht zwischen Erzeugung und Last

Die Netzfrequenz ist ein unmittelbarer Indikator für das Gleichgewicht zwischen eingespeister und entnommener Leistung im Verbundnetz. Wird mehr Leistung entnommen als eingespeist, sinkt die Frequenz; wird mehr eingespeist als entnommen, steigt sie. Die zulässige Abweichung beträgt im Normalbetrieb nur ±0,2 Hz – ein extrem enges Band angesichts eines Netzes mit hunderten Gigawatt Last.

Die Frequenzhaltung erfolgt in mehreren zeitlich gestaffelten Stufen:

``` ascii Zeitliche Staffelung der Frequenzregelung
                                                                    
  Leistung ^                                                        
           |                                                        
           |  Momentan-  Primär-    Sekundär-     Tertiär-          
           |  reserve    regelung   regelung      regelung          
           |                                                        
           |  |<-->|                                                 
           |    |<------>|                                           
           |              |<------------>|                           
           |                              |<--------------->|       
           +--+---+------+---------+-----+----------+------+--->    
           0  0,5  5     30        5     15         60     min      
              s    s     s        min    min        min              
```

**Momentanreserve (*Inertia*):**

In den ersten Sekunden nach einer Störung reagiert das System rein physikalisch: Die in den rotierenden Massen der Synchrongeneratoren (Turbinen, Generatoren) gespeicherte kinetische Energie wird freigesetzt oder aufgenommen. Diese **Schwungmasse** (*Inertia*) bremst die Frequenzänderung und gibt den Regelungssystemen Zeit, einzugreifen. Die in einer rotierenden Masse gespeicherte kinetische Energie beträgt:

$$E_{kin} = \frac{1}{2} \cdot J \cdot \omega^2$$

mit dem Trägheitsmoment $J$ und der Winkelgeschwindigkeit $\omega = 2\pi f$. Wenn die Frequenz sinkt (z. B. weil ein Kraftwerk ausfällt), wird kinetische Energie aus den Rotoren in das Netz eingespeist – die Generatoren werden langsamer, aber sie stützen dabei die Frequenz.

**Primärregelung (*Frequency Containment Reserve*, *FCR*):**

Innerhalb von 30 Sekunden muss die Primärregelung aktiviert sein. Alle am Primärregelmarkt teilnehmenden Kraftwerke und Speicher ändern automatisch ihre Leistung proportional zur Frequenzabweichung (Statik-Kennlinie). Die Primärregelung stabilisiert die Frequenz, bringt sie aber nicht auf den Sollwert zurück – es bleibt eine stationäre Abweichung.

**Sekundärregelung (*Automatic Frequency Restoration Reserve*, *aFRR*):**

Die Sekundärregelung wird vom Übertragungsnetzbetreiber automatisch über einen zentralen Regler aktiviert. Sie gleicht die verbleibende Frequenzabweichung innerhalb von 5–15 Minuten vollständig aus und löst die Primärregelung ab.

**Tertiärregelung / Minutenreserve (*Manual Frequency Restoration Reserve*, *mFRR*):**

Die Minutenreserve wird manuell aktiviert und löst die Sekundärregelung ab. Sie steht innerhalb von 15 Minuten zur Verfügung und wird bei länger anhaltenden Leistungsungleichgewichten eingesetzt.

#### Bilanzkreismanagement

Das deutsche Stromsystem ist in **Bilanzkreise** gegliedert – virtuelle Konten, in denen ein **Bilanzkreisverantwortlicher** (*BKV*) dafür sorgt, dass Einspeisung und Entnahme in seinem Bilanzkreis über jede Viertelstunde ausgeglichen sind. Weicht die tatsächliche Bilanz von der prognostizierten ab, muss der BKV **Ausgleichsenergie** (*Imbalance Settlement*) bezahlen oder erhält eine Vergütung – je nachdem, ob seine Abweichung systemschädlich oder systemdienlich war. Das Ausgleichsenergiepreissystem setzt damit finanzielle Anreize für möglichst genaue Prognosen und ausgeglichene Fahrpläne.

#### Systemdienstleistungen

**Systemdienstleistungen** (*SDL*, englisch *Ancillary Services*) sind die Leistungen, die notwendig sind, um den sicheren Netzbetrieb zu gewährleisten. Sie umfassen:

- **Frequenzhaltung:** Bereitstellung von Primär-, Sekundär- und Tertiärregelleistung (siehe oben).

- **Spannungshaltung:** Bereitstellung von Blindleistung zur Aufrechterhaltung der Spannung in allen Netzebenen. Traditionell durch Synchrongeneratoren, Kompensationsanlagen und Transformatoren mit Stufenschaltern; zunehmend auch durch Wechselrichter von PV-Anlagen und Batteriespeichern.

- **Versorgungswiederaufbau (*Schwarzstart*):** Fähigkeit bestimmter Kraftwerke, ohne externe Stromversorgung hochzufahren und das Netz nach einem vollständigen Zusammenbruch (*Blackout*) schrittweise wieder aufzubauen.

- **Betriebsführung:** Einsatzplanung, Engpassmanagement, Redispatch.

Für **Batteriespeicher** und den **Microgrid Controller** sind Systemdienstleistungen in doppelter Hinsicht relevant: Erstens können Batteriespeicher aufgrund ihrer extrem schnellen Reaktionszeit (Millisekunden) hervorragend Primärregelleistung (*FCR*) bereitstellen und daraus Erlöse erzielen. Zweitens muss der Microgrid Controller diese Erlösmöglichkeiten gegen andere Betriebsstrategien (z. B. Eigenverbrauchsoptimierung, Arbitrage) abwägen und die optimale Kombination wählen.

#### N-1-Kriterium

Das **N-1-Kriterium** ist ein fundamentaler Grundsatz der Netzsicherheit: Das Netz muss so betrieben werden, dass der Ausfall eines beliebigen Betriebsmittels (Leitung, Transformator, Kraftwerk) ohne Versorgungsunterbrechung beherrscht werden kann. Praktisch bedeutet dies, dass Leitungen nie vollständig ausgelastet werden dürfen – es muss stets Reservekapazität für den Ausfall einer parallelen Leitung vorgehalten werden.

#### Auswirkungen der Energiewende auf die Systemstabilität

Die Energiewende verändert die Systemführung grundlegend:

- **Sinkende Schwungmasse:** PV-Anlagen und moderne Windkraftanlagen speisen über Wechselrichter ein und sind vom Netz durch Leistungselektronik entkoppelt – sie stellen keine natürliche Schwungmasse bereit (*Inertia-Problem*). Dadurch ändert sich die Frequenz bei Störungen schneller, was höhere Anforderungen an die Regelgeschwindigkeit stellt. Abhilfe können **synthetische Inertia** (Wechselrichter simulieren das Verhalten einer rotierenden Masse) und schnelle Batteriespeicher bieten.

- **Dezentrale Einspeisung:** Immer mehr Erzeugung findet in den Verteilnetzen statt (PV-Dachanlagen, kleine Windparks), während die Systemführung traditionell auf das Übertragungsnetz ausgerichtet ist. Die Koordination zwischen *TSO* und *DSO* wird komplexer.

- **Volatile Einspeisung:** Die Prognoseunsicherheit steigt, Bilanzkreisabweichungen werden häufiger, der Regelenergiebedarf verändert sich qualitativ (schnellere, flexiblere Produkte werden benötigt).

- **Neue Akteure:** Batteriespeicher, Elektrolyseure, Wärmepumpen und Ladeinfrastruktur für E-Mobilität werden zu aktiven Teilnehmern der Systemführung – genau das Umfeld, in dem der Microgrid Controller operiert.

Welche Aussagen zur Systemführung und Netzstabilität sind korrekt?

- [[x]] Die Netzfrequenz sinkt, wenn mehr Leistung entnommen als eingespeist wird.
- [[ ]] Die Sekundärregelung muss innerhalb von 5 Sekunden aktiviert sein.
- [[x]] Batteriespeicher können aufgrund ihrer schnellen Reaktionszeit hervorragend Primärregelleistung bereitstellen.
- [[x]] Das N-1-Kriterium verlangt, dass der Ausfall eines beliebigen Betriebsmittels beherrscht werden kann.
- [[ ]] PV-Anlagen mit Wechselrichtern tragen automatisch zur Schwungmasse des Netzes bei.
- [[x]] Sinkende Schwungmasse durch den Wegfall konventioneller Kraftwerke ist eine Herausforderung der Energiewende.
[[?]] Unterscheiden Sie zwischen der natürlichen Schwungmasse rotierender Maschinen und der elektronisch entkoppelten Einspeisung über Wechselrichter.

Die Momentanreserve eines Synchrongenerators basiert auf seiner rotierenden Masse. Berechnen Sie die gespeicherte kinetische Energie eines Generators mit einem Trägheitsmoment von $J = 20.000\,\text{kg·m}^2$ bei einer Drehzahl von $n = 3.000\,\text{min}^{-1}$ (entspricht 50 Hz bei einem zweipoligen Generator). Geben Sie das Ergebnis in MJ an, gerundet auf ganze MJ.

[[ 987 ]]
[[?]] Rechnen Sie zunächst die Drehzahl in rad/s um: $\omega = 2\pi \cdot n/60$. Dann $E = \frac{1}{2} J \omega^2$. Bei $n = 3.000\,\text{min}^{-1}$ ergibt sich $\omega \approx 314{,}16\,\text{rad/s}$ und $E \approx 986{,}96\,\text{MJ} \approx 987\,\text{MJ}$.

**Diskussionsimpuls:** Welche Rolle kann ein Batteriespeicher bei der Frequenzhaltung spielen? Ist die Bereitstellung von Primärregelleistung für Ihre Kunden wirtschaftlich interessant – und welche Anforderungen stellt das an den Microgrid Controller?

### Zusammenfassung Modul 2

Modul 2 hat die technische Seite des Stromversorgungssystems behandelt – von der Erzeugung über den Transport bis zur Systemführung. Die wichtigsten Erkenntnisse:

- **Konventionelle Kraftwerke** liefern gesicherte Leistung und Systemdienstleistungen, werden aber zunehmend durch erneuerbare Energien und Speicher ersetzt. GuD-Kraftwerke und KWK-Anlagen bleiben als flexible Ergänzung relevant.

- **Photovoltaik und Windkraft** sind die tragenden Säulen der Energiewende, stellen das System aber vor Herausforderungen durch ihre **Volatilität**: Residuallastschwankungen, Überschüsse und das *Inertia*-Problem.

- Das **Drehstromnetz** ist hierarchisch in Spannungsebenen gegliedert. HGÜ-Verbindungen ergänzen das Drehstromnetz für den Langstreckentransport und die Anbindung von Offshore-Windparks.

- Die **Systemführung** muss Frequenz und Spannung im engen Toleranzband halten. Batteriespeicher können hier als schnelle Regelenergielieferanten einen wertvollen Beitrag leisten – ein zentrales Geschäftsfeld für den Microgrid Controller.

Diese Grundlagen bilden die Voraussetzung für die folgenden Module: Modul 3 vertieft die Speichertechnologien, Modul 4 die Energiemärkte, auf denen Erzeugung, Speicherung und Systemdienstleistungen gehandelt werden.

[^quaschning]: Quaschning, V.: *Regenerative Energiesysteme.* Hanser Verlag. (Standardwerk zu erneuerbaren Energien; aktuelle Auflage vor Verwendung prüfen.)
[^bnetza]: Bundesnetzagentur (BNetzA): Veröffentlichungen zu Netzregulierung, Redispatch, Bilanzkreismanagement, Monitoringberichte. https://www.bundesnetzagentur.de
[^entsoe]: ENTSO-E: Daten und Berichte zum europäischen Übertragungsnetz, Systemführung. https://www.entsoe.eu
[^bmwk]: Bundesministerium für Wirtschaft und Klimaschutz (BMWK): Kraftwerksstrategie, EEG, Nationale Wasserstoffstrategie. https://www.bmwk.de
