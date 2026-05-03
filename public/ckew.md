<!--
author:    Peter Vennemann
email:     vennemann@fh-muenster.de
version:   0.3.0
date:      02.04.2026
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

Die Energieversorgung, und in besonderem Maß die **Stromversorgung**, ist Lebensnerv der modernen Gesellschaft, ohne die zivilisiertes Leben nicht mehr vorstellbar ist.

![](./fig/logo.svg)

{{1}}
*****
In diesem Kurs verstehen wir die wesentlichen physikalischen, thermodynamischen, technischen und wirtschaftlichen Grundlagen unserer Energieversorgung mit Fokus auf das Stromversorgungssystem. Wir werden aktuelle Entwicklungen einordnen und künftige Entwicklungen bewerten können.

Den Schwerpunkt bilden **konzeptionell dauerhafte** Grundlagen: ökonomische Prinzipien, Marktmechanismen, energiepolitische Rahmenbedingungen und die Struktur zentraler Energiemärkte. Tagesaktuelle Entwicklungen werden anhand dieser Konzepte bewertbar und Implikationen, z. B. für Siemens Produkte, ableitbar.

[PDF-Version des Kursmaterials herunterladen](...)
*****

{{2}}
*****
**Was sind Ihre konkreten Erwartungen an diese Veranstaltung?**

[[___ ___ ___]]

*****

{{3}}
*****
**Anlass**

Unsere Energieversorgung wird **elektrisch dominiert**, **vernetzt** und **bidirektional**. Die Komponenten

- beeinflussen sich gegenseitig,
- erfordern ständig Entscheidungen und
- bieten permanent Optimierungspotenzial.

![](./fig/rm_esym_traditionell.svg "Vor der Transformation waren Energiesysteme stark in Sparten oder Sektoren getrennt. Fossile Energiequellen dominierten. Optimierungsgrößen waren monetärer Art.")
![](./fig/rm_esym_transformiert.svg "Transformierte Energiesysteme sind stark vernetzt, regenerativ und vorwiegend elektrisch.")
*****

{{4}}
Die Entwicklung **zentraler Regelkomponenten** erfordert ein Grundverständnis der Eigenschaften der beteiligten Technologien.

{{5}}
*****
**Geplante Lernziele:**

- physikalische Begriffe wie Energie, Arbeit, Exergie, Entropie, Leistung, Wirkungsgrad und thermodynamische Grenzen korrekt erklären und Größenordnungen einordnen
*****

{{6}}
- wichtige Stromerzeugungstechnologien – konventionell und regenerativ, Vor- und Nachteile kennen

{{7}}
- Aufbau und die Funktionsweise des deutschen Stromversorgungssystems (Erzeugung, Transport, Verteilung, Speicherung) beschreiben

{{8}}
- Funktionsweise der wichtigsten Energiemärkte (Spotmarkt, Terminmarkt, Regelenergiemarkt) und energiewirtschaftlicher Konzepte (*Merit-Order*, *LCOE*, Grenzkostenprinzip, Emissionshandel) verstehen

{{9}}
- wichtige Speichertechnologien (Pumpspeicher, Druckluftspeicher, Batteriespeicher, Wasserstoff, *Power-to-X*, Carnot-Batterie) beschreiben und typische Einsatzbereiche ableiten

{{10}}
- Zukunftsthemen wie Sektorkopplung, Dezentralisierung, *Demand-Side-Management*, *Energy Sharing* und den Einsatz von KI im Energiesystem diskutieren

{{11}}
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

#### All Electric Society und Sektorenkopplung

**Pre-Transformation**

![](./fig/rm_esym_traditionell.svg "Vor der Transformation waren Energiesysteme stark in Sparten oder Sektoren getrennt. Fossile Energiequellen dominierten. Optimierungsgrößen waren monetärer Art.")

{{1}}
*****
Das Energieversorgungssystem gegen Ende des 20. Jahrhunderts zeichnet sich aus durch

* ausgeprägte **Energiesektoren**,
* **unidirektionalen** Energiefluss,
* **zentrale** Großkraftwerke,
* Dominanz **fossiler** Primärenergienutzung, und
* **monetäre** Optimierung.
*****

{{2}}
*****
**Pre-Transformations-Planung**

Strom- und Wärmeversorgung für Quartiere oder größere Liegenschaften:

* **Stromversorgung**: Netzanschluss, Dimensionierung von Querschnitten und Schutzeinrichtungen, eventuell Notstromversorgung
* **Wärmeversorgung**: Wahl eines oder mehrerer fossiler Energieträger, Dimensionierung der Wärmeerzeuger nach **Norm-Heizlast**, Speicherdimensionierung aus Erfahrung.
*****

{{3}}
*****
**Post-Transformation**

![](./fig/rm_esym_transformiert.svg "Transformierte Energiesysteme sind stark vernetzt, regenerativ und vorwiegend elektrisch.")
*****

{{4}}
*****
Die Transformation unseres Energieversorgungssystems ist gekennzeichnet durch

* hohe **Vernetzung** und **Kopplung** der Energiesektoren,
* **bidirektionale** Energieflüsse,
* Technologie**vielfalt** und **dezentrale** Strukturen,
* Dominanz **elektrischer** Systeme und
* neben monetärer Optimierung Minimierung von **Emissionen** als Zielgröße.
*****

{{5}}
*****
Weitere Zielgrößen können sein

* Unabhängigkeit von bestimmten Staaten,

* Preisstabilität und Prognosesicherheit,

* LCA (*Life Cycle Analysis*)-Kenngrößen.
*****

{{6}}
*****
Konsumenten werden zu Produzenten, sogenannten »**Prosumern**«, die an Energiemäkten als Anbieter auftreten. **Lokale Energiemärkte** können sich bilden. **Digitalisierung** erhält eine hohe Priorität.
*****

{{7}}
*****
**Post-Transformation-Planung**

* Sektorenkopplung

  - Systeme beeinflussen sich gegenseitig
  - gemeinsame Planung von Wärme- und Stromversorgung

* Technologievielfalt

  - viele Kombinationsmöglichkeiten
  - bidirektionale Energieflüsse
  - hohe Systemkomplexität

* Multikriterielle Bewertung

  - Kosten
  - Emissionen
  - Unabhängigkeit
  - Stabilität
*****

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
{{9}}
- Künftige Energieversorgungssystme sind **elektrisch dominiert**, **vernetzt**, und **bidirektional**.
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

### 2.2 Biogene Brennstoffe

Im Kontext der Energiewende und der Treibhausgasminderung gewinnt der Einsatz **biogener Brennstoffe** an Bedeutung.

#### Überblick

Biogene Brennstoffe lassen sich nach ihrem Aggregatzustand und ihrer Herkunft systematisieren:

``` ascii Systematik biogener Brennstoffe.
          
                             Biogene Brennstoffe
                                       |
             +-------------------------+-------------------------------+
             |                         |                               |
            Gase                 Flüssigkeiten                     Feststoffe
             |                         |                               |
     +-------+--------+           +----+----+              +-----------+---------+
     |       |        |           |         |              |           |         |
  Biogas Biomethan Holzgas   Pflanzenöl Bioethanol   Holzpellets Hackschnitzel Stroh

```

##### Gasförmige biogene Brennstoffe

{{1}}
*****
- **Biogas** entsteht durch anaerobe Vergärung organischer Substrate (Gülle, Energiepflanzen, Bioabfälle) und besteht typischerweise zu 
   
  + 50–65 % aus Methan (CH₄) und zu 
  + 35–50 % aus Kohlendioxid (CO₂), 
  + ergänzt durch Spurenbestandteile wie Schwefelwasserstoff (H₂S), Ammoniak (NH₃) und Wasserdampf.

  Biogas ist der mit Abstand am häufigsten eingesetzte biogene Brennstoff in KWK-Anlagen, insbesondere in Kombination mit BHKW.
*****

{{2}}
- **Biomethan** ist aufbereitetes Biogas, das auf Erdgasqualität gereinigt wurde (CH₄-Anteil > 96 %). Es kann direkt in das Erdgasnetz eingespeist und an beliebiger Stelle in KWK-Anlagen genutzt werden. Die Aufbereitung umfasst die Entfernung von CO₂, H₂S, Wasser und Spurenstoffen.

{{3}}
*****
- **Holzgas** wird durch thermochemische Vergasung von Holz oder Holzresten erzeugt. Es enthält

  + Wasserstoff (H₂), 
  + Kohlenmonoxid (CO), 
  + Methan (CH₄) und 
  + Kohlendioxid (CO₂). 
  
  Holzgas hat einen deutlich niedrigeren Heizwert als Erdgas und erfordert spezielle motorische Anpassungen.
*****

##### Flüssige biogene Brennstoffe

{{1}}
- **Pflanzenöl** (z. B. Rapsöl oder Palmöl) kann in modifizierten Zündstrahlmotoren oder Dieselmotoren eingesetzt werden. Die höhere Viskosität und das abweichende Verbrennungsverhalten erfordern angepasste Einspritzsysteme und Vorwärmung.

{{2}}
- **Bioethanol** wird aus zucker- oder stärkehaltigen Pflanzen gewonnen und kann in Ottomotoren eingesetzt werden. Die KWK-Nutzung ist jedoch selten, da Bioethanol vorwiegend im Verkehrssektor eingesetzt wird.


##### Feste biogene Brennstoffe

{{1}}
- **Holzpellets und Holzhackschnitzel** werden

  + in Dampfkesseln verbrannt, die einen Dampfturbinenprozess speisen, oder 
  + in Stirling-Motoren mit externer Verbrennung eingesetzt.

{{2}}
- **Stroh** und andere landwirtschaftliche Reststoffe können in Dampferzeugern verbrannt werden, stellen aber hohe Anforderungen an die Feuerungstechnik (Aschegehalt, Korrosion, Emissionen).

{{3}}
*****
- Es stehen integrierte **Holzvergaser-BHKW** zur Verfügung, die mit Holzhackschnitzeln oder Holzpellets betrieben werden können.

![](./fig/SpannerHolzBHKW.png "Hackschnitzel-BHKW der Firma Spanner, heute Re²[^re2]. Abbildung: Spanner GmbH (nicht mehr verfügbar) mit ergänzter Beschriftung.")
![](./fig/Burkhardt-V3.90-Materialfuss.jpg "Holzpelletvergaser mit BHKW der Firma Burkhardt[^bhd].")
![](./fig/FroelingBHKW.png "Holzvergaser BHKW der Firma Fröling mit einer elektrischen Leistung von 46 bis 56 kW[^frl].")
*****

{{4}}
*****
Die Vergasung der Hackschnitzel oder Pellets erfolgt mittels **Pyrolyse**. Die Anlagen werden meist im Wirbelschichtverfahren durchströmt.

1. Die Vergasung setzt bei einer Temperatur von etwa 200 °C ein. 
2. Bei 500 °C werden auch die weniger flüchtigen Stoffe wie Teer zersetzt. 
3. Unter Luftzufuhr wird ein Teil der Produkte verbrannt. Die Temperatur steigt auf 1200 °C.
4. Der Wasserdampf aus der Restfeuchte des Holzes bildet mit dem Kohlendioxid aus der Verbrennung Wasserstoff und Kohlenmonoxid. 
5. Danach wird das Gas gekühlt und gefiltert dem BHKW zugeführt. 
6. Filterstäube werden über eine Schleuse nach außen gefördert.
*****

[^re2]: [https://re2.energy/de/kwk-anlagen/uebersicht-kwk-anlagen](https://re2.energy/de/kwk-anlagen/uebersicht-kwk-anlagen) 
[^bhd]: [https://burkhardt-gruppe.de/de/energietechnik/kwk-mit-holz/](https://burkhardt-gruppe.de/de/energietechnik/kwk-mit-holz/)
[^frl]:[https://www.froeling.com/de-de/produkte/waerme-und-strom/](https://www.froeling.com/de-de/produkte/waerme-und-strom/)

#### Technische Herausforderungen

Der Einsatz biogener Brennstoffe in KWK-Anlagen bringt gegenüber dem Erdgasbetrieb spezifische technische Anforderungen mit sich. Die folgende Übersicht fasst die wichtigsten Aspekte zusammen:

{{1}}
*****
**Gasqualität und Gasaufbereitung:**

Biogas enthält neben Methan signifikante Anteile an CO₂, Wasserdampf und Spurengasen. Besonders problematisch ist **Schwefelwasserstoff (H₂S)**, der in Konzentrationen von 100–5.000 ppm vorliegen kann. H₂S ist korrosiv und bildet bei der Verbrennung Schwefeldioxid (SO₂). Eine **Gasreinigung** (Entschwefelung) ist daher obligatorisch, um Motorschäden und erhöhte Abgasemissionen zu vermeiden. Gängige Verfahren sind die biologische Entschwefelung (Lufteindosierung in den Fermenter), die adsorptive Entschwefelung (Aktivkohle) und die Gaswäsche.[^fnr_bgas]

Der niedrigere Methangehalt im Vergleich zu Erdgas führt zu einem **geringeren volumetrischen Heizwert**. Dies bedeutet, dass für die gleiche Brennstoffleistung ein größerer Volumenstrom durch den Motor geführt werden muss, was Anpassungen an der Gemischbildung und der Motorsteuerung erfordert.
*****

{{2}}
*****
**Korrosion und Verschleiß:**

Neben H₂S können auch **Siloxane** (siliziumorganische Verbindungen, insbesondere bei Klärgas und Deponiegas) erhebliche Schäden verursachen.[^fnr_bgas] Siloxane verbrennen zu Siliziumdioxid (SiO₂), das sich als harte Ablagerung auf Kolben, Ventilen und Zylinderköpfen niederschlägt und zu erhöhtem Verschleiß führt. Eine Siloxanentfernung durch Aktivkohleadsorption ist bei entsprechenden Gasquellen unerlässlich.

Bei festen Biobrennstoffen ist die **Hochtemperaturkorrosion** im Dampferzeuger eine zentrale Herausforderung. Insbesondere Stroh und andere halmgutartige Brennstoffe enthalten hohe Kalium- und Chlorgehalte, die bei der Verbrennung Alkalichloride bilden. Diese verursachen Belagsbildung und Korrosion an den Wärmetauscherflächen des Dampferzeugers.
*****

{{3}}
*****
**Emissionen:**

Die Verbrennung biogener Brennstoffe erzeugt neben CO₂ und Wasser auch **Stickoxide (NOₓ)**, **Kohlenmonoxid (CO)** und – je nach Brennstoff – **Staub und Feinstaub** (insbesondere bei Feststoffen). Die Emissionsgrenzwerte der TA Luft und der 44. BImSchV gelten unabhängig vom Brennstoff. Biogasmotoren erfordern häufig eine **Abgasnachbehandlung** (Oxidationskatalysator, SCR-Katalysator), um die Grenzwerte einzuhalten.

Formaldehyd (HCHO) ist ein spezifisches Emissionsproblem von Biogasmotoren, das durch den Formaldehydgehalt im Rohgas und durch unvollständige Verbrennung entsteht. Seit der Verschärfung der Grenzwerte durch die 44. BImSchV ist eine Formaldehydminderung (z. B. durch Oxidationskatalysatoren) in vielen Anlagen erforderlich.
*****

{{4}}
*****
**Zusammenfassung der technischen Herausforderungen:**

| Herausforderung           | Biogene Brennstoffe | Gegenmaßnahme                             |
|---------------------------|---------------------|-------------------------------------------|
| Schwefelwasserstoff (H₂S) | Biogas, Klärgas     | Entschwefelung (biologisch, adsorptiv)    |
| Siloxane                  | Klärgas, Deponiegas | Aktivkohleadsorption                      |
| Niedriger Heizwert        | Biogas, Holzgas     | Anpassung Gemischbildung, Motorregelung   |
| Hochtemperaturkorrosion   | Stroh, Halmgut      | Werkstoffwahl, niedrige Dampftemperaturen |
| Formaldehydemissionen     | Biogasmotoren       | Oxidationskatalysator                     |
| Staub und Feinstaub       | Holz, Stroh         | Elektrofilter, Gewebefilter               |
*****

[^fnr_bgas]: [FNR Leitfaden Biogasaufbereitung und -einspeisung](https://mediathek.fnr.de/leitfaden-biogasaufbereitung-und-einspeisung.html)

#### Biogasanlagen in Deutschland

Das BHKW mit Gasmotor ist mit großem Abstand die dominierende Technologie für die Verstromung von Biogas in Deutschland. Nach Angaben der Fachagentur Nachwachsende Rohstoffe (FNR) waren 2025 in Deutschland rund 8 300 Biogasanlagen in Betrieb, deren Biomethanproduktion zu etwa 70 % in BHKW zur Stromerzeugung eingesetzt wird.[^fnr_basisd]

![](./fig/fnr_biogasstandorte.png "Stromerzeugungskapazität aus Biogas[^fnr_basisd].")
![](./fig/fnr_biomethanvermarktung.png "Verwendung von Biomethan.[^fnr_basisd]")

[^fnr_basisd]: [FNR Basisdaten Bioenergie.](https://mediathek.fnr.de/basisdaten-bioenergie.html)

#### Ökologische Herausforderungen

Wegen ihres **geschlossenen Kohlenstoffkreislaufs** gelten biogene Brennstoffe zunächst als treibhausgasneutral. Folgende Ursachen führen jedoch zu Treibhausgasemissionen:

- Verbrauch von Diesel für landwirtschaftliche Maschinen
- Energieaufwand für die Herstellung von Dünge- und Pflanzenschutzmitteln
- Lachgasemissionen infolge stickstoffhaltiger Dünger
- Methanemissionen durch die Gülle- und Mistlagerung, Gärrestelagerung und Undichtigkeiten von Biogasanlagen
- Indirect Land Use Change Effect (ILUC)

{{1}}
*****
Ohne ILUC ergeben sich nach IFEU[^ifeu_2016] im Vergleich zu zwei anderen Quellen je nach Einsatzstoff folgende Treibhausgasemissionen (in g CO₂-Äquivalent pro MJ):

| Einsatzstoff | BioEm | JRC2014 | GEMIS |
|--------------|-------|---------|-------|
| Mais         | 29.5  | 22.4    | 31.5  |
| Gülle        | 11.9  | 7.2     | 9.5   |
| Bioabfall    | 14.0  | 8.7     | 4.5   |

Zum Vergleich: Die direkten, heizwertbezogenen Emissionen von Erdgas (ohne Vorkette) betragen 55.6 g CO₂-Äquivalent pro MJ[^uba_thg_org].
*****

{{2}}
Werden auf Flächen, die zuvor für die Produktion von **Nahrungs- oder Futtermitteln** verwendet wurden, für den Anbau von Energiepflanzen genutzt, so kann bei unveränderter Nachfrage davon ausgegangen werden, dass landwirtschaftliche Flächen im globalen Kontext ausgedehnt werden. Geschieht das in Gebieten mit hohem Kohlenstoffbestand wie Wäldern, Feuchtgebieten oder Mooren, so können zusätzliche Treibhausgasemissionen entstehen. Man spricht vom **Indirect Land Use Change Effect (ILUC)**.

{{3}}
*****
Nach EU Richtlinie 2018/2001, Anhang VIII[^eu_2018_2001], sind die folgenden Emissionen (g CO₂-Äquivalent pro MJ) für den ILUC anzusetzen:

| Rohstoffgruppe                        | Mittelwert | Bandbreite |
|---------------------------------------|------------|------------|
| Kulturpflanzen mit hohem Stärkegehalt | 12         | 8 bis 16   |
| Zuckerpflanzen                        | 13         | 4 bis 17   |
| Ölpflanzen                            | 55         | 33 bis 66  |

*****

[^ifeu_2016]: Aktualisierung der Eingangsdaten und Emissionsbilanzen wesentlicher biogener Energienutzungspfade (BioEm). [https://www.ifeu.de/projekt/bioem-aktualisierung-der-emissionsbilanzen-von-bioenergie/](https://www.ifeu.de/projekt/bioem-aktualisierung-der-emissionsbilanzen-von-bioenergie/)
[^uba_thg_org]: [https://www.umweltbundesamt.de/themen/wirtschaft-konsum/wirtschaft-umwelt/umwelt-energiemanagement/emissionsfaktoren-zur-treibhausgasbilanzierung-von](https://www.umweltbundesamt.de/themen/wirtschaft-konsum/wirtschaft-umwelt/umwelt-energiemanagement/emissionsfaktoren-zur-treibhausgasbilanzierung-von)
[^eu_2018_2001]: EU Richtlinie 2018/2001 zur Förderung der Nutzung von Energie aus erneuerbaren Quellen. Anhang VIII. [http://data.europa.eu/eli/dir/2018/2001/oj](http://data.europa.eu/eli/dir/2018/2001/oj)

### 2.3 Regenerative Stromerzeugung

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


#### Solarthermie

Die **Solarthermie** (*Concentrating Solar Power*, *CSP*) nutzt 

{{1}}
- **konzentrierte Solarstrahlung** zur Erzeugung von Hochtemperaturwärme, die über einen 
{{2}}
- **konventionellen thermischen Kreisprozess** einen Generator antreibt. 
{{3}}
- CSP-Kraftwerke benötigen einen hohen Anteil an **Direktnormalstrahlung** (*DNI*, *Direct Normal Irradiance*) und sind daher 
{{4}}
- eher in Regionen mit hoher Sonneneinstrahlung sinnvoll – typischerweise im **Sonnengürtel zwischen dem 15. und 40. Breitengrad**.
{{5}}
- Im Gegensatz zur Kombination PV – Wärmepumpe, kann die CSP auch **Hochtemperatur-Prozesswärme** liefern.
{{6}}
- Interessant ist die Technologie auch im **Verbundeinsatz** (Hybridbetrieb), z. B. mit biogenen Brennstoffen.

##### Konzentrationsprinzipien

CSP-Technologien lassen sich nach der Art der optischen Konzentration in 

- **linienfokussierende** (Parabolrinnen, Fresnel-Kollektoren) und 
- **punktfokussierende** (Heliostaten, Parabolspiegel) Systeme einteilen.

![](./fig/elkelawy2025.png "CSP Technologien nach Elkelawy[^elkelawy2025].")

{{1}}
*****
**Parabolrinnenkraftwerke** sind die am weitesten verbreitete CSP-Technologie. Parabolisch gekrümmte Spiegel fokussieren die Strahlung auf ein **Absorberrohr** in der Brennlinie, durch das ein Wärmeträgermedium (Thermalöl bei ca. 400 °C oder Salzschmelze bei bis zu 560 °C) strömt. Die Spiegel werden einachsig der Sonne nachgeführt.

Die weltweit ersten kommerziellen Großanlagen waren die **SEGS-Kraftwerke** (*Solar Energy Generating Systems*) in der Mojave-Wüste bei Daggett/Kramer Junction, Kalifornien (1985–1991, insgesamt 354 MW).
*****

{{2}}
**Fresnel-Kollektoren** verwenden Reihen flacher, leicht geneigter Spiegel, die das Sonnenlicht auf ein feststehend montiertes Absorberrohr oberhalb der Spiegelebene fokussieren. Der Aufbau ist konstruktiv einfacher und kostengünstiger als bei Parabolrinnen, erreicht aber geringere Konzentrationsfaktoren und Temperaturen.

{{3}}
**Solarturmkraftwerke** verwenden ein Feld von einzeln nachgeführten Spiegeln (**Heliostaten**), die das Sonnenlicht auf einen zentralen **Receiver** an der Spitze eines Turms fokussieren. Die Konzentrationsfaktoren sind sehr hoch (bis über 1.000 Sonnen), wodurch Temperaturen von 600–1.000 °C erreicht werden. Als Wärmeträger dienen Salzschmelzen, Luft oder Keramikpartikel.

{{4}}
![](https://upload.wikimedia.org/wikipedia/commons/thumb/3/3d/Gemasolar_Thermosolar_Plant_1.jpg/1280px-Gemasolar_Thermosolar_Plant_1.jpg "The Gemasolar power plant in 2021 (Foto: Wikimedia contributor kallerna.)")
Ein Beispiel ist **Gemasolar** bei Sevilla, Spanien (20 MW, in Betrieb seit 2011), das mit einem Salzschmelze-Speicher von 15 Stunden Kapazität auch nachts und bei Bewölkung Strom erzeugen kann. Das Projekt **Andasol** in der Provinz Granada, Spanien (3 × 50 MW Parabolrinne, 2008–2011) war eines der ersten europäischen CSP-Großkraftwerke mit thermischem Speicher (ca. 7,5 Stunden).

{{5}}
**Dish-Stirling-Systeme** bestehen aus einem parabolischen Konzentrator, der das Sonnenlicht auf einen Brennpunkt fokussiert, in dem ein **Stirlingmotor** mit angekoppeltem Generator sitzt. Sie erreichen die höchsten solaren Wirkungsgrade (bis ca. 30 %), konnten sich wegen hoher spezifischer Kosten und kleiner Leistungen (10–50 kW pro Einheit) bisher aber nicht durchsetzen.

[^elkelawy2025]: Elkelawy, M., El-Ashmawy, W. M., & Ahmed, S. M. (2025). State of the art in concentrated solar power: latest technological advancements and innovations in efficiency and energy storage. Pharos Engineering Science Journal, 1(1), 17-28. [https://doi.org/10.21608/pesj.2025.344983.1007](https://doi.org/10.21608/pesj.2025.344983.1007)

[^alami2025]: Alami, A. H., Olabi, A. G., Mdallal, A., Rezk, A., Radwan, A., Rahman, S. M. A., ... & Abdelkareem, M. A. (2023). Concentrating solar power (CSP) technologies: Status and analysis. International Journal of Thermofluids, 18, 100340. [https://doi.org/10.1016/j.ijft.2023.100340](https://doi.org/10.1016/j.ijft.2023.100340)

##### Thermische Energiespeicherung

Ein Vorteil von CSP-Kraftwerken gegenüber der Photovoltaik ist die Möglichkeit der **thermischen Energiespeicherung** (*Thermal Energy Storage*, *TES*). 

{{1}}
- Die konzentrierte Solarwärme wird in einem Speichermedium (typischerweise eine **Salzschmelze** aus 60 % Natriumnitrat und 40 % Kaliumnitrat) zwischengespeichert und kann bei Bedarf – auch nach Sonnenuntergang – zur Dampferzeugung genutzt werden. 

{{2}}
- Typische Speicherkapazitäten ermöglichen einen Betrieb **über 6–15 Stunden** ohne Sonneneinstrahlung. Damit können CSP-Kraftwerke im Gegensatz zu PV-Anlagen **gesicherte Leistung** bereitstellen.

##### Kenndaten und Einordnung

<!-- data-type="none" -->
| Technologie   | Konzentration | Temperatur   | Wirkungsgrad (solar-el.) | Speicher           |
|---------------|---------------|--------------|--------------------------|--------------------|
| Parabolrinne  | 70–100 ×      | 300–400 °C   | 14–18 %                  | Salzschmelze       |
| Fresnel       | 30–50 ×       | 250–400 °C   | 10–15 %                  | Salzschmelze       |
| Solarturm     | 500–1.000+ ×  | 600–1.000 °C | 15–25 %                  | Salzschmelze, Luft |
| Dish-Stirling | 1.000–3.000 × | 700–900 °C   | 20–30 %                  | nicht üblich       |

{{1}}
*****
Die **installierte CSP-Leistung weltweit** liegt bei etwa 7 GW (Stand 2024[^irena_tech]), davon ein Großteil in Spanien, den USA, Marokko, Südafrika und China.

![](./fig/irena_csp_trend.png "Weltweit installierte CSP Leistung.")
*****

{{2}}
![](./fig/irena_lcoe.png "Stromgestehungskosten nach IRENA[^irena_lcoe].")

[^irena_tech]:[https://www.irena.org/Energy-Transition/Technology/Solar-energy](https://www.irena.org/Energy-Transition/Technology/Solar-energy)
[^irena_lcoe]:[https://www.irena.org/Publications/2025/Jun/Renewable-Power-Generation-Costs-in-2024](https://www.irena.org/Publications/2025/Jun/Renewable-Power-Generation-Costs-in-2024)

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

### 2.4 Kernenergie

Das Thema Kernenergie wird nur angerissen, da sie in Microgrids eher geringe Bedeutung haben wird.

#### Kernspaltung

Die Nutzung der Kernenergie zur Stromproduktion beruht auf der Spaltung schwerer Nuklide mit langsamen Neutronen. Dominant ist die Spaltung des Uranisotops $\text{U}^{235}$.

``` ascii Beispiel für eine Kernspaltung.
                            
                            
                                              _
                                             (_) " $\text{Ba}^{139}$ "
                                              
                                             ^
                                  * n       /
                                   \       /               
                                    \     /                
                                     \   / 
                                     .-. 
    n *-------------------------->  (   ) " $\text{U}^{235}$ " -----------> 200 MeV
                                     '-'
                                     /   \
                                    /     \
                                   /       \               
                                  * n       \              
                                             v
                                              _
                                             (_) " $\text{Kr}^{95}$ "
   
```

{{1}}
*****
* Entwicklung:

  - erste Generation: Beweis der Funktionsfähigkeit (Prototypen)

  - zweite Generation (ab etwa 1965): Nachweis der Sicherheit und Wirtschaftlichkeit

  - dritte Generation (ab etwa 1990): Erhöhte Sicherheit und Lebensdauer

  - vierte Generation (frühestens ab 2030, eher später): Erhöhte (inhärente?) Sicherheit, höhere Wirtschaftlichkeit und bessere Brennstoffausnutzung 
*****

{{2}}
* [Karte mit über 800 Kernreaktoren weltweit. Etwa 60 Reaktoren werden gerade gebaut.](https://www.worldnuclearreport.org/reactors.html)
  
#### Kernfusion

![](./fig/fusion.png "Die Fusionsreaktion. Die notwendige Plasmatemperatur von etwa 150 Mio. Kelvin ist höher als auf der Sonne, dafür kann der Druck niedriger gewählt werden.")
In allen leuchtenden Sternen **fusionieren Wasserstoffisotope exotherm zu Helium**. Diese Reaktion technisch nutzbar zu machen, ist Ziel der weltweiten Fusionsforschung. Das größte Forschungsprojekt ist der International Thermonuclear Experimental Reactor (ITER) in Frankreich, der sich gerade im Bau befindet.

{{1}}
[Fusion Device Information System der International Atomic Energy Agency – Karte mit weltweit 162 Fusionseinrichtungen](https://nucleus.iaea.org/sites/fusionportal/Pages/FusDIS.aspx)

{{2}}
![](https://www.iter.org/sites/default/files/media/2024-09/eu_vv5_cleaning.jpg "Im September 2024 wird das erste von fünf europäischen Segmenten für den Vakuum-Ring des ITER Projekts fertig. Die Komponenten für den 500 MW Tokamak Reaktor werden weltweit produziert.")
![](https://www.ipp.mpg.de/5440366/original-1725873379.webp?t=eyJ3aWR0aCI6MjgwMCwiZmlsZV9leHRlbnNpb24iOiJ3ZWJwIiwib2JqX2lkIjo1NDQwMzY2fQ%3D%3D--0f45e09f3f6363737848fcf3b89b58fa6a24b621 "Wendelstein 7-X, Foto: Max-Planck-Institut für Plasmaphysik, Jan Hosan")

### 2.5 Drehstromnetz und Netzebenen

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
> ``` ascii Leistungsdreieck im Drehstromnetz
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

### 2.6 Systemführung und Netzstabilität

Die **Systemführung** umfasst alle Maßnahmen, die notwendig sind, um den sicheren und stabilen Betrieb des Stromnetzes zu gewährleisten. Zwei zentrale Regelgrößen stehen dabei im Mittelpunkt: 

- die **Frequenz** (systemweit einheitlich, Sollwert 50,000 Hz) und 
- die **Spannung** (lokal unterschiedlich, abhängig von der Netzebene und der Last).

#### Frequenzhaltung

Die Netzfrequenz ist ein unmittelbarer Indikator für das Gleichgewicht zwischen eingespeister und entnommener Leistung im Verbundnetz. 

- Wird mehr Leistung entnommen als eingespeist, sinkt die Frequenz; 
- wird mehr eingespeist als entnommen, steigt sie. 
- Die zulässige Abweichung beträgt im Normalbetrieb nur ±0,2 Hz.

{{1}}
*****
Die Frequenzhaltung erfolgt in mehreren zeitlich gestaffelten Stufen mit Hilfe von Regelleistungsprodukten:

![](./fig/PrimSekTertRegelung.png "Abrufschema der verschiedenen Regelleistungsprodukte.")
*****

{{2}}
*****
**Momentanreserve (*Inertia*):**

Noch vor den Regelleistungsprodukten greift die **Momentanreserve** als inhärente physikalische Reaktion realer Schwungmasse (Generatorläufer) oder sythetischer Schwungmasse (Wechselrichter) auf Störungen der Energiebilanz. Die Momentanreserve **reduziert Frequenzschwankungstransienten** und wird seit 2026 [als Produkt ausgeschrieben](https://www.netztransparenz.de/de-de/Systemdienstleistungen/Frequenzhaltung/Marktgest%C3%BCtzte-Beschaffung-von-Momentanreserve).

![](./fig/Momentanreserve.png "Auswirkungen der Massenträgheit auf Störungen der Energiebilanz (schematisch, beispielhaft).")
*****

{{3}}
*****
Die in einer rotierenden Masse gespeicherte kinetische Energie beträgt:

$$E_{kin} = \frac{1}{2} \cdot J \cdot \omega^2$$

mit dem Trägheitsmoment $J$ und der Winkelgeschwindigkeit $\omega = 2\pi f$. Wenn die Frequenz sinkt (z. B. weil ein Kraftwerk ausfällt), wird kinetische Energie aus den Rotoren in das Netz eingespeist – die Generatoren werden langsamer, aber sie stützen dabei die Frequenz.
*****

{{4}}
*****
**Primärregelung (*Frequency Containment Reserve*, *FCR*):**

Innerhalb von 30 Sekunden muss die Primärregelung aktiviert sein. Alle am Primärregelmarkt teilnehmenden Kraftwerke und Speicher ändern automatisch ihre Leistung proportional zur Frequenzabweichung (Statik-Kennlinie). Die Primärregelung stabilisiert die Frequenz, bringt sie aber nicht auf den Sollwert zurück – es bleibt eine stationäre Abweichung.
*****

{{5}}
*****
**Sekundärregelung (*Automatic Frequency Restoration Reserve*, *aFRR*):**

Die Sekundärregelung wird vom Übertragungsnetzbetreiber automatisch über einen zentralen Regler aktiviert. Sie gleicht die verbleibende Frequenzabweichung innerhalb von 5–15 Minuten vollständig aus und löst die Primärregelung ab.
*****

{{6}}
*****
**Tertiärregelung / Minutenreserve (*Manual Frequency Restoration Reserve*, *mFRR*):**

Die Minutenreserve wird manuell aktiviert und löst die Sekundärregelung ab. Sie steht innerhalb von 15 Minuten zur Verfügung und wird bei länger anhaltenden Leistungsungleichgewichten eingesetzt.
*****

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

- **Biogene Brennstoffe** in gasförmiger, flüssiger und fester Form stehen zur Verfügung. Je nach Herkunft (Rest- und Abfallstoffe oder Energiepflanzen) müssen diese aus ökologischer Sicht unterschiedlich bewertet werden.

- **Photovoltaik und Windkraft** sind die Zugpferde der Energiewende, stellen das System aber vor Herausforderungen: Residuallastschwankungen, Überschüsse und das *Inertia*-Problem.

- Das **Drehstromnetz** ist hierarchisch in Spannungsebenen gegliedert. HGÜ-Verbindungen ergänzen das Drehstromnetz für den Langstreckentransport und die Anbindung von Offshore-Windparks.

- Die **Systemführung** muss Frequenz und Spannung im engen Toleranzband halten. Batteriespeicher können hier als schnelle Regelenergielieferanten einen Beitrag leisten.

Diese Grundlagen bilden die Voraussetzung für die folgenden Module: Modul 3 vertieft die Speichertechnologien, Modul 4 die Energiemärkte, auf denen Erzeugung, Speicherung und Systemdienstleistungen gehandelt werden.
## Modul 3: Speichertechnologien und Wasserstoff

> **Block 3 – Tag 1, Nachmittag nach der Kaffeepause (ca. 60 Minuten)**
>
> Dieses Modul behandelt die wichtigsten Speichertechnologien und ordnet sie nach Einsatzbereichen ein.

Mit steigendem Anteil wetterabhängiger Stromeinspeisung wächst der Bedarf an Flexibilität im Stromsystem. Speicher können diese Flexibilität auf verschiedenen Zeitskalen bereitstellen: von Millisekunden (Frequenzstützung) über Stunden (Tagesausgleich) bis hin zu Monaten (saisonale Speicherung).

Schätzen Sie die Position der Begriffe **PSW** (Pumpspeicherkraftwerk), **BESS** (*Battery Energy Storage System*) und **Supercap** (*Supercapacitor* – Superkondensator) und ergänzen Sie das Ragone-Diagramm.

<!-- data-show-partial-solution -->
``` ascii Ungefähres Ragone-Diagramm zur Enordnung von Speichertechnologien nach Entladezeit und Kapazität.
                                                                    
  Entlade-  ^                                                                      
  dauer     |                                                                      
            |                                                                      
  Monate    +                                                        Porenspeicher 
            |                                                  Power-to-Gas        
  Wochen    +                                                   Kaverne            
            |                             " [[ PSW ]] " A-CAES                     
  Tage      +                                                                      
            |                       Redox-Flow                                     
  Stunden   +              " [[ BESS ]] "                                          
            |                                                                      
  Minuten   +          Schwungmasse                                                
            |" [[ Supercap ]] "                                                    
  Sekunden  +                                                                      
            +---------------+---------------+---------------+---------------+--->
                   kWh      |     MWh       |      GWh      |       TWh     |
                                                                Speicherkapazität  

```

### 3.1 Kenngrößen

Die wichtigsten **Kenngrößen** zur Klassifikation von Energiespeichern sind:

{{1}}
- **Speicherkapazität** (in Wh): die maximal speicherbare Energiemenge.

{{2}}
- **Lade-/Entladeleistung** (in W): die maximale Lade- bzw. Entladeleistung. Kapazität und Leistung sind bei vielen Technologien unabhängig voneinander skalierbar – bei einer Redox-Flow-Batterie etwa wird die Kapazität durch die Tankgröße bestimmt, die Leistung durch die Zellstapelfläche.

{{3}}
- **Lade-/Entladedauer** (*discharge duration*): das Verhältnis von Kapazität zu Leistung. Sie bestimmt, für welche Anwendung ein Speicher geeignet ist – Sekunden für Frequenzstützung, Stunden für Tagesausgleich, Wochen bis Monate für saisonale Speicherung.

{{4}}
- **Roundtrip-Wirkungsgrad** (*round-trip efficiency*, RTE): das Verhältnis von entnommener zu eingespeicherter Energie. Bei einer Lithium-Ionen-Batterie liegt er typisch bei 85–92 %, bei Wasserstoff (Elektrolyse → Rückverstromung) nur bei 25–40 %.

{{5}}
- **Zyklenlebensdauer**: die Anzahl vollständiger Lade-/Entladezyklen, die ein Speicher durchlaufen kann, bevor seine Kapazität unter einen definierten Schwellenwert (häufig 80 % der Nennkapazität) fällt.

{{6}}
- **Selbstentladung**: der Energieverlust bei Nichtbenutzung, je nach Technologie zwischen nahezu null (Pumpspeicher) und mehreren Prozent pro Tag (Schwungrad, Wärmespeicher).

{{7}}
- **Investitionskosten** (€/kWh bzw. €/kW) und **Speicherkosten** (*LCOS*, *Levelized Cost of Storage*): Welchen Betrag kostet nach der Ausspeicherung eine kostenlos eingespeicherte kWh? Auch Abhängig von der Nutzungsart.

{{8}}
*****
Die wichtigsten Technologien im Vergleich (Orientierungswerte).

<!-- data-type="none" -->
| Technologie     | Kapazität   | Leistung    | RTE     | Entladezeit | Zyklen       |
|-----------------|-------------|-------------|---------|-------------|--------------|
| Pumpspeicher    | GWh         | 100–1000 MW | 75–85 % | 4–12 h      | >30 000      |
| CAES / A-CAES   | 100 MWh–GWh | 50–300 MW   | 40–70 % | 4–24 h      | >10 000      |
| Li-Ionen (BESS) | kWh–100 MWh | kW–100 MW   | 85–92 % | 0,5–4 h     | 3 000–10 000 |
| Redox-Flow      | MWh–100 MWh | kW–10 MW    | 65–80 % | 4–12 h      | >10 000      |
| Schwungrad      | kWh         | kW–MW       | 85–95 % | Sek.–Min.   | n/a          |
| Wasserstoff     | GWh–TWh     | MW–GW       | 25–40 % | Tage–Monate | n/a          |
| Carnot-Batterie | MWh–GWh     | MW–100 MW   | 40–60 % | 4–24 h      | >10 000      |
*****

{{9}}
*****
Die **Anwendungsfelder** lassen sich grob in drei Zeitskalen einteilen:

1. **Kurzfristige Regelenergie** (Sekunden bis Minuten): Schwungräder, Superkondensatoren, schnelle Batteriespeicher – hier kommt es auf hohe Leistung und schnelle Reaktionszeit an, nicht auf große Kapazität.

2. **Täglicher Ausgleich** (Stunden): Lithium-Ionen-Batterien, Redox-Flow-Batterien, Pumpspeicher – diese Technologien gleichen die Differenz zwischen Erzeugung und Verbrauch innerhalb eines Tages aus (z. B. PV-Strom tagsüber speichern, abends nutzen).

3. **Saisonale Speicherung** (Wochen bis Monate): Wasserstoff, *Power-to-X*, ggf. Druckluftspeicher in Kavernen – hier werden große Energiemengen über lange Zeiträume gespeichert, um etwa sommerliche PV-Überschüsse im Winter nutzbar zu machen. Der niedrige Wirkungsgrad ist dabei weniger kritisch als bei kurzzyklischen Anwendungen, weil die Alternative – Abregelung der Erzeugung – einen vollständigen Verlust bedeuten würde.
*****

{{10}}
*****
**Reflexionsfrage:**

Wie bewerten Sie die Idee, zehn oder zwanzig Prozent der Kapazität eines PV-Akkus nicht zu entladen, sondern für eine etwaige Notstromversorgung zu verwenden?

<script input="submit" default="Klick für Impulse">
`LIASCRIPT:
möglicher Vorteil: Eine hohe Entladeschwelle kann die Lebensdauer der Batterie verlängern.
mögliche Nachteile: 
- Permanent steht eine Teil der Batterie nicht zur Verfügung; es entstehen Opportunitätskosten.
- Die sehr seltene Nutzung führt zu Speicherkosten, die wegen des Zinseffektes noch weit über den Investitionskosten liegen können. Beispiel: Hätte man die 300 Euro für eine kWh Kapazität zwanzig Jahre lang zu 4 % verzinst angelegt, wären diese am Ende 657 Euro wert. Durch zwei Nutzungen geteilt folgen Speicherkosten von 329 Euro pro kWh.`
</script>
*****

### 3.1 Pumpspeicherkraftwerke

Pumpspeicherkraftwerke sind die älteste und weltweit am häufigsten eingesetzte großtechnische Speichertechnologie (**Referenztechnologie**). In Deutschland sind derzeit rund 30 Anlagen installiert[^geth2015]:

* Pumpleistung etwa 6 GW

* Turbinenleistung etwa 7 GW

* Speicherkapazität: etwa 39 GWh

![](./fig/psw_in_de.png "Pumpspeicherkraftwerke im deutschen Netz. Datenbasis: [open-power-system-data.org](https://open-power-system-data.org/)")

Eine interaktivere Form der Grafik finden Sie unter [https://fh.ms/psw](https://fh.ms/psw).

{{1}}
*****
Wie lange könnte die installierte Ausspeicherleistung in Deutschland zur Verfügung gestellt werden, wenn die Speicher voll geladen wären? (ganzzahlig gerundet)
  
[[ 6 ]] Stunden
[[?]] Teilen Sie die Speicherkapazität durch die installierte Turbinenleistung.
*****

[^geth2015]: Geth, Frederik, et al. An overview of large-scale stationary electricity storage plants in Europe: Current status and new developments. Renewable and Sustainable Energy Reviews 52 (2015): 1212-1227. [https://lirias.kuleuven.be/retrieve/334365](https://lirias.kuleuven.be/retrieve/334365)

#### Kenndaten

Der gespeicherte **Energieinhalt** ergibt sich aus:

$$
E = m \cdot g \cdot \Delta h = \rho \cdot V \cdot g \cdot \Delta h
$$

mit der Dichte des Wassers $\rho = 1000 \, \text{kg/m}^3$, dem Volumen $V$, der Erdbeschleunigung $g \approx 9{,}81 \, \text{m/s}^2$ und dem Höhenunterschied $\Delta h$.

{{1}}
*****
**Beispielrechnung:** Ein Oberbecken mit 1 Million Kubikmeter Wasser und einem Höhenunterschied von 300 m speichert:

$$
E = 1000 \cdot 10^6 \cdot 9{,}81 \cdot 300 \approx 2{,}94 \cdot 10^{12} \, \text{J} \approx 817 \, \text{MWh}
$$
*****

{{2}}
Typische Pumpspeicher erreichen einen **Roundtrip-Wirkungsgrad** von 75–85 %. Die verbleibenden Verluste entstehen durch Reibung in den Druckrohren, Turbinen- und Pumpenwirkungsgrade sowie Generatorverluste.

{{3}}
*****
Vorteile sind die 

- hohe Zuverlässigkeit, 
- die lange Lebensdauer (> 50 Jahre) und 
- die schnelle Reaktionszeit (Sekunden bis wenige Minuten vom Stillstand zur Volllast). 

Nachteilig sind die 

- Abhängigkeit von topographischen Gegebenheiten und die 
- langen Genehmigungsverfahren.
*****

{{4}}
*****
**Berechnungsaufgabe**

Schätzen Sie den Energieinhalt eines Pumpspeichersees mit einem Volumen von 5 Millionen Kubikmetern Wasser und einem Höhenunterschied von 200 Metern. Geben Sie das Ergebnis in MWh an (auf ganze MWh gerundet). Nehmen Sie $g = 9{,}81 \, \text{m/s}^2$ an. Verluste sollen hier nicht berücksichtigt werden.

[[ 2725 ]]
[[?]] Hinweis: $E = \rho \cdot V \cdot g \cdot \Delta h$, dann in kWh umrechnen (1 kWh = 3,6 · 10⁶ J).
[[?]] $E = 1000 \cdot 5 \cdot 10^6 \cdot 9{,}81 \cdot 200 = 9{,}81 \cdot 10^{12} \, \text{J}$. Geteilt durch $3{,}6 \cdot 10^6$ ergibt ca. 2 725 MWh.
*****

#### Bauweisen

Pumpspeicherkraftwerke können kategoriesiert werden nach der:

1. Lage des Maschinenhauses
   
   * Schachtbauweise
   * Kavernenbauweise

2. Maschinenkonfiguration
   
   * ternäre -- aus drei Elementen aufgebaute -- Bauweise
   * vertikale, reversible Bauweise

{{1}}
Entsprechend der Lage der Maschinen in einer Kaverne im Berg oder in einem Schacht am Ufer des unteren Beckens kann man Kavernen- und Schachtanlagen unterscheiden.

{{2}}
Maschinen mit **vertikalen Wellen** und **reversibel** arbeitenden Pumpturbinen sind erst seit den späten siebziger Jahren des letzten Jahrhunderts üblich. Ältere Maschinen besitzen immer eine horizontale Welle. Turbine und Pumpe sind dann getrennt und in der Regel über einen gemeinsamen Motorgenerator miteinander verbunden.

{{3}}
Die getrennte Ausführung von Pumpe und Turbine ermöglicht prinzipiell schnellere Umschaltzeiten zwischen den Betriebsweisen. Eine reversible Maschine erfordert immer eine **Drehrichtungsumkehr** und damit einen kurzen Stillstand. 

#### Schachtbauweise

Hier wird das Krafthaus nahe am Unterwasser in einem von oben zugänglichen Schacht untergebracht. Diese Art der Anlage wird häufig bei **kurzen, horizontalen Abständen** zwischen den Becken und genügend Platz **und Zufahrtsmöglichkeit am Unterbecken** gewählt.

![Vertikalschnitt durch ein Pumpspeicherkraftwerk mit Becken, Schacht, Stollen und Maschinenschacht nahe dem Unterwasserbecken.](./fig/PSWSchachtanlage.png "Pumpspeicherkraftwerk in Schachtbauweise mit reversibler Pumpturbine.")

#### Kavernenbauweise

Die Kavernenbauweise trifft man häufig bei größeren Anlagen mit weiten horizontalen Abständen an. So kann auch die **Länge des teuren, gepanzerten Oberwasserstollens reduziert** werden. Auch bei **Platzmangel am Ufer** des Unterbeckens trifft man diese Konfiguration an.

![Vertikalschnitt durch ein Pumpspeicherkraftwerk mit Becken, Schacht, Stollen und Maschinenkaverne unterhalb des Oberbeckens.](./fig/PSWKavernenanlage.png "Pumpspeicherkraftwerk in Kavernenbauweise mit reversibler Pumpturbine. Nicht gezeichnet sind Zufahrtsstollen, Trafokaverne, und gegebenenfalls weitere Schächte oder Stollen zur Entrauchung, Fluchtstollen oder Stollen zur Be- und Entlüftung und zur Stromableitung.")

#### Ternäre Maschinen

Unter einem ternären (dreiteiligen) Maschinensatz versteht man die getrennte Ausführung von Pumpe und Turbine, die auf einer Welle zusammen mit dem in der Mitte angeordneten Motorgenerator montiert sind. Ternäre Maschinensätze findet man

* in älteren Kraftwerken (mehrstufige Pumpe und einstufige Francis-Turbine),

* bei großen Fallhöhen (mehrstufige Pumpe und Pelton-Turbine) und

* wenn besonders kurze Umschaltzeiten ohne Drehrichtungsumkehr benötigt werden.

##### Beispiel Vianden M1–9

![](./fig/via_turbine_m1.jpg "Ansicht von der Turbinenseite. Dominant ist die Einlaufspirale, die das Wasser radial auf das Laufrad verteilt. Nach vorne tritt das Saugrohr aus, darum ist die  Leitapparatverstellung angeordnet. Oben rechts befindet sich der Kugelschieber, angetrieben von einem Wasser-Hydraulik-Zylinder. Kugelschieber und Turbinenspirale sind mit einer druckausgeglichenen Stopfbuchse Kraft-entkoppelt miteinander verbunden.")
![](./fig/via_07.jpg "Längsschnitt durch einen Maschinensatz. Links die zweiflutige, zweistufige Pumpe, rechts die Turbine. Zwischen Pumpe und Motorgenerator befindet sich eine Pelton-Anlauf-Turbine mit integrierter Kupplung.[^seo_plans]")
![](./fig/via_kaverne1bis9.jpg "Blick in die Hauptkaverne.")
![](./fig/via_druckrohr.jpg "Blick in eine von zwei Druckrohrleitungen der Maschinen 1 bis 9. Foto: [seo.lu](https://seo.lu/).")

{{1}}
*****
Technische Daten der Maschinen 1 -- 9[^seo_web] 

<!-- data-type="none" -->
| Vianden M 1 -- 9            |               |
|:----------------------------|--------------:|
| Fallhöhe                    |  267 -- 291 m |
| Volumenstrom Tubinenbetrieb | 9 × 39,5 m³/s |
| Volumenstrom Pumpbetrieb    | 9 × 21,0 m³/s |
| Leistung Turbinenbetrieb    |    9 × 100 MW |
| Leistung Pumpbetrieb        |     9 × 70 MW |
*****

[^seo_plans]: Societe Electrique De L'Our S.A.:
      Centrale de Vianden, Plans pincipaux -- Pumpspeicherwerk Vianden, Hauptpläne

[^seo_web]: [https://seo.lu/Hauptaktivitaeten/PSW-Vianden/Anlagen/Technische-Daten](https://seo.lu/Hauptaktivitaeten/PSW-Vianden/Anlagen/Technische-Daten)

##### Beispiel Wehr
<!--
Pumpe:         [[ (Pumpe) | Turbine | Motorgenerator | Wandler | Kupplung ]]
Turbine:       [[ Pumpe | (Turbine) | Motorgenerator | Wandler | Kupplung ]]
Geno:          [[ Pumpe | Turbine | (Motorgenerator) | Wandler | Kupplung ]]
Anlaufturbine: [[ Pumpe | Turbine | Motorgenerator | (Wandler) | Kupplung ]]
Kupplung:      [[ Pumpe | Turbine | Motorgenerator | Wandler | (Kupplung) ]]
-->

Ebenfalls mit ternären Maschinensätzen ausgerüstet ist das Kraftwerk Wehr im Südschwarzwald. Im Unterschied zu den Maschinen 1-9 befindet sich zwischen Motorgenerator und Pumpe ein hydraulischer Wandler. Das ist eine Pumpe-Turbine Kombination, die Drehzahlunterschiede beim Hochlaufen der Pumpe ausgleicht.

Bringen Sie die Komponenten in die gleiche Reihenfolge wie auf dem Bild.

![](./fig/wehr_panorama.jpg)

<!-- data-show-partial-solution -->
@Pumpe @Kupplung @Anlaufturbine @Geno @Turbine

{{1}}
*****
Technische Daten des Kraftwerks Wehr[^ssw]:

<!-- data-type="none" -->
| Wehr                        |             |
|:----------------------------|------------:|
| Fallhöhe                    |       625 m |
| Volumenstrom Tubinenbetrieb | 4 × 45 m³/s |
| Volumenstrom Pumpbetrieb    | 4 × 36 m³/s |
| Leistung Turbinenbetrieb    |  4 × 248 MW |
| Leistung Pumpbetrieb        |  4 × 250 MW |
*****

[^ssw][https://www.schluchseewerk.de/wo-wir-sind/hotzenwaldgruppe/kraftwerk-wehr](https://www.schluchseewerk.de/wo-wir-sind/hotzenwaldgruppe/kraftwerk-wehr)

#### Vertikale, reversible Maschinen

Hier wird das Turbinenlaufrad durch Drehrichtungsumkehr zum Pumpenlaufrad.

##### Beispiel Vianden M10

Die Maschine 10 ist eine reversible Pumpturbine. Das heißt, die hydraulische Maschine kann zum Pumpen und, nach Umkehrung der Drehrichtung, für den Turbinenbetrieb genutzt werden.

![](./fig/via_10.jpg "Veritkalschnitt durch die reversible Pumpturbine M10.[^seo_plans]")
![](./fig/via_m10_geno.jpg "Generatorläufer der M10 in Vianden während einer Revisionsmaßnahme.")
![](./fig/via_m10_geno_stator.jpg "Generatorstator der M10 in Vianden während einer Revisionsmaßnahme; Leistung 200 MW.")

{{1}}
*****
Technische Daten der Maschine 10. Quelle: [seo.lu](https://seo.lu/Hauptaktivitaeten/PSW-Vianden/Anlagen/Technische-Daten)

<!-- data-type="none" -->
| Vianden M 10                |              |
|:----------------------------|-------------:|
| Fallhöhe                    | 267 -- 291 m |
| Volumenstrom Tubinenbetrieb |      77 m³/s |
| Volumenstrom Pumpbetrieb    |      74 m³/s |
| Leistung Turbinenbetrieb    |       196 MW |
| Leistung Pumpbetrieb        |       220 MW |

Berechnen Sie die Wirkungsgrade von Maschine 10 in Vianden (ganzzahlige Prozentwerte, Dichte von Wasser: 1000 kg/m³, mittlere Fallhöhe).

Turbinenbetrieb: [[ 93 ]] %

Pumpbetrieb: [[ 92 ]] %

Zykluswirkungsgrad: [[ 86 ]] %
*****

[^seo_plans]: Societe Electrique De L'Our S.A.:
      Centrale de Vianden, Plans pincipaux -- Pumpspeicherwerk Vianden, Hauptpläne

##### Beispiel Goldisthal

![](./fig/goldisthal_synchron.jpg "Vertikalschnitt durch einen Maschinensatz im PSW Goldisthal.")
Goldisthal ist mit einer installierten Turbinenleistung von 1076 MW das größte Pumpspeicherkraftwerk in Deutschland. Eine Besonderheit ist, dass zwei der vier Motorgeneratoren **drehzahlvariable Asynchronmaschinen** sind.[^jagob2020] So kann die Pumpleistung effizienter als über den hydraulischen Kurzschluss geregelt werden.

{{1}}
*****
Technische Daten des Pumpspeicherkraftwerks Goldisthal.[^jagob2020] Die gerundeten Werte in der Tabelle gelten für die Synchron- und die Asynchronmaschinen gleichermaßen; Unterschiede findet man in den Nachkommastellen.

<!-- data-type="none" -->
| Goldisthal                  |          |
|:----------------------------|---------:|
| Fallhöhe                    |    307 m |
| Volumenstrom Tubinenbetrieb | 103 m³/s |
| Volumenstrom Pumpbetrieb    |  80 m³/s |
| Leistung Turbinenbetrieb    |   269 MW |
| Leistung Pumpbetrieb        |   257 MW |
*****

[^jagob2020]:Jagob, Elisabeth. Variable-speed generator concepts for hydro-power plants. Diss. Wien, 2020.

##### Beispiel Vianden M11

Im Jahr 2015 nahm im Pumpspeicherkraftwerk Vianden, Luxemburg, eine elfte Maschine offiziell den Betrieb auf. Die **200 MW Pumpturbine** wurde in einer separaten Kaverne installiert und erhöht die Leistung des Standorts auf insgesamt rund 1300 MW. Die Speicherkapazität wurde durch Stauzielerhöhungen der Becken angepasst. Der Vertikalschacht wurde im **Raise Boring Verfahren** erstellt [^kuenstle2011].

{{1}}
*****
Die erste Reihe Abbildungen zeigt bautechnische Details, die zweite maschinentechnische.

![](./fig/via_m11_kaverne_bau.jpg "Aufgefahrene Kaverne zu Beginn des Ausbaus. Foto: [seo.lu](http://www.seo.lu/)")
![](./fig/via_auslaufbauwerk.jpg "Aufteilung des Volumenstroms auf vier Rechenfelder im Unterbecken.")
![](./fig/via_unterbeckenvertiefung.jpg "Eintiefung des Unterbeckens vor dem neuen Ein- und Aulaufbauwerk. Foto [seo.lu](http://www.seo.lu/)")
![](./fig/via_tuebbing.jpg "Transport eines Tübbings für die Druckschachtpanzerung über die Brücke zum Ein- und Auslaufturm im Oberbecken. Foto: [seo.lu](http://www.seo.lu/)")

![](./fig/via_laufrad.jpg "Laufrad der reversiblen Pumpturbine. Mit Mikrometer-Messuhren  wird die Zentrierung des Laufrads geprüft. ")
![](./fig/via_saugrohr.jpg "Saugrohr mit Nische für die noch zu montierende Saugrohrklappe und Öffnungen für die Kühlwasserentnahme und Rückführung. Ein Mitarbeiter misst mit einem Ultraschallgerät die Schichtdicke des Korrosionsschutzes. Foto: [seo.lu](http://www.seo.lu/)")
![](./fig/via_kugelschieber_m11.jpg "Kugelschieber der Maschine 11.")

Weitere Fotos findet man auf der [Homepage der SEO](http://www.seo.lu/Hauptaktivitaeten/Maschine-11/Fotogalerie).
*****

[^kuenstle2011]: Künstle, Benjamin, and Alexander Frey."Vertikalschachtbau am Pumpspeicherkraftwerk Vianden/Luxemburg." Tunnel 4 (2011): 56-59.
	 
#### Hydraulischer Kurzschluss
<!--
e91:  $\eta = 91$ %
e100: $\eta = 100$ %
-->

An dieser Stelle machen wir uns Gedanken zur Regelfähigkeit von Pumpspeicherkraftwerken. Die Leistung von Turbinen wird mit dem **Leitapparat** gedrosselt. Pumpen können nicht hydraulisch, sondern nur über die **Drehzahl der Antriebsmaschine** geregelt werden. Die Drehzahl ist bei Synchronmaschinen jedoch über die Netzfrequenz und die Polpaarzahl vorgegeben, so dass der Pumpbetrieb praktisch nicht regelbar ist. Im Fall der getrennten Ausführung von Pumpe und Turbine, kann ein Teil des mit voller Leistung gepumpten Wassers über die regelbare Turbine direkt wieder ins Unterwasser abgegeben werden. Der Motor wird somit beim Antrieb der Pumpe von der Turbine unterstützt, so dass die Stromaufnahme auch im Pumpbetrieb stufenlos regelbar ist. Dieser Betrieb wird **hydraulischer Kurzschluss** genannt. Bei reversiblen Maschinen benötigt man mindestens zwei Maschinensätze, wenn die Pumpleistung geregelt werden soll.

{{1}}
*****
Alles verstanden? Ergänzen Sie die fehlenden Angaben im unten abgebildeten, schematischen Energieflussschema. Mit Hilfe eines hydraulischen Kurzschlusses soll der Netzbezug der unter Nennlast betriebenen Pumpe auf 70 % reduziert werden. Geben Sie auf ganzzahlige Prozent gerundete Zahlen an.

<!-- data-show-partial-solution -->
``` ascii Energieflussschema beim hydraulischen Kurzschluss.

       ^" [[ 58 ]]%"
       |                " [[ 33 ]]%"
       +----------------------------------------------------.
       |                                                    |
       |" [[ 91 ]]%"                                        v
 .-----+-----.             +-------------+            .-----------.
 |           |             |             |            |           |
 | " Pumpe  "|" [[ 100 ]]%"|  "   M/G   "|" [[ 30 ]]%"| " Turbine"|
 |           |<------------+             |<-----------+           |
 |" @e91    "|             |"   @e100   "|            |"  @e91   "|
 |           |             |             |            |           |
 '-----------'             +-------------+            '-----------'
                                  ^
                                  |"70 % Netzbezug"
                                  | 
```
[[?]] Der Motorgenerator muss 100 % Leistung (Nennleistung) abgeben. 70 % nimmt er in Form von elektrischer Energie aus dem Netz, 30 % erhält er in Form von mechanischer Energie von der Turbine. Der Rest ergibt sich aus den Wirkungsgraden.
*****

#### Unkonventionelle Konzepte

Sehr hohe Zuverlässigkeit, gute Skalierbarkeit, akzeptable Wirkungsgrade und für den Regelenergiemarkt geeignete Startzeiten machen die etablierte Pumpspeicher Technik reizvoll, um über Ausbaumöglichkeiten nachzudenken. Dabei werden regelmäßig Konzepte entwickelt, die vor allem darauf abzielen, die hohen **Anforderungen an die Topografie** zu umgehen.

{{1}}
*****
Hier ein Versuch, die Ansätze zu kategorisieren:

* untertägige Pumpspeicher

  - unterer Speicher in bergmännisch aufgefahrenen Stollen-Strukturen

* Nachnutzung oder Doppelnutzung urbaner Strukturen

  - Oberbecken auf Abraumhalden
  
  - Integration von Wasserspeichern in Bauwerke wie Windkraftanlagen oder Hochhäuser
  
  - Nutzung vorhandener Bergwerk-Hohlräume als unterer Speicher
  
  - Nutzung offener Tagebau-Restseen

* Höhendifferenzen durch Ringwallstrukturen

  - Ringwallspeicher an Land mit erhöhtem Wasserspiegel innerhalb des Ringwalls
  
  - Ringwallspeicher auf See mit abgesenktem Wasserspiegel innerhalb des Ringwalls

* Hohlkugelspeicher in großen Wassertiefen
*****

### 3.2 Druckluftspeicher (CAES)

#### Bauarten

Nach Art der (idealisierten) Zustandsänderung können verschiedene Konzepte unterschieden werden.

* diabat (D-CAES)

* adiabat (A-CAES)

* isotherm (I-CAES)

#### D-CAES

![](./fig/d_caes_schema.png "Einfaches Schema eines diabaten Druckluftspeichers.")

{{1}}
*****
Zeichnen Sie den D-CAES Prozess qualitativ in das $T$-$s$-Diagramm.

``` ascii
.------------------------------------------------------------------------------+
|"                        ![](./fig/T_s_Vorlage.png)                          "|\
|                                                                              '-+
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
|                                                                                |
'--------------------------------------------------------------------------------'
```
*****

{{2}}
Es wird deutlich, dass bei der Entspannung **zugefeuert** werden muss, um zu vermeiden, dass die Anlage einfriert.

#### A-CAES

Durch die Integration eines **thermischen Speichers** kann die Zufeuerung vermieden werden.

![](./fig/a_caes_schema.png "Einfaches Schema eines adiabaten Druckluftspeichers.")

#### I-CAES

Durch – gedanklich – unendliche viele Stufen, ließe sich ein isothermer Prozess realisieren. Wird ein **kondensierbares Gas** verwendet, z. B. Ethylen, ließe sich so ein Prozess auch mit einer Verdichterstufe realisieren.

![](./fig/i_caes_schema.png "Theoretisches Schema eines isothermen, mehrstufigen Druckluftspeichers mit Wärmeentnahme und -abgabe aus bzw. an die Umgebung.")
 
#### Huntdorf

![](./fig/huntorf_schema.png "Anlagenschema der Anlage Huntorf nach Budt et al.[^1].")

[^1]: Budt, Marcus, et al. A review on compressed air energy storage: Basic principles, past milestones and recent developments. Applied energy 170 (2016): 250-268.

#### McIntosh

![](./fig/mcintosh_schema.png "Anlagenschema der Anlage McIntosh nach Budt et al.[^1]")

[^1]: Budt, Marcus, et al. "A review on compressed air energy storage: Basic principles, past milestones and recent developments." Applied energy 170 (2016): 250-268.

### 3.4 Schwungradspeicher

**Schwungradspeicher** (*Flywheel Energy Storage*) speichern Energie in der Rotation einer massiven Scheibe. Moderne Systeme nutzen kohlefaserverstärkte Rotoren in Vakuumkammern mit Magnetlagern, um Reibungsverluste zu minimieren. 

- Die speicherbare **Energiemenge** ist sehr gering (typisch einige kWh), aber 
- die **Leistungsdichte** und **Reaktionsgeschwindigkeit** sind sehr hoch. 
- Einsatzbereiche sind die **kurzfristige Frequenzstützung** und die Überbrückung von Sekundenbruchteilen bis wenigen Minuten (z. B. unterbrechungsfreie Stromversorgung in Rechenzentren).

### 3.5 Carnot-Batterie

Die **Carnot-Batterie** (*Pumped Heat Energy Storage*, *PHES*) speichert die bei der Rückverstromung zwangsläufig an die Umgebung abzugebende Wärme mit Hilfe einer Wärmepumpe zusammen mit der Exergie im thermischen Speicher. Der ideale Prozess kann eine Rund-Trip-Efficiency von 100 % erreichen. 

``` ascii Energiestrom der idealen Carnot-Batterie.

   +------------------+  .-------. +------------+ .-------. +----------------+ 
    \                  \ |       | |            | |       |  \                \ 
     \     Strom        \|         |  Exergie   |         |   \    Strom       \ 
     /                  /|       ^ |            | ^       |   /                /
    /                  / |  WP   | |            | |  WKM  |  /                /
   +------------------+  v       | +------------+ |       v +----------------+
    \  Umgebungswärme  \         | |  Anergie   | |          \    Abwärme     \
    /                  / |       | |            | |       |  /                / 
   +------------------+  '-------' +------------+ '-------' +----------------+

                          ll.Prz.   Wärmespeicher   rl.Prz.
```

{{1}}
*****
Steinman et al.[^steinm2020] zeigten, dass mit realen Prozessen Round-Trip-Efficiencies von bis zu 68 % erreichbar wären, wenn ein CHEST (*compressed heat energy storage*) Konzept verwendet wird. Dabei handelt es sich um einen unterkritischen Dampfprozess.

- 1→2: Kompression mit Zwischenkühlung.
- 3→4: Speicherung der Wärme aus der Zwischenkühlung.
- 2→5: Isotherme Wärmespeicherung durch Kondensation von Dampf bei hohem Druck.
- 6→1: Isotherme Wärmeaufnahme aus der Umgebung im Niederdruckverdampfer.

![](./fig/steinmann2020.png "Schema des CHEST Prozesses. Links: Laden. Rechts: Entladen. [^steinmann2020]")
*****

[^steinm2020]: Steinmann, Wolf-Dieter, Henning Jockenhöfer, and Dan Bauer. Thermodynamic analysis of high‐temperature Carnot battery concepts. Energy Technology 8.3 (2020): 1900895. [online](https://onlinelibrary.wiley.com/doi/pdf/10.1002/ente.201900895)

### 3.5 Batteriespeicher

Stationäre Batteriespeicher – insbesondere auf Basis der Lithium-Ionen-Technologie – sind die am schnellsten wachsende Speichertechnologie weltweit.

#### Elektrochemische Grundlagen

Eine **Batterie** wandelt chemische Energie durch elektrochemische Reaktionen direkt in elektrische Energie um (und umgekehrt beim Laden). Die Grundbausteine sind:

{{1}}
- **Zelle**: die kleinste elektrochemische Einheit, bestehend aus zwei Elektroden (Anode und Kathode) und einem Elektrolyten. Typische Zellspannungen liegen bei 2,5–4,2 V.

{{2}}
- **Modul**: mehrere Zellen, die in Reihe und/oder parallel verschaltet und mit Sensorik sowie Zellbalancing ausgestattet sind.

{{3}}
- **System** (*Battery Energy Storage System*, *BESS*): mehrere Module mit einem **Batteriemanagementsystem** (*BMS*), Wechselrichter, Kühlsystem und übergeordneter Steuerung.

{{4}}
![](./fig/tesla_zellen.jpg "Akkumulatorzellen in einem Automobil-Batterie-Modul.")

#### Lithium-Ionen-Technologie

Lithium-Ionen-Batterien dominieren den Markt für stationäre Speicher. Bei der Entladung wandern Lithium-Ionen von der Anode (typisch Graphit) durch den Elektrolyten zur Kathode; beim Laden wird dieser Vorgang umgekehrt. Man spricht von **Interkalation**, weil die Lithium-Ionen in die Kristallstruktur der Elektrodenmaterialien eingelagert werden.

{{1}}
*****
Die wichtigsten **Zellchemien** für stationäre Anwendungen unterscheiden sich vor allem im Kathodenmaterial:
<!-- data-type="none" -->
| Zellchemie | Kathode               | Spannung  | E.-Dichte | Zyklen       | Sicherheit | Kosten  |
|------------|-----------------------|-----------|-----------|--------------|------------|---------|
| **NMC**    | Nickel-Mangan-Kobalt  | 3,6–3,7 V | hoch      | 3 000–5 000  | mittel     | mittel  |
| **LFP**    | Lithium-Eisenphosphat | 3,2 V     | mittel    | 5 000–10 000 | hoch       | niedrig |
| **NCA**    | Nickel-Kobalt-Alum.   | 3,6 V     | sehr hoch | 2 000–3 000  | mittel     | hoch    |
*****

{{2}}
Für **stationäre Anwendungen** hat sich **LFP** (Lithium-Eisenphosphat) in den letzten Jahren zunehmend durchgesetzt: Die geringere Energiedichte ist bei ortsfesten Anlagen weniger kritisch als im Fahrzeug, dafür bieten LFP-Zellen eine deutlich höhere Zyklenlebensdauer, bessere thermische Stabilität und vermeiden die kritischen Rohstoffe Kobalt und Nickel.

{{3}}
**Degradation** ist ein unvermeidlicher Prozess: Mit jedem Zyklus und mit der kalendarischen Alterung nimmt die nutzbare Kapazität ab. Die Hauptursachen sind die Bildung einer wachsenden Grenzschicht (*Solid Electrolyte Interphase*, SEI) an der Anode und mechanische Belastung der Elektrodenmaterialien durch wiederholtes Ein- und Auslagern der Lithium-Ionen. 

{{4}}
*****
Die **Degradationsrate** hängt stark von Betriebsbedingungen ab: 

- hohe Temperaturen, 
- tiefe Entladung (*deep discharge*) und 
- hohe Lade-/Entladeströme 

beschleunigen die Alterung.
*****

#### Forschungsschwerpunkte

Die Forschung an Batterietechnologien der nächsten Generation verfolgt mehrere Ansätze[^vanNoorden2014]:

{{1}}
- **Günstigere Rohstoffe:** **Natrium-Ionen-Batterien** oder **Magnesium-Ionen-Batterien** ersetzen Lithium durch das nahezu unbegrenzt verfügbare Natrium. Die Energiedichte ist geringer, aber für stationäre Anwendungen oft ausreichend. Erste kommerzielle Produkte existieren.

{{2}}
- **Geringeres Gewicht durch aktive Elektroden:** **Lithium-Schwefel-Batterien** nutzen Schwefel als Kathodenmaterial, das eine theoretisch sehr hohe spezifische Energie bietet. Die Herausforderung liegt in der Zyklenlebensdauer und Sicherheit (Dentritenbildung).

{{3}}
- **Nutzung des Luftsauerstoffs:** **Metall-Luft-Batterien** (z. B. Lithium-Luft, Zink-Luft) verwenden Sauerstoff aus der Umgebungsluft als Kathodenreaktant und erreichen dadurch theoretisch die höchste Energiedichte aller Batteriesysteme. Allerdings sind Wiederaufladbarkeit und Lebensdauer noch ungelöste Probleme. Denkbar sind Energiedichten von bis zu 1000 Wh/kg, wobei unklar ist, ob solche Werte in der Praxis erreicht werden können[^vanNoorden2014].

{{4}}
- **Feststoffelektrolyte:** **Festkörperbatterien** (*Solid-State Batteries*) ersetzen den flüssigen Elektrolyten durch einen festen Ionenleiter. Dadurch verbessern sich Sicherheit und potenziell die Energiedichte. Die Fertigungskosten sind derzeit noch hoch.

[^vanNoorden2014]: VAN NOORDEN, Richard. The rechargeable revolution: A better battery. Nature, 2014, 507. Jg., Nr. 7490, S. 26-28.

#### Redox-Flow-Batterien

**Redox-Flow-Batterien** (*RFB*) Die energiespeichernden Elektrolyte befinden sich in externen Tanks und werden durch eine elektrochemische Zelle (den *Stack*) gepumpt, in der die Lade-/Entladereaktion stattfindet.

``` ascii Prinzip einer Redox-Flow-Batterie
                                                                    
  +----------+        +----------+        +----------+              
  |  Tank    |------->|          |------->|  Tank    |              
  | Elektro- |        |  Stack   |        | Elektro- |              
  | lyt A    |<-------|  (Zelle) |<-------|  lyt B   |              
  +----------+  Pumpe +----+-----+  Pumpe +----------+              
                           |                                        
                      Elektrischer                                  
                       Anschluss                                    
```
{{1}}
*****
Vorteil: 

**Leistung und Kapazität sind unabhängig skalierbar.** Die Leistung wird durch die Stackfläche bestimmt, die Kapazität durch das Tankvolumen. Das macht Redox-Flow-Batterien besonders interessant für Anwendungen mit **langen Entladezeiten** (4–12 Stunden und mehr).

- Die am weitesten verbreitete Chemie ist die Vanadium-Redox-Flow-Batterie (*VRFB*). 
- Der Roundtrip-Wirkungsgrad liegt typisch bei 65–80 %, 
- die Zyklenlebensdauer ist sehr hoch (> 10 000 Zyklen), und 
- die Elektrolyte degradieren praktisch nicht.
*****

#### Stationäre Batteriespeicher im Energiesystem

Stationäre **Battery Energy Storage Systems** (*BESS*) werden eingesetzt für:

{{1}}
- **Regelenergie** (*FCR*, *aFRR*): Batteriespeicher reagieren in Sekundenbruchteilen auf Frequenzabweichungen und sind damit prädestiniert für Primärregelleistung. Dieses Marktsegment war in den letzten Jahren einer der wichtigsten Treiber für den Zubau stationärer Speicher in Deutschland.

{{2}}
- **Spitzenlastkappung** (*Peak Shaving*): Industriekunden zahlen Netzentgelte, die sich an der höchsten bezogenen Lastspitze orientieren (Leistungspreis). Ein Batteriespeicher kann diese Spitzen kappen und so Kostenersparnisse erzielen.

{{3}}
- **Eigenverbrauchsoptimierung**: In Kombination mit einer PV-Anlage speichert ein BESS den tagsüber erzeugten Solarstrom und stellt ihn abends und nachts bereit – besonders relevant für gewerbliche und industrielle Kunden mit hohem Eigenverbrauchsanteil.

{{4}}
- **Arbitrage**: Der Speicher lädt bei niedrigen Strompreisen und entlädt bei hohen Preisen. Mit zunehmender Preisvolatilität am Spotmarkt wächst das Erlöspotenzial dieses Geschäftsmodells.

{{5}}
- **Netzdienstleistungen**: Blindleistungsbereitstellung, Schwarzstartfähigkeit, Spannungsstützung – diese Systemdienstleistungen gewinnen an Bedeutung, je mehr rotierende Masse (konventionelle Kraftwerke) aus dem Netz verschwindet.

{{6}}
- In der Praxis werden diese Anwendungen oft **gestapelt** (*revenue stacking*): Dabei wird der Speichereinsatz über mehrere Erlösströme optimiert – z. B. Regelenergie in den Nachtstunden, Eigenverbrauchsoptimierung tagsüber und *Peak Shaving* während der Lastspitzen.

{{7}}
- Batteriespeicher werden oft mit anderen Anlagen kombiniert, um den **Netzanschluss voll auszunutzen**. (vgl. Planungen Katherina Reiche zu *kapazitätslimitierten* Netzgebieten)

#### Kostenentwicklung und LCOS

Die Kosten für Lithium-Ionen-Batterien sind in den vergangenen 15 Jahren dramatisch gefallen – von  etwa 1 500 \$/kWh (Zellkosten, ca. 2010) auf knapp über 100 \$/kWh (2025). Diese Lernkurve folgt annähernd einem konstanten prozentualen Preisrückgang pro Verdopplung der kumulierten Produktionskapazität.

![](./fig/blombergnef_liion_price.webp "Preisentwicklung von Li-Ionen Speichern nach [BloombergNEF](https://about.bnef.com/insights/clean-transport/new-record-lows-for-battery-prices/)")

{{1}}
*****
Die **Stromgestehungskosten eines Speichers** (*Levelized Cost of Storage*, *LCOS*) lassen sich vereinfacht wie folgt abschätzen:

$$
LCOS = \frac{\text{Investitionskosten} + \text{Betriebskosten (Barwert)}}{\text{Gesamte entladene Energiemenge (Lebensdauer)}}
$$

Die gesamte entladene Energiemenge ergibt sich aus der nutzbaren Kapazität, der Anzahl der Zyklen über die Lebensdauer und dem Entladewirkungsgrad.

**Berechnungsaufgabe: LCOS abschätzen**

Ein stationärer Batteriespeicher hat folgende Kennzahlen:

- Nutzbare Kapazität: 2 MWh
- Investitionskosten: 400 000 €
- Betriebskosten (gesamt, vereinfacht): 100 000 € über die Lebensdauer
- Zyklen über die Lebensdauer: 5 000 Vollzyklen
- Roundtrip-Wirkungsgrad: 90 %

Schätzen Sie die LCOS in €/MWh.

[[...]]
[[?]] Hinweis: Gesamte entladene Energiemenge = Kapazität × Zyklen × Wirkungsgrad.
[[?]] Entladene Energie = 2 MWh × 5 000 × 0,90 = 9 000 MWh. LCOS = (400 000 + 100 000) / 9 000 ≈ 56 €/MWh.
@approx(`55.55`)
*****

{{2}}
*****
**Berechnungsaufgabe: Peak Shaving dimensionieren**

Ein Industrieunternehmen hat eine maximale Lastspitze von 1 200 kW, die typischerweise für 30 Minuten auftritt. Ohne Speicher zahlt das Unternehmen einen Leistungspreis von 120 €/(kW·a) auf diese Spitze. Der Batteriespeicher soll die Lastspitze auf 800 kW begrenzen.

Welche Mindest-Leistung (in kW) und welche Mindest-Kapazität (in kWh) muss der Speicher haben? Wie hoch ist die jährliche Einsparung beim Leistungspreis?

Mindestleistung (kW):

[[ 400 ]]
[[?]] Die Differenz zwischen maximaler Lastspitze und Ziellastgrenze: 1 200 kW − 800 kW = 400 kW.

Mindestkapazität (kWh):

[[ 200 ]]
[[?]] Der Speicher muss 400 kW über 30 Minuten liefern: 400 kW × 0,5 h = 200 kWh.

Jährliche Einsparung beim Leistungspreis (€):

[[ 48000 ]]
[[?]] Eingesparte Leistung: 400 kW. Einsparung: 400 kW × 120 €/(kW·a) = 48 000 €/a.
@inList(`48000; 48 000`)
*****

### 3.6 Wasserstoff und *Power-to-X*

Wasserstoff ist prinzipiell in der Lage ist, erneuerbare Energie in sehr großen Mengen und über lange Zeiträume zu speichern. Gleichzeitig ist die Round-Trip-Efficiency Strom mit 25–40 % deutlich schlechter als bei Batteriespeichern.

#### Brennstoffzelle

In einer Brennstoffzelle läuft die **exotherme Reaktion** von Wasserstoff mit Sauerstoff unter Bildung Wasser in zwei Schritten räumlich getrennt voneinander ab. 

{{1}}
*****
Dazu wird die **Anode** als **Kathalysator** ausgeführt, um die **Aktivierungsenergie** zu senken. Diese wird auf zwei Wegen mit einer **Kathode** verbunden. Erstens, über eine elektrisch leitende Verbindung (Kabel) und, zweitens, über eine Ionen-leitende Verbindung (Elektrolyt). Man spricht von **elektrochemischer Energiewandlung**:

$$
\text{H}_2 + \frac{1}{2}\,\text{O}_2 \longrightarrow \text{H}_2\text{O} + \text{elektrische Energie} + \text{Wärme}
$$
*****

{{2}}
*****
Beschriften Sie das Schema mit den Begriffen **Elektrolyt, Anode** und  **Kathode**.

<!-- data-show-partial-solution -->
``` ascii Grundprinzip der Brennstoffzelle am Beispiel Polymermembranbrennstoffzelle (PEM-FC).

                e⁻→         e⁻→               .-.             e⁻→             e⁻→
              +------------------------------( V )-------------------------------+
              |                               '-'                                |
              |                                                                  |
   +----------+-----------+-------------------------------------------+----------+-----------+
   |                      |                                           |                      |
   |                      |                                           |                      |
   |                      |                                           |                      |
   |                      |                       H⁺→                 |                      |
   |                      |    H⁺→                                    |                      |
   |                      |                                           |                      |
   |  H₂ → 2H⁺ + 2e⁻      |                                           | ½O₂ + 2H⁺ + 2e⁻→ H₂O |
   |                      |                H⁺→                        |                      |
   |                      |                                           |                      |
   |                      |                                           |                      |
   |                      |      H⁺→                       H⁺→        |                      |
   |                      |                                           |                      |
   |                      |                                           |                      |
   +----------------------+-------------------------------------------+----------------------+
            ↑                                                                 ↑    ↓
            H₂                                                                O₂  H₂O
    Zufuhr von Wasserstoff                                              Zufuhr von Sauerstoff
                                                                        Abfuhr von Wasserdampf

  " [[ Anode          ]] " " [[ Elektrolyt                        ]] " " [[ Kathode       ]] "


```
*****

#### Elektrolyseur

Die **Elektrolyse** kehrt den Prozess um und spaltet Wasser mit Hilfe elektrischer Energie in Wasserstoff und Sauerstoff:

$$
2 \, \text{H}_2\text{O} \xrightarrow{\text{Strom}} 2 \, \text{H}_2 + \text{O}_2
$$

Manche Brennstoffzellen sind reversibel als Elektrolyseur einsetzbar.

{{1}}
*****
Die drei wichtigsten Elektrolyse-Technologien unterscheiden sich in Betriebstemperatur, Elektrolytmaterial und Flexibilität:

| Typ             | Elektrolyt            | Temperatur | Wirkungsgrad | Flexibilität | Reifegrad     |
|-----------------|-----------------------|------------|--------------|--------------|---------------|
| Alkalisch (AEL) | Kalilauge (flüssig)   | 60–90 °C   | 60–70 %      | mittel       | kommerziell   |
| PEM             | Polymermembran (fest) | 50–80 °C   | 55–70 %      | hoch         | kommerziell   |
| Festoxid (SOEC) | Keramik (fest)        | 700–900 °C | 75–85 %      | niedrig      | Demonstration |
*****

{{3}}
Die **PEM-Elektrolyse** (*Proton Exchange Membrane*) ist besonders gut geeignet für den Betrieb mit fluktuierenden erneuerbaren Energien, weil sie sehr schnell auf Lastwechsel reagieren kann. Die **Festoxid-Elektrolyse** (*Solid Oxide Electrolysis Cell*, SOEC) erreicht den höchsten elektrischen Wirkungsgrad, benötigt aber eine externe Wärmequelle auf hohem Temperaturniveau und verträgt keine schnellen Lastwechsel.

#### Beispiel H₂Powercell

Das Unternehmen H₂Powercell bietet reversible PEM Zellen mit einer elektrischen Anschlussleistung von 

- 40 kW im Elektrolysebetrieb und einer 
- Brennstoffzellenleistung von 5 kW an. 

Die PEM Aggregate können einzeln getauscht und im Werk überholt werden. Einsatzbereich sind vernetzte Energiesysteme mit der Notwendigkeit zur Energiespeicherung oder auch Wasserstoff-Tankstellen mit eigener Wasserstoffproduktion. Wärme kann in beiden Betriebsmodi für Heizzwecke ausgekoppelt werden.

![](./fig/h2pc_stack.jpg "PEM Stack von [H₂Powercell](https://h2powercell.de).")
![](./fig/h2pc_tst.jpg "PEM Stack Teststand.")
![](./fig/h2pc_gasaufbereitung.jpg "Gasaufbereitung auf der Rückseite des Teststands.")
![](./fig/h2pc_container.jpg "Containerlösung vor der Auslieferung.")

#### Wasserstoff-Farbenlehre
<!--
@grey: grau<!-- style="color: grey"-->
@blue: blau<!-- style="color: blue"-->
@turq: türkis<!-- style="color: turquoise"-->
@green: grün<!-- style="color: green"-->
-->

In der energiepolitischen Diskussion hat sich eine **Farbcodierung** für Wasserstoff etabliert, die die Art der Herstellung kennzeichnet (vereinfacht):

``` ascii Wasserstoff-Farbenlehre
                                                                    
  +----------+  
  |" @grey  "|  Erdgas-Reformierung              CO2 in Atmosphäre  
  |          |  (ohne CCS)           ----------> hohe Emissionen    
  +----------+                                                      
                                                                    
  +----------+  
  |" @blue  "|  Erdgas-Reformierung              CO2 wird           
  |          |  + CCS (CO2-Abscheidung) -------> gespeichert        
  +----------+                                                      
                                                                    
  +----------+  
  |" @turq  "|  Methanpyrolyse                   fester Kohlenstoff  
  |          |  (thermische Spaltung) ---------> kein CO2           
  +----------+                                                      
                                                                    
  +----------+  
  |" @green "|  Elektrolyse mit                  keine direkten     
  |          |  erneuerbarem Strom   ----------> Emissionen         
  +----------+                                                      
```

{{1}}
![](./fig/ocenic2025.png "Wasserstoff-Farbcode in Abhängigkeit der Klimagasintensität[^ocenic2025].")

{{2}}
Nur **grüner Wasserstoff** ist langfristig mit den Klimazielen vereinbar. Blauer Wasserstoff wird als Brückentechnologie diskutiert, ist aber wegen der Abhängigkeit von Erdgas und der Unsicherheit bei der dauerhaften CO₂-Speicherung (*Carbon Capture and Storage*, CCS) umstritten.

[^ocenic2025]: Ocenic, E.-L., & Tantau, A. (2023). Redefining the Hydrogen „Colours“ based on Carbon Dioxide Emissions: A New Evidence-Based Colour Code. Proceedings of the International Conference on Business Excellence, 17(1), 111–121. https://doi.org/10.2478/picbe-2023-0013 

#### Die *Hydrogen Ladder*

Nicht jede Anwendung, die theoretisch mit Wasserstoff betrieben werden kann, sollte das auch tun. Die **Hydrogen Ladder** (entwickelt von Michael Liebreich, Berater in der Energiebranche) ordnet Anwendungen nach der Sinnhaftigkeit des Wasserstoffeinsatzes – nicht streng wissenschaftlich, aber viel beachtet und gut als Diskussionsimpuls nutzbar.

![](./fig/hydrogenladder50.png "Hydrogen Ladder 5.0 von [Michael Liebreich](https://www.linkedin.com/pulse/hydrogen-ladder-version-50-michael-liebreich/).")

{{1}}
Die Grundregel: **Direkte Elektrifizierung** ist fast immer effizienter als der Umweg über Wasserstoff. Dort, wo direkte Elektrifizierung nicht möglich oder nicht praktikabel ist – in der chemischen Industrie, in der Stahlproduktion, in der Langstreckenluftfahrt und bei der saisonalen Speicherung – hat Wasserstoff seinen berechtigten Platz.

{{2}}
*****
Interessant ist auch der Vergleich mit älteren Versionen.

![](./fig/HydrogenLadderDevelopment.png "Vergleich mit [Version 4.0](https://www.linkedin.com/pulse/clean-hydrogen-ladder-v40-michael-liebreich/).")
*****

#### *Power-to-X*

*Power-to-X* bezeichnet die Umwandlung von (erneuerbarem) Strom in andere Energieträger oder chemische Grundstoffe:

{{1}}
- ***Power-to-Gas*:** Strom → Elektrolyse → Wasserstoff → ggf. Methanisierung (mit CO₂) → synthetisches Methan (CH₄). Das synthetische Methan kann in das bestehende Erdgasnetz eingespeist werden.

{{2}}
- ***Power-to-Liquid*:** Strom → Wasserstoff → Fischer-Tropsch-Synthese oder Methanolsynthese → synthetische Kraftstoffe (Kerosin, Diesel). Besonders relevant für die Dekarbonisierung des Luft- und Seeverkehrs.

{{3}}
- ***Power-to-Ammonia*:** Strom → Wasserstoff → Haber-Bosch-Verfahren → Ammoniak (NH₃). Ammoniak ist ein wichtiger Grundstoff der Chemieindustrie und wird als Wasserstoff-Transportmedium diskutiert.

{{4}}
*****
Die folgende Darstellung zeigt die ungefähre **Wirkungsgradkette** von Windstrom über Wasserstoff zu verschiedenen Endprodukten und deren Rückverstromung:

``` ascii Wirkungsgradkette Power-to-X (Richtwerte).
                                                                    
       Windstrom                                                         
         100 %                                                           
          |                                                              
          v                                                              
       Elektrolyse (PEM)       ~65 %                                     
          |                                                              
          v                                                              
       Wasserstoff (H2)         65 %                                     
          |                                                              
          +----------+-----------+-----------+                           
          |          |           |           |                           
          v          v           v           v                           
       Direkte    Methan-     Fischer-    Rückver-                       
       Nutzung    isierung    Tropsch     stromung                       
       (Indus-    ~80 %       ~60 %       (GuD)                          
        trie)        |           |        ~55 %                          
        65 %         v           v           |                           
                  synth.      synth.         v                           
                  Methan      Kraftst.    Strom                          
                  52 %        39 %        36 %                           
```
*****

#### Selbsttest

Welche Aussagen zur Wasserstofftechnologie sind korrekt?

[[x]] Der Roundtrip-Wirkungsgrad der Kette Strom → Wasserstoff → Strom liegt bei etwa 25–40 %.
[[ ]] Grüner Wasserstoff wird durch Erdgas-Reformierung mit CCS hergestellt.
[[x]] Die PEM-Elektrolyse eignet sich besonders gut für den Betrieb mit fluktuierenden erneuerbaren Energien.
[[ ]] Wasserstoff ist für die Gebäudeheizung effizienter als eine Wärmepumpe.
[[x]] Power-to-Liquid kann synthetisches Kerosin für den Luftverkehr erzeugen.

### Zusammenfassung Modul 3

{{1}}
- **Speichertechnologien unterscheiden sich fundamental** in Kapazität, Leistung, Entladezeit, Wirkungsgrad und Kosten. Es gibt keinen universellen Speicher – die richtige Technologie hängt vom Anwendungsfall ab.

{{2}}
- **Pumpspeicher** sind bewährt und effizient, aber wegen der geringen Leistungsdichte der Speicherbecken eher Regelorgane. **Druckluftspeicher** und **Carnot-Batterien** sind interessante Alternativen für den mehrstündigen Bereich, aber noch nicht breit kommerziell verfügbar.

{{3}}
- **Lithium-Ionen-Batterien** (insbesondere LFP) dominieren den Markt für stationäre Batteriespeicher im Bereich von Minuten bis wenigen Stunden. Sie ermöglichen Regelenergievermarktung, *Peak Shaving*, Eigenverbrauchsoptimierung und Arbitragehandel – idealerweise als gestapelte Erlösmodelle (*revenue stacking*).

{{4}}
- **Redox-Flow-Batterien** bieten unabhängige Skalierung von Leistung und Kapazität und eignen sich für längere Entladezeiten, sind aber teurer und weniger effizient als Lithium-Ionen-Systeme.

{{5}}
- **Wasserstoff und *Power-to-X*** schließen die Lücke der saisonalen Speicherung und der industriellen Dekarbonisierung (Grundstoffchemie, Stahlerzeugung). Der niedrige Roundtrip-Wirkungsgrad begrenzt den sinnvollen Einsatz auf Anwendungen, für die keine effizientere Alternative existiert.

{{6}}
- Die **Kostenentwicklung** bei Batteriespeichern folgt einer steilen Lernkurve. Die *LCOS* sind in vielen Anwendungsfällen bereits heute wettbewerbsfähig mit konventionellen Flexibilitätsoptionen.

### Abschluss-Quiz Modul 3

**Frage 1:** Welche Kennzahl beschreibt das Verhältnis von entnommener zu eingespeicherter Energie eines Speichers?

[( )] Zyklenlebensdauer
[(x)] Roundtrip-Wirkungsgrad
[( )] Selbstentladerate
[( )] Energiedichte
[[?]] Der Roundtrip-Wirkungsgrad (*round-trip efficiency*) gibt an, wie viel der eingespeicherten Energie bei der Entladung wieder verfügbar ist.

**Frage 2:** Warum eignet sich Lithium-Eisenphosphat (LFP) besonders für stationäre Speicher?

[[ ]] LFP hat die höchste Energiedichte aller Lithium-Ionen-Zellchemien.
[[x]] LFP bietet eine hohe Zyklenlebensdauer.
[[x]] LFP hat eine gute thermische Stabilität (Sicherheit).
[[x]] LFP vermeidet die kritischen Rohstoffe Kobalt und Nickel.
[[ ]] LFP hat die niedrigste Selbstentladung aller Batterietypen.
[[?]] NMC und NCA haben eine höhere Energiedichte als LFP – aber für stationäre Anwendungen zählen Lebensdauer, Sicherheit und Kosten mehr als Gewicht.

**Frage 3:** Bei einer Redox-Flow-Batterie wird die Kapazität bestimmt durch …

[(x)] … das Volumen der Elektrolyt-Tanks.
[( )] … die Fläche des Zellstacks.
[( )] … die Anzahl der Lade-/Entladezyklen.
[[?]] Bei der Redox-Flow-Batterie sind Leistung (Stack-Fläche) und Kapazität (Tank-Volumen) unabhängig skalierbar.

**Frage 4:** Ein Pumpspeicherkraftwerk hat ein Oberbecken mit 2 Millionen Kubikmetern Wasser und einem Höhenunterschied von 400 m. Welchen theoretischen Energieinhalt hat der Speicher (ohne Verluste, $g = 9{,}81 \, \text{m/s}^2$)?

[( )] ca. 1 090 MWh
[( )] ca. 1 500 MWh
[(x)] ca. 2 180 MWh
[( )] ca. 3 270 MWh
[[?]] $E = 1000 \cdot 2 \cdot 10^6 \cdot 9{,}81 \cdot 400 = 7{,}85 \cdot 10^{12} \, \text{J} = 7{,}85 \cdot 10^{12} / 3{,}6 \cdot 10^6 \approx 2\,180 \, \text{MWh}$.

**Frage 5:** Welche Aussage zur *Hydrogen Ladder* ist korrekt?

[( )] Wasserstoff ist für alle Anwendungen die effizienteste Lösung.
[( )] Wasserstoff eignet sich am besten für die Gebäudeheizung.
[(x)] Wasserstoff ist dort sinnvoll, wo direkte Elektrifizierung nicht möglich ist – z. B. in der Stahl- und Düngemittelproduktion oder der Langstreckenluftfahrt.
[( )] Wasserstoff hat einen höheren Roundtrip-Wirkungsgrad als Lithium-Ionen-Batterien.
[[?]] Direkte Elektrifizierung ist fast immer effizienter. Wasserstoff hat seinen Platz dort, wo keine bessere Alternative existiert.

**Frage 6:** Was bedeutet *Revenue Stacking* im Kontext stationärer Batteriespeicher?

[( )] Die Stapelung von Batteriemodulen zur Erhöhung der Kapazität.
[(x)] Die gleichzeitige Nutzung eines Speichers für mehrere Erlösquellen (z. B. Regelenergie, Peak Shaving, Arbitrage).
[( )] Die Kombination verschiedener Zellchemien in einem System.
[( )] Die Staffelung der Einspeisevergütung nach dem EEG.
[[?]] Beim *Revenue Stacking* optimiert der Microgrid Controller den Speichereinsatz über mehrere Erlösströme gleichzeitig – das verbessert die Wirtschaftlichkeit erheblich.

**Frage 8:** Ein BESS mit 5 MWh nutzbarer Kapazität und 90 % Roundtrip-Wirkungsgrad durchläuft 365 Vollzyklen pro Jahr über eine Lebensdauer von 15 Jahren. Wie hoch ist die gesamte entladene Energiemenge über die Lebensdauer?

[( )] 24 638 MWh
[(x)] 24 638 MWh
[( )] 27 375 MWh
[( )] 20 000 MWh
[[?]] 5 MWh × 365 Zyklen/a × 15 a × 0,90 = 24 637,5 MWh ≈ 24 638 MWh.
## Modul 4: Energiemärkte, Marktdesign und Regulierung

> **Block 4 – Tag 2, Vormittag (ca. 2 × 90 Minuten)**
>
> Dieses Modul führt in Struktur, Funktionsweise und Regulierung der deutschen und europäischen Energiemärkte ein. Das Verständnis von Preisbildung, Marktprodukten und regulatorischen Rahmenbedingungen ist Voraussetzung für den wirtschaftlichen Einsatz energiewirtschaftlicher Assets.
>
> Das Modul gliedert sich in zwei Teile: Der erste Teil (4.1–4.4) behandelt Marktstruktur, Preisbildung, Regelenergie und Regulierung. Der zweite Teil (4.5–4.7) wendet sich Dezentralisierung, Flexibilitätsvermarktung und dem Einsatz von KI im Energiesystem zu.

### 4.1 Merit Order und Preisbildung auf Strommärkten

Aus mikroökonomischen Überlegungen kennt man die sogenannte **Grenzkostenfunktion**. Im Strommarkt existiert diese Funktion fast lehrbuchartig und wird als **Merit-Order** bezeichnet. Sie erklärt, warum der Strompreis an der Börse im Viertelstundentakt variiert und sie bestimmt, welche Anlagen wann ans Netz gehen.

#### Aufbau der Merit-Order
<!-- 
bk:      [[ (BK) | EE | GT | GuD | SK ]] 
ee:      [[ BK | (EE) | GT | GuD | SK ]] 
gt:      [[ BK | EE | (GT) | GuD | SK ]] 
gud:     [[ BK | EE | GT | (GuD) | SK ]] 
sk:      [[ BK | EE | GT | GuD | (SK) ]]
-->

Im liberalisierten Strommarkt bieten Kraftwerksbetreiber ihre Erzeugungskapazitäten auf einem Marktplatz an. Die entscheidende Frage ist: **Zu welchem Preis** sind sie bereit zu liefern?

{{1}}
*****
Ein rational handelnder Erzeuger bietet seine Kapazität zu **mindestens seinen variablen Grenzkosten** (Betriebsminimum) an – also zu den Kosten, die durch die Erzeugung einer zusätzlichen Megawattstunde entstehen. Fixkosten (Kapitalkosten, Abschreibungen) spielen für die kurzfristige Einsatzentscheidung keine Rolle; sie fallen unabhängig davon an, ob das Kraftwerk einspeist oder nicht. Langfristig müssen sie jedoch über Deckungsbeiträge gedeckt werden.
*****

{{2}}
*****
Die wichtigsten Kostentreiber der variablen Grenzkosten sind:

- **Brennstoffkosten:** Abhängig von Brennstoffpreis und Wirkungsgrad des Kraftwerks.
- **CO₂-Kosten:** Der Kraftwerksbetreiber benötigt Emissionszertifikate (EU-ETS) für jede Tonne ausgestoßenes CO₂. Bei einer Gasturbine mit Wirkungsgrad $\eta$ und einem spezifischen CO₂-Emissionsfaktor $e$ gilt:

$$GK_{Brennstoff + CO_2} = \frac{p_{Brennstoff}}{\eta} + e \cdot \frac{p_{CO_2}}{\eta}$$

- **Variable Betriebskosten** (z. B. Startkosten, die den Wartungsintervall verkürzen, Hilfsenergie): in der Regel gering im Vergleich zu Brennstoff- und CO₂-Kosten.
*****

{{3}}
*****
Ordnet man alle verfügbaren Kraftwerkseinheiten nach aufsteigenden Grenzkosten und stellt ihre kumulierte Kapazität auf der x-Achse dar, entsteht die **Merit-Order-Kurve** – eine aufsteigende Angebotskurve für Strom.

**Schätzen Sie die mögliche Reihenfolge** der Angebotskurve in einem Szenario mit eher hohen Emissionszertifikatepreisen (→ *partial fuel switch*, möglicherweise müssen Sie ein bisschen ausprobieren).

<!-- data-show-partial-solution -->
``` ascii Merit-Order: Preisbildung im Uniform-Pricing-Verfahren.
   Preis                                                                      
  (€/MWh)                                                                     
     |                                                                        
 210 |-----------+                                                            
     |           |  Nachfrage                                                        Angebot
 180 |           +-----------------+                                             +------------------+
     |                             |                                             |                  |
 150 |                             +------------------------------+              |                  |
     |              market clearing price                         |              |                  |
 120 |<------------------------------------------------------ +---*--------------+                  |
     |                                                        |   |              |                  |
  90 |                                                        |   +-----------+  |                  |
     |                                     +------------------+               |  |                  |
  60 |"      @ee       " "       @bk      "|"     @gud       "|"       @sk      "|"      @gt       "|
     |                  +------------------+                  |               |  |                  |
  30 |                  |                  |                  |               +--|------------+     |
     |                  |                  |                  |                  |            |     |
   0 +------------------+------------------+------------------+------------------+------------------+>
                                                                                                 Menge
                                                                                                  (MW)
                                                                                                
                                                                           
                                                                                   


  BK = Braunkohle, EE = Erneuerbare Energie,  GT = Gasturbine, 
  GuD = Gas und Dampf Kombikraftwerk, SK = Steinkohlekraftwerk
```



*****

{{4}}
??[](https://pv238554.fh-muenster.io/energiewirtschaft/merit-order-deutschland.html "Interaktives Modell einer Merit Order für Deutschland.")

#### Uniform Pricing – Ein Preis für alle

Das europäische Strombörsenmodell (z. B. EPEX SPOT) verwendet das **Uniform-Pricing-Verfahren** (auch: *Marginalpreisverfahren* oder *Pay-as-Cleared*). Dabei gilt:

{{1}}
> Alle Anbieter, die im Markt zum Zuge kommen, erhalten **denselben Preis** – den Preis des zuletzt benötigten, teuersten Kraftwerks. Dieses Kraftwerk heißt **Grenzkraftwerk** (*marginal unit*).

{{2}}
*****
Das Grenzkraftwerk erzielt damit genau seinen Gebotspreis (gleich seinen variablen Grenzkosten) und macht **gerade keinen Deckungsbeitrag**. Alle günstigeren Kraftwerke erhalten einen Preis oberhalb ihrer Grenzkosten und erzielen eine sogenannte **Inframarginalrente** (auch: Produzentenrente).

``` ascii Merit-Order: Inframarginalrente beim Uniform Pricing.
   Preis                                                                      
  (€/MWh)                                                                     
     |                                                                        
 210 |-----------+                                                            
     |           |  Nachfrage                                                        Angebot
 180 |           +-----------------+                                             +------------------+
     |                             |                                             |                  |
 150 |                             +------------------------------+              |                  |
     |            Inframarginalrente                              |              |                  |
 120 |........................................................+---*--------------+                  |
     |::::::::::::::::::::::::::::::::::::::::::::::::::::::::|   |              |                  |
  90 |::::::::::::::::::::::::::::::::::::::::::::::::::::::::|   +-----------+  |                  |
     |:::::::::::::::::::::::::::::::::::::+------------------+               |  |                  |
  60 |:::::::::::::::::::::::::::::::::::::|                  |               |  |                  |
     |::::::::::::::::::+------------------+                  |               |  |                  |
  30 |::::::::::::::::::|                  |                  |               +--|------------+     |
     |::::::::::::::::::|                  |                  |                  |            |     |
   0 +------------------+------------------+------------------+------------------+------------------+>
                                                                                                 Menge
                                                                                                  (MW)
  BK = Braunkohle, EE = Erneuerbare Energie,  GT = Gasturbine, 
  GuD = Gas und Dampf Kombikraftwerk, SK = Steinkohlekraftwerk
```
*****

{{3}}
*****
Das **Uniform-Pricing-Verfahren** hat aus volkswirtschaftlicher Sicht wichtige Eigenschaften:

- Es setzt **effiziente Einsatzanreize**: Jede Anlage, deren Grenzkosten unter dem Marktpreis liegen, wird eingesetzt; jede, deren Kosten darüber liegen, nicht. Das ist die gesamtwirtschaftlich optimale Dispatch-Entscheidung.
- Es ermöglicht die **Deckung der Fixkosten** über Inframarginalrenten – zumindest wenn der Markt ausreichend Stunden mit hohem Preis bietet.
- Es schafft **Liquidität**: Einheitliche Preissignale sind für Handelsteilnehmer leicht zu verarbeiten.
*****

#### Pay-as-Bid – Eine Alternative?

Beim **Pay-as-Bid-Verfahren** erhält jeder Anbieter genau den Preis, den er selbst geboten hat. Es gibt also keinen einheitlichen Marktpreis.

{{1}}
*****
Auf den ersten Blick erscheint dieses Verfahren „fairer" – warum soll ein Windpark 120 €/MWh erhalten, wenn sein Gebot bei 0 €/MWh lag? In der Praxis hat Pay-as-Bid jedoch gravierende Nachteile[^tierney2008]:

- **Strategisches Bieten:** Anbieter haben Anreize, nicht ihre wahren Grenzkosten zu bieten, sondern einen strategisch erhöhten Preis. Das führt zur Informationsverzerrung und kann im Ergebnis teurer sein als Uniform Pricing.
- **Ineffizienter Dispatch:** Wenn Kraftwerke ihre Gebote strategisch überhöhen, ist nicht sichergestellt, dass das günstigste Angebot zum Zuge kommt.
- **Geringere Liquidität und Markttransparenz.**

``` ascii Merit-Order: Mögliche Effekte des Pay-As-Bid Verfahrens.
   Preis                                                                      
  (€/MWh)                                                                     
     |                                                                        
 210 |-----------+                                                            
     |           |  Nachfrage                                                        Angebot
 180 |           +-----------------+                                             +- - - - - - - - - +
     |                             |                                             |                  |
 150 |                             +-------+- - - - - - - - - +---*--------------+                  |
     |                  +------------------+                  |:::|              |                  |
 120 |------------------+::::::::::::::::::|                  |:::|              |                  |
     |::::::::::::::::::|::::::::::::::::::|                  |:::|              |                  |
  90 |::::::::::::::::::|::::::::::::::::::|                  |:::+-----------+  |                  |
     |- - - - - - - - - +::::::::::::::::::|                  |:::            |  |                  |
  60 |                  |::::::::::::::::::|                  |:::            |  |                  |
     |                  +- - - - - - - - - +                  |:::            |  |                  |
  30 |                  |                  |                  |:::            +--|------------+     |
     |                  |                  |                  |:::               |            |     |
   0 +------------------+------------------+------------------+ - - - - - - - - -+------------------+>
                                                                                                 Menge
  - - - variable Kosten                                                                           (MW)
  BK = Braunkohle, EE = Erneuerbare Energie,  GT = Gasturbine, 
  GuD = Gas und Dampf Kombikraftwerk, SK = Steinkohlekraftwerk
```


*****

{{2}}
*****
Gleichwohl wird Pay-as-Bid in einigen Märkten eingesetzt – insbesondere auf **Regelenergiemärkten** und den EEG Ausschreibungen der Bundesnetzagentur, wo andere Überlegungen (Vollkostengebote) überwiegen können. Auf dem deutschen und europäischen Day-Ahead-Spotmarkt gilt jedoch durchgängig das Uniform-Pricing-Verfahren.
*****

[^tierney2008]: Tierney, S. F., Schatzki, T., & Mukerji, R. (2008). Uniform-pricing versus pay-as-bid in wholesale electricity markets: does it make a difference?. New York ISO, 5. http://kylewoodward.com/blog-data/pdfs/references/tierney+schatzki+mukerji-new-york-iso-2008A.pdf

#### Der Infeed-Effekt erneuerbarer Energien

Erneuerbare Energien – insbesondere Wind- und Photovoltaik – haben nahezu **keine variablen Grenzkosten**. Sie bieten daher zum Preis von null (oder sogar negativ, um Einspeisevorrang zu sichern) und werden bei der Auktion stets zuerst eingesetzt.

{{1}}
*****
``` ascii Merit-Order-Effekt: Einspeisung erneuerbarer Energien senkt den Gleichgewichtspreis.
   Preis                                                                      
  (€/MWh)                                                                     
     |                                                                        
 210 |-----------+                                                            
     |           |  Nachfrage                                                    
 180 |           +-----------------+                                             
     |                             |                                             
 150 |                             +------------------------------+              
     |                                                            |                   Angebot
 120 |                                                            |              +------------------+
     |                                                            |              |                  |
  90 |                                                            +-----------+  |                  |
     |........................................................+---------------*--+                  |
  60 |::::::::::::::::::::::::::::::::::::::::::::::::::::::::|               |  |                  |
     |:::::::::::::::::::::::::::::::::::::+------------------+               |  |                  |
  30 |:::::::::::::::::::::::::::::::::::::|                  |               +--|------------+     |
     |:::::::::::::::::::::::::::::::::::::|                  |                  |            |     |
   0 +-------------------------------------+------------------+------------------+------------------+>
                             Ausbau EE --->|                                                     Menge
                                                                                                  (MW)
  BK = Braunkohle, EE = Erneuerbare Energie,  GT = Gasturbine, 
  GuD = Gas und Dampf Kombikraftwerk, SK = Steinkohlekraftwerk
```
*****

{{2}}
*****
Der Mechanismus: Wenn Wind- und Solarstrom in großen Mengen ins Netz einspeisen, werden hochpreisige Kraftwerke (z. B. Gaskraftwerke) aus der Merit Order **herausgedrängt**. Das Grenzkraftwerk ist nun ein günstigeres Steinkohlekraftwerk – der Marktpreis sinkt. Dieser Zusammenhang heißt **Merit-Order-Effekt** oder **Infeed-Effekt**.
*****

{{3}}
****
Die gesamtwirtschaftlichen Konsequenzen des Merit-Order-Effekts sind vielschichtig:

- **Kurzfristig:** Strom wird günstiger – gut für Verbraucher und exportintensive Industrien.
- **Für konventionelle Erzeuger:** Sinkende Preisniveaus gefährden die Deckung der Fixkosten; Gaskraftwerke geraten trotz ihrer Flexibilität unter wirtschaftlichen Druck.
- **Für die Systemstabilität:** Wenn flexible Kraftwerke nicht mehr wirtschaftlich betrieben werden können, droht ein Kapazitätsproblem für Stunden ohne ausreichend Wind und Sonne (sogenannte **Dunkelflaute**).
- **Für EE-Betreiber selbst:** In Stunden hoher EE-Einspeisung sind die Marktpreise niedrig oder negativ – die eigene Erzeugung drückt den eigenen Erlös.
****

{{4}}
> **Negative Strompreise** entstehen, wenn die Summe aus Erneuerbarer Einspeisung und **Must Run Leistung** (z. B. aus Wärme-Lieferverpflichtungen oder durch Mindestlastpunkte) die Nachfrage übersteigt. Negative Preise sind ein Marktsignal für systemischen Überschuss und eine wichtige Information für Investitionsentscheidungen in Speicher und Flexibilitätsoptionen.

#### Zusammenfassung

{{1}}
- Die **Merit-Order-Kurve** ordnet alle verfügbaren Kraftwerke nach aufsteigenden variablen Grenzkosten. Der Schnittpunkt mit der Nachfrage bestimmt den Marktpreis.
{{2}}
- Im **Uniform-Pricing-Verfahren** erhalten alle eingesetzten Kraftwerke den Preis des teuersten benötigten Grenzkraftwerks. Das setzt effiziente Dispatch-Anreize und ermöglicht Inframarginalrenten.
{{3}}
- **Pay-as-Bid** führt zu strategischem Bietverhalten und möglicherweise zu ineffizientem Dispatch.
{{4}}
- Der **Merit-Order-Effekt** beschreibt, wie erneuerbare Energien mit nahezu null Grenzkosten den Marktpreis senken, indem sie teurere konventionelle Kraftwerke aus dem Markt drängen.
{{5}}
- **Negative Strompreise** sind ein Marktsignal für systemischen Überschuss und können bei starker EE-Einspeisung und geringer Flexibilität der Residuallast auftreten.
{{6}}
- Der Merit-Order-Mechanismus bildet die Grundlage für das Verständnis von Dispatch-Entscheidungen, Hedging-Strategien und der Bewertung von Kraftwerks-Assets.

#### Selbsttest

**Preisbildung:**

Gegeben sei eine Merit Order mit kumulierten Kapazitäten: Wind/Solar bis 300 MW zu 0 €/MWh, Braunkohle bis 800 MW zu 30 €/MWh, Steinkohle bis 1.200 MW zu 60 €/MWh, Gas-GuD bis 1.500 MW zu 85 €/MWh. Die Nachfrage beträgt 950 MW. Welcher Marktpreis ergibt sich im Uniform-Pricing-Verfahren?

[( )] 0 €/MWh
[( )] 30 €/MWh
[(x)] 60 €/MWh
[( )] 85 €/MWh

**Merit-Order-Effekt:**

Welche der folgenden Aussagen zum Merit-Order-Effekt erneuerbarer Energien sind korrekt?

[[x]] Eine hohe Wind- und Solareinspeisung senkt den kurzfristigen Börsenpreis für Strom.
[[x]] Steigende Preise für Emissionszertifikate erhöhen die Inframarginalrente für Erneuerbare Energien.
[[x]] EE-Betreiber erzielen in Stunden hoher Einspeisung besonders niedrige Marktpreise für ihre eigene Erzeugung.
[[x]] Flexible Gaskraftwerke können durch den Merit-Order-Effekt wirtschaftlich unter Druck geraten, obwohl sie systemrelevant bleiben.
[[ ]] Negative Strompreise entstehen, wenn die Nachfrage die Erzeugungskapazität übersteigt.
[[ ]] Die Erlöse von Wind- und Solareinspeisung sind unabhängig von Gaspreisen.

---

### 4.2 Marktversagen und Regulierungsbegründungen

Die vorangegangenen Kapitel haben gezeigt, wie Märkte im Idealfall funktionieren. Die Energiewirtschaft ist kein Lehrbuchmarkt. An mehreren Stellen versagen Märkte strukturell – sie produzieren ohne Korrektur von außen **systematisch ineffiziente Ergebnisse**. Dieses Kapitel identifiziert Ursachen für **Marktversagen** und fragt, welche Konsequenzen daraus für die Regulierung folgen.

#### Formen des Marktversagens

Die Ökonomik unterscheidet vier Grundtypen des Marktversagens, die allesamt in der Energiewirtschaft auftreten:

- Natürliche Monopole – wenn konkurrierende Angebote volkswirtschaftlich nachteilig sind.
- Externe Effekte – wenn der Preis externe Kosten nicht enthält.
- Informationsasymetrie – Wenn ein Marktteilnehmer einen Wissensvorsprung ausnutzen kann.
- Öffentliches Gut – Wenn auch die profitieren, die sich nicht beteiligen.

#### Natürliches Monopol
``` python @PyScript.env
- sympy
- matplotlib
```

Ein **natürliches Monopol** liegt vor, 

- wenn die gesamten Kosten der Versorgung durch einen einzigen Anbieter geringer sind als durch mehrere konkurrierende Anbieter (**subadditiven Kostenstrukturen**). Das ist der Fall, 
- wenn die **Durchschnittskosten** über den gesamten relevanten Nachfragebereich mit zunehmender Produktionsmenge **sinken**, 
- was bei **konstanten** oder nur sehr leicht steigenden **Marginalkosten** und 
- sehr **hohen Fixkosten** der Fall ist. 
- Bei konstanten Grenzkosten kann sich kein Preis bilden, da die Marginalkostenkurve und die Durchschnittskostenkurve **keinen Schnittpunkt** bilden.

{{1}}
*****
Beispiel: 

``` python @PyScript.repl
from sympy import plot, integrate, solve, diff
from sympy.abc import m
# Fixkosten
fk = 300
# Marginalkosten
mk = 75
# Durchschnittkosten mit FK
dk_1 = (fk + integrate(mk, m))/m
# Plot
p  = plot(mk, fk, dk_1, (m, 1, 50), 
          ylim=(0, 500), 
		  legend=True)
p._backend.fig
```
*****

{{2}}
*****
Typische Beispiele in der Energiewirtschaft sind **Strom- und Gasnetze**: Eine zweite, parallele Hochspannungsleitung durch denselben Korridor würde die Gesamtkosten erhöhen, ohne den Durchsatz zu steigern. Weil der Netzbetreiber keinem Wettbewerb ausgesetzt ist, kann er überhöhte Preise verlangen und die Netzkapazität unterinvestieren. Ohne Regulierung entsteht ein Wohlfahrtsverlust.

Weitere Beispiele:

- Netze (Telekommunikation, Strom, Gas, Schienen, Straßen)
- Betriebssysteme
*****

{{3}}
Auch in einem Monopol stellt sich **kein beliebiger Preis** ein. Ist der Preis zu hoch, bricht die **Nachfrage** ein. Für den monopolistischen Anbieter ist es rational, das **Produkt aus Menge und Marge zu maximieren**.

{{4}}
``` python @PyScript.repl
# Nachfragefunktion (angenommen)
n = -4*m + 180
# Gewinn
g = (n*m - dk_1*m);
# Plot
p  = plot(mk, dk_1, g, (m, 1, 50), 
          ylim=(0, 500), 
		  legend=True)
p._backend.fig
```

{{5}}
> Den gewinnmaximierenden Preis nennt man die **Cournot-Lösung**, der kostendeckende und gleichzeitig absatzmaximierende Preis ist der **Ramsey-Punkt**.

{{6}}
``` python @PyScript.repl
from sympy import nsolve
# Gewinnmaximierung
c_x = nsolve( diff(g, m), m, 10)
c_y = g.subs(m, c_x).evalf()
# Kostendeckung
r_x = nsolve(g-dk_1, m, 20)
r_y = g.subs(m, r_x).evalf()
# Plot
fig, ax = p._backend.fig, p._backend.ax
ax[0].plot([c_x, r_x], [c_y, r_y], "o")
ax[0].annotate('Cournot ({:.1f}, {:.1f})'.format(c_x, c_y),
              xy=(c_x, c_y),
              xytext=(-120,20),
              textcoords='offset points',
              bbox=dict(boxstyle="round", fc="0.8"),
              arrowprops=dict(arrowstyle='->',
              connectionstyle="angle,angleA=0,angleB=90,rad=10"))
ax[0].annotate('Ramsey ({:.1f}, {:.1f})'.format(r_x, r_y),
              xy=(r_x, r_y),
              xytext=(-120,20),
              textcoords='offset points',
              bbox=dict(boxstyle="round", fc="0.8"),
              arrowprops=dict(arrowstyle='->',
              connectionstyle="angle,angleA=0,angleB=90,rad=10"))
fig
```

{{7}}
Preisbildung: Aus Sicht des Monopols ist der [[ Cournot ]]-Preis die rational. Volkswirtschaftlich sollte hingegen der [[ Ramsey ]]-Preis angestrebt werden.

#### Informationsasymmetrien

**Informationsasymmetrien** entstehen, wenn eine Marktseite über bessere Informationen verfügt als die andere. In Energiemärkten sind dies etwa:

{{1}}
- **Netznutzer vs. Netzbetreiber:** Ein Netzbetreiber kennt seine tatsächlichen Kosten und Kapazitäten besser als ein Stromhändler. Ohne Regulierung könnte er diese Informationsüberlegenheit ausnutzen, um überhöhte Netzentgelte durchzusetzen.
{{2}}
- **Erzeuger vs. Systemoperator:** Kraftwerksbetreiber kennen ihre tatsächlichen Grenzkosten; Systemoperatoren müssen diese schätzen, um z. B. Redispatch-Maßnahmen zu planen.
{{3}}
- **Energielieferant vs. Endverbraucher:** Haushaltskunden haben oft keinen vollständigen Überblick über Tarife, Qualität und Herkunft des gelieferten Stroms. Plattformen vergleichen nicht zwingend neutral.

{{4}}
Informationsasymmetrien können zu **Moral Hazard** (leichtsinniges Fehllverhalten nach Vertragsschluss) und **adverser Selektion** (Ausnutzung von Informationsvorteilen bei der Vertragsanbahnung) führen.

#### Öffentliche Güter und Kollektivgüter

Manche für die Energiewirtschaft relevante Güter sind **nicht-rivalisierend** und **nicht-ausschließbar** – die klassischen Merkmale **öffentlicher Güter**. Ein Markt kann solche Güter nicht bereitstellen, weil kein zahlungsbereiter Konsument von der Nutzung ausgeschlossen werden kann (**Trittbrettfahrerproblem**).

{{1}}
*****
In der Energiewirtschaft relevante Beispiele:

- **Systemstabilität (Netzfrequenz):** Die Stabilität des Stromnetzes bei 50 Hz kommt allen Netznutzern zugute, unabhängig davon, ob sie zur Systemdienstleistung beitragen.
- **Versorgungssicherheit als gesellschaftliches Ziel:** Ein ausreichender Kraftwerkspark für Extremsituationen (z. B. Dunkelflaute) ist eine kollektive Sicherheitsleistung, die ein rein marktwirtschaftlich optimierender Erzeuger nicht ausreichend bereitstellt.
- **Energieforschung und technologisches Grundlagenwissen:** Erkenntnisse zu neuen Energietechnologien sind schwer zu privatisieren; staatliche Förderung ist daher ökonomisch begründbar.
*****

#### Regulierung in der Energiewirtschaft: Überblick

Marktversagen begründet staatlichen Eingriff – aber welche Form dieser Eingriff annehmen sollte, hängt vom **Typ des Marktversagens** ab. 

Typen des Marktversagens und Regulierungsform:

| Marktversagen          | Energiewirtschaftliches Beispiel | Regulierungsform              |
|:-----------------------|:---------------------------------|:------------------------------|
| Natürliches Monopol    | Strom-/Gasnetz                   | Netzregulierung               |
| Externe Effekte        | Klimagasemissionen, Schadstoffe  | EU-ETS, Steuern, Vorschriften |
| Informationsasymmetrie | Netzkosten, Grenzkosten, Tarife  | Berichtspflicht, Genehmigung  |
| Öffentliches Gut       | Systemstabilität                 | Kapazitätsmechanismus         |

{{1}}
*****
Wir besprechen vier wichtige  Regulierungsinstrumente:

- Netzregulierung
  
  + Preis- und Anreizregulierung im natürlichen Monopol
  + Unbundling – Trennung von Netz und Handel

- Internationalisierungsinstrumente bei externen Effekten

- Kapazitätsmechanismen bei öffentlichen Gütern
*****

#### Preis- und Anreizregulierung

Bei natürlichen Monopolen (insbesondere Strom- und Gasnetze) ist Wettbewerb nicht möglich oder nicht sinnvoll. Der Staat greift in zwei Grundformen ein:

- **Kostenbasierte Regulierung** (*Cost-of-Service*): Der Regulierer genehmigt Netzentgelte auf Basis der nachgewiesenen Kosten des Netzbetreibers. Vorteil: Keine Unterversorgung. Nachteil: Kein Anreiz zur Kostensenkung.
- **Anreizregulierung** (*Incentive Regulation*, z. B. *Revenue Cap*): Der Regulierer setzt eine Erlösobergrenze, die unabhängig von den tatsächlichen Kosten gilt. Der Netzbetreiber behält Einsparungen – das schafft einen Anreiz zur Effizienzverbesserung. In Deutschland wendet die Bundesnetzagentur diese Form seit 2009 an.[^bnetza_anreizreg]

{{1}}
* vor 1997: Monopol
* 1998-2004: Verbändevereinbarung
* 2005-2008: Kostenregulierung
* seit 2009: Anreizregulierung

{{2}}
![](./fig/anreizregulierung.png "Schematischer Vergleich von Kosten- und Anreizgegulierung.")

{{3}}
Gesetzliche Regelungen: [Anreizregulierungsverordnung (ARegV)](https://www.gesetze-im-internet.de/aregv/)

[^bnetza_anreizreg]: Bundesnetzagentur: Anreizregulierung von Strom- und Gasnetzbetreibern. https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/Netzentgelte/Anreizregulierung/start.html

#### Unbundling

Eine besondere Regulierungsform bei natürlichen Monopolen ist das **Unbundling** (Entflechtung): Die Netzinfrastruktur wird 

- rechtlich, 
- buchhalterisch oder 
- eigentumsrechtlich (*ownership unbundling*)

vom Erzeugungs- und Handelsbereich getrennt. Das Ziel ist, **Diskriminierung** zu verhindern: Ein **vertikal integriertes Unternehmen** hätte Anreize, eigene Erzeugungskapazitäten bevorzugt ans Netz anzuschließen und Wettbewerbern den Netzzugang zu erschweren oder zu verteuern.

#### Internalisierungsinstrumente bei externen Effekten

Externe Effekte wurden in Kapitel 3.2 diskutiert. Die wichtigsten Instrumente sind:

- **Pigou-Steuer:** Abgabe in Höhe des marginalen externen Schadens, z. B. eine CO₂-Steuer.
- **Cap-and-Trade:** Festlegung einer Gesamtemissionsmenge und Handel mit Zertifikaten, z. B. EU-ETS.
- **Ordnungsrechtliche Standards:** Technische Grenzwerte (z. B. Emissionsgrenzwerte nach BImSchG).

Jedes Instrument hat spezifische Stärken und Schwächen in Bezug auf **Kosteneffizienz**, **ökologische Treffsicherheit**, **Innovationsanreize** und **politische Akzeptanz**. Auf das EU-ETS als das wichtigste Internalisierungsinstrument im europäischen Energiesektor wird in Modul 4 ausführlich eingegangen.

#### Emissionshandel

##### Mechanismus
``` python @PyScript.env
- matplotlib
- sympy
```

Wir betrachten zwei Unternehmen mit unterschiedlichen Kostenstrukturen bei der Emissionsreduktion.

``` python @PyScript.repl
from sympy import plot, symbols
m1, m2 = symbols('m1 m2')
# Vermeidungskostenfunktionen 1 und 2
k_1 = -800*m1 + 800
k_2 = -200*m2 + 400
# Plot
p  = plot((k_1, (m1, 0, 3)),
          (k_2, (m2, 0, 3)), 
          ylim=(0, 800),
		  xlabel = "Schadensmenge",
		  ylabel = "Vermeidungskosten",
		  legend=True)
p._backend.fig
```

{{1}}
*****
Beide Unternehmen sollen die Emissionen halbieren. Es ergeben sich folgende Kosten:

``` python @PyScript.repl
from sympy import solve, integrate
# Vermeidungskosten einzeln halbierter Emissionen
k_e = integrate(k_1, (m1, 0.5, 1.0)) + \
      integrate(k_2, (m2, 1.0, 2.0))
k_e
```
*****

{{2}}
*****
Das Unternehmen mit den günstigeren Kostenstrukturen könnte mehr, das andere entsprechend weniger stark reduzieren.
Mengen berechnen:

``` python @PyScript.repl
# Gesamtvermeidungsmenge
mges = 1.5
# Gesamtreduktion fordern und Auflösen
m_1 = solve(k_1 - k_2.subs(m2, mges-m1), m1)[0]
m_2 = mges-m_1
(m_1, m_2)
```
*****

{{3}}
*****
Kosten berechnen:

``` python @PyScript.repl
# Vermeidungskosten gemeinsam halbierter Emissionen
k_g = integrate(k_1, (m1, m_1, 1.0)) + \
      integrate(k_2, (m2, m_2, 2.0))
k_g
```
*****

{{4}}
*****
Preis:

``` python @PyScript.repl
k_1.subs(m1, m_1)
```
*****

{{5}}
*****
Interpretation

![](./fig/emissionshandel.png "Visualisierung der Preise, Mengen, Kosten und Gewinne des Beispiels.")
*****

##### Einführung des EU-ETS

{{1}}
*****
1. 01/2005-12/2007: **Pilotphase**

   * 95 % Zuteilung auf Basis des grandfatherings, 
   * Beschränkung auf Strom- und Wärmeerzeugung und der energieintensiven Industrie
*****

{{2}}
*****
2. 01/2008-12/2012: **zweite Handelsperiode**

   * 6,5 % Reduktion, 90 % Zuteilung, 
   * Einbeziehung von Stickstooxidemissionen und 
   * seit 2012 der zivilen Luftfahrt
*****

{{3}}
*****
3. 01/2013-12/2020: **dritte Handelsperiode**

   * 1,74 % Reduktion pro Jahr, 
   * maximal 50 % Zuteilung, 
   * keine Zuteilung für Kraftwerke, 
   * Erweiterung um einige chemische Industrien
*****

{{4}}
*****
4. 01/2021-12/2030: **vierte Handelsperiode**

   * 2,20 % Reduktion pro Jahr, 
   * Einführung der Marktstabilitätsreserve in 2022
   * **Fit for 55**-Paket: bis 2030 Emissionsniveau 55 % unter dem Niveau von 1990
*****

{{5}}
Der CO₂-Preis wirkt direkt auf die Grenzkosten fossiler Kraftwerke und damit auf die **Merit-Order** und den **Strompreis**. Ein höherer CO₂-Preis begünstigt emissionsarme Technologien – auch Speicher, da sie emissionsfreien Strom zeitlich verschieben können.

##### Diskussion

{{1}}
1. Bewerten Sie die Beschränkung des Emissionshandels auf Unternehmen mit ähnlichen Kostenstrukturen.

{{2}}
2. Welchen Einfluss haben kostenlos zugeteilte Zertifikate mit positivem Marktwert auf den Strompreis?

{{3}}
3. Denken Sie über die Unterschiede einer CO_2 Steuer und eines ETS nach. Welche der Größen »Preis« und »Emissionsmenge« ist jeweils sicher oder unsicher?

##### Systeme

![](./fig/icap.png "Preisentwicklung ausgewählter Emissionshandelssysteme. [^icap]")

[^icap]: https://icapcarbonaction.com/en/ets-prices

#### Kapazitätsmechanismen bei öffentlichen Gütern

Wenn der Energiemarkt allein keine ausreichende Erzeugungs- oder Flexibilitätskapazität für Versorgungssicherheit bereitstellt (fehlende **Knappheitspreise**, **Missing-Money-Problem**), können staatliche **Kapazitätsmechanismen** eingeführt werden:

- **Kapazitätsmärkte:** Erzeuger erhalten Zahlungen für die Bereitstellung von Leistung (nicht nur für tatsächlich gelieferte Energie), z. B. in Frankreich oder Großbritannien.
- **Strategische Reserven:** Der Systemoperator hält bestimmte Kapazitäten außerhalb des Marktes als Puffer vor, z. B. frühere Netzreserve in Deutschland.

{{1}}
Das **Missing-Money-Problem** entsteht in Energy-only-Märkten, wenn der Börsenstrompreis in Stunden sehr hoher Nachfrage durch regulatorische Preisobergrenzen oder politische Eingriffe begrenzt wird und damit keine ausreichenden Inframarginalrenten entstehen, um Fixkosten zu decken. Das gefährdet Investitionen in neue Kapazitäten.

{{2}}
Aktuell: Kraftwerkstrategie des Bundesministeriums für Wirtschaft und Energie: [Ausführlicher Artikel auf ingenieur.de](https://www.ingenieur.de/technik/fachbereiche/energie/12-gw-neue-gaskraftwerke-das-steckt-hinter-der-kraftwerksstrategie/).

#### Das Erneuerbare-Energien-Gesetz (EEG)

Das **EEG** ist seit dem Jahr 2000 das zentrale Förderinstrument für erneuerbare Energien in Deutschland. Es hat mehrere Entwicklungsphasen durchlaufen:

{{1}}
**Phase 1 – Feste Einspeisevergütung (2000–2012):** Jede Kilowattstunde aus erneuerbaren Quellen erhielt eine feste, über 20 Jahre garantierte Vergütung. Der Netzbetreiber war zur vorrangigen Abnahme verpflichtet. Dieses Modell setzte starke Investitionsanreize und führte zum massiven Ausbau von Wind- und PV-Anlagen, war aber zunehmend teuer und marktfern.

{{2}}
**Phase 2 – Direktvermarktung und Marktprämie (ab 2012/2014):** Größere Anlagen mussten nun direkt am Strommarkt vermarktet werden. Die Differenz zwischen dem durchschnittlichen Börsenpreis und dem gesetzlich festgelegten „anzulegenden Wert" wurde als **Marktprämie** ausgezahlt. Dieses Modell führte die erneuerbaren Erzeuger an den Markt heran und schuf Anreize für bedarfsgerechte Einspeisung.

{{3}}
*****
**Phase 3 – Ausschreibungen (ab 2017):** Die Förderhöhe wird nicht mehr politisch festgelegt, sondern in **wettbewerblichen Ausschreibungen** ermittelt. Projektentwickler bieten den „anzulegenden Wert" an, den sie für wirtschaftlich halten; die günstigsten Gebote erhalten den Zuschlag. So wird der Wettbewerb um die kosteneffizientesten Projekte gefördert.

``` ascii Entwicklung der EEG-Förderung.
                                                                    
     2000                 2012/2014             2017                  
    |                     |                     |                     
    v                     v                     v                     
    +------------------+  +------------------+  +------------------+  
    | Feste Einspei-   |  | Direktvermark-   |  | Ausschreibungs-  |  
    | severgütung      |->| tung mit Markt-  |->| verfahren        |  
    | (garantiert,     |  | prämie (markt-   |  | (wettbewerb-     |  
    |  20 Jahre)       |  |  näher)          |  |  lich, Zuschlag  |  
    |                  |  |                  |  |  an günstigste)  |  
    +------------------+  +------------------+  +------------------+  
```
*****

#### Netzentgelte und Umlagen

Der Strompreis für Endkunden setzt sich aus mehreren Komponenten zusammen, von denen einige reguliert sind:

| Komponente                | Anteil (Größenordnung, Industrie) | Bemerkung           |
|---------------------------|-----------------------------------|---------------------|
| Energiebeschaffung        | ca. 30–50 %                       | martgetrieben       |
| Netzentgelte              | ca. 20–30 %                       | reguliert           |
| Steuern, Abgaben, Umlagen | ca. 20–40 %                       | gesetzlich geregelt |


#### Europäischer Rahmen: *Fit for 55* und *European Green Deal*

Der **European Green Deal** ist der übergreifende Rahmen der EU-Klimapolitik mit dem Ziel der **Klimaneutralität bis 2050**. Das **Fit for 55**-Paket konkretisiert die Zwischenziele für 2030 (mindestens 55 % Treibhausgasreduktion gegenüber 1990) und umfasst unter anderem:

- Ausweitung des EU-ETS,
- Einführung eines CO₂-Grenzausgleichsmechanismus (*CBAM*, berücksichtigt graue Energie, um *Carbon Leakage* zu vermeiden.),
- Erhöhung von Effizienzstandards.

#### Zusammenfassung

{{1}}
- **Marktversagen** tritt auf, wenn Märkte ohne staatliche Korrektur systematisch ineffiziente Ergebnisse erzeugen. In der Energiewirtschaft sind vier Grundtypen relevant: natürliche Monopole, externe Effekte, Informationsasymmetrien und öffentliche Güter.
{{2}}
- **Natürliche Monopole** (insbesondere Strom- und Gasnetze) erfordern Preisregulierung oder Anreizregulierung sowie Unbundling, um Diskriminierung zu verhindern.
{{3}}
- **Externe Effekte** (insbesondere CO₂-Emissionen) erfordern Internalisierungsinstrumente wie Steuern, Zertifikatehandel oder Ordnungsrecht.
{{4}}
- **Informationsasymmetrien** zwischen Netzbetreibern und Regulierern begründen Berichtspflichten, Genehmigungsverfahren und die Ausgestaltung von Anreizregulierungssystemen.
{{5}}
- **Öffentliche Güter** wie Versorgungssicherheit und Systemstabilität können durch Kapazitätsmechanismen oder staatliche Forschungsförderung bereitgestellt werden.

#### Selbsttest

**Marktversagen einordnen:**

Ordnen Sie die folgenden Situationen dem jeweils passenden Typ von Marktversagen zu.

Welcher Typ von Marktversagen liegt vor, wenn ein Netzbetreiber ohne Regulierung seinen eigenen Erzeugungsunternehmen günstigere Netznutzungsbedingungen einräumt als Wettbewerbern?

[( )] Externes Effekt
[( )] Öffentliches Gut
[(x)] Natürliches Monopol
[( )] Adverse Selektion

**Regulierungslogik:**

Welche der folgenden Aussagen zur Regulierung von Energiemärkten sind korrekt?

[[x]] Stromnetze werden reguliert, weil sie natürliche Monopole sind und ohne Regulierung überhöhte Preise entstehen würden.
[[ ]] Der Stromhandel wird reguliert, weil Stromerzeugung ein öffentliches Gut ist.
[[x]] Anreizregulierung setzt im Gegensatz zur kostenbasierten Regulierung einen Effizienzanreiz für den Netzbetreiber.
[[x]] Das Unbundling-Prinzip soll verhindern, dass Netzbetreiber eigene Erzeuger gegenüber Wettbewerbern bevorzugen.
[[ ]] Kapazitätsmechanismen sind ein Instrument zur Internalisierung externer Effekte.

**Missing Money:**

Was beschreibt das sogenannte »Missing-Money-Problem« in Strommärkten?

[( )] Netzbetreiber erhalten zu wenig Regulierungsentgelt, um ihre Investitionen zu finanzieren.
[(x)] In Energy-only-Märkten können Knappheitspreise durch Preisobergrenzen begrenzt werden, so dass Erzeuger keine ausreichenden Erlöse zur Deckung ihrer Fixkosten erzielen und Investitionsanreize fehlen.
[( )] Erneuerbare Energien verdrängen konventionelle Kraftwerke und reduzieren damit deren Einnahmen aus dem Grundlastbetrieb.
[( )] Die Subventionierung erneuerbarer Energien entzieht konventionellen Kraftwerken Markterlöse.
[[?]] Das Missing-Money-Problem ist ein strukturelles Investitionsproblem – nicht ein kurzfristiges Ergebnisproblem.

Welche der folgenden Aussagen zum **EEG** sind korrekt?

[[x]] Die Förderhöhe für neue EE-Anlagen wird heute überwiegend durch Ausschreibungen ermittelt, nicht mehr politisch festgelegt.
[[ ]] Das EEG garantiert allen Anlagen eine Einspeisevergütung unabhängig von der Anlagengröße.
[[x]] Die Marktprämie ist die Differenz zwischen dem anzulegenden Wert und dem durchschnittlichen Börsenpreis.
[[ ]] Seit dem EEG 2017 erhalten alle EE-Anlagen ausschließlich den Börsenstrompreis ohne jede Förderung.
[[?]] Unterscheiden Sie zwischen kleinen Anlagen (die noch eine Einspeisevergütung erhalten können) und größeren Anlagen (die über Ausschreibungen gefördert werden).

### 4.3 Einführung in den Stromhandel

#### Besonderheiten

* Leitungsgebundenheit

* eingeschränkte Speicherbarkeit

* Commodity

* eingeschränkte Substituierbarkeit

* hohe Abhängigkeit → Stromausfall in DE verursacht Schäden von etwa 800 Mio. Euro pro Stunde[^1]

[^1]: Value of Lost Load (VoLL) in DE liegt etwa bei 15 Euro/kWh nach http://dx.doi.org/10.3389/fenrg.2015.00055

#### Märkte

``` ascii
                       .-------------------.
                       |   Marktplätze     |
                       '--------+----------'
                                |                             .----------------.
                 .--------------+-----------------+- - - - -> | PICASSO | MARI |
                 |                                |           '-+--------------'
          .------+------.                      .--+--.          | .-----------------.
          | Bösenhandel |                      | OTC |          '-+ Momentanreserve |
          '------+------'                      '--+--'            '-----------------' 
                 |                                |               .-----.
         .-------+-------.                        |               | FCR |
         |               |                        |               '-----'
  .------+------. .------+------.     .-----------------------.   .-----------.
  | Terminmarkt | | Spotmarkt   |     | individuelle Produkte |   | aFRR mFRR |
  '-+-----------' '-+-----------'     '--+--------------------'   '-----------'
    | .----------.  | .-----------.      | .----------.
    '-+ Futures  |  '-+ Day-Ahead |      '-+ Forwards |
      '----------'    '-----------'        '----------'
      .-----------.   .----------.         .-----.
      | Optionen  |   | Intraday |         | PPA |
      '-----------'   '----------'         '-----'
      .------.        .---------.          .-----.
      | Swap |        | kontin. |          | …   |
      '------'        | Handel  |          '-----' 
                      '---------'
                    
                    
```

{{1}}
*****
* **Optionen**: Bedingte Geschäfte (Unterscheidung von Call- und Put-Optionen)

* **Swap**: Tausch von Zahlungsreihen (z. B. Fixed for Floating Swap, Varianten: Cap, Floor, Collar).

* Unterscheidung **physischer Märkte** und reiner **Finanzmärkte** (z. B. EEX German Power Future) → **Derivat**.
*****

#### Terminmarkt

- Auf dem **Terminmarkt** (*Forward Market*, *Futures Market*) werden Stromlieferungen Monate bis Jahre im Voraus gehandelt. 
- Die wichtigste Börse hierfür ist die **EEX** (*European Energy Exchange*) mit Sitz in Leipzig.
- Termingeschäfte dienen vor allem der **Preisabsicherung** (*Hedging*): Ein Industriekunde kann sich heute einen festen Strompreis für das kommende Jahr sichern, ein Kraftwerksbetreiber kann seine erwartete Erzeugung zu einem bekannten Preis verkaufen. Beide Seiten reduzieren so ihr Preisrisiko.

{{1}}
*****
Terminprodukte gibt es in verschiedenen Laufzeiten und Lastprofilen:

- **Base-Produkte:** Lieferung mit konstanter Leistung über alle 8.760 Stunden eines Jahres (oder alle Stunden eines Quartals, Monats etc.).
- **Peak-Produkte:** Lieferung nur während der Hochlastzeiten (typisch: Mo–Fr, 8–20 Uhr).

Neben dem börslichen Handel findet ein erheblicher Teil des Terminhandels **OTC** (*Over the Counter*) statt, also bilateral zwischen zwei Parteien, oft vermittelt durch Broker. OTC-Geschäfte bieten mehr Flexibilität bei der Vertragsgestaltung, sind aber weniger transparent als der Börsenhandel.
*****

#### Finanzielle Märkte und Absicherung

Neben dem physischen Stromhandel existieren **finanzielle Strommarktprodukte**, bei denen keine physische Lieferung erfolgt, sondern nur ein finanzieller Ausgleich. Dazu gehören:

- **Contracts for Difference (CfD):** Differenzverträge, bei denen die Differenz zwischen einem vereinbarten Festpreis und dem tatsächlichen Marktpreis ausgeglichen wird. CfDs werden zunehmend auch als Förderinstrument für erneuerbare Energien diskutiert und eingesetzt.
- **Optionen:** Das Recht (nicht die Pflicht), Strom zu einem bestimmten Preis zu kaufen oder zu verkaufen.

{{1}}
Diese Instrumente dienen der **Risikominimierung** und der **Spekulation**. Für das Verständnis des Microgrid Controllers ist vor allem relevant, dass die physischen Spotmarktpreise (Day-Ahead, Intraday) die **operativen Steuerungssignale** liefern, während Terminmarktpreise die **langfristige Wirtschaftlichkeitsrechnung** beeinflussen.

#### Beispiel: Hedgen mit finanziellem Forward

Zwei Handelspartner, A und B, einigen sich auf

* einen Basiswert, z. B. einen physischen Strommarkt,

* einen Erfüllungszeitpunkt, und

* einen Preis, z. B. 50 Euro/MWh.

Partner A kauft den finanziellen Future von Partner B.

Zum Erfüllungszeitpunkt liegt der Basiswert bei 55 Euro/MWh. Der Käufer des Futures erhält nun vom Verkäufer die Differenz von 5 Euro/MWh (Glattstellung).

{{1}}
*****
**Diskussion:** Beide Handelspartner haben auf diese Weise das Risiko von Preisschwankungen an der Strombörse abgesichert (gehedged). Wie?

* Warum hat der Käufer auf diese Weise sichergestellt, dass er zum Erfüllungszeitpunkt Strom für **maximal** 50 Euro/MWh am physischen Markt kaufen kann?

* Warum hat der Verkäufer sichergestellt, Strom **nicht für weniger** als 50 Euro/MWh an der Börse kaufen zu können? 
*****

#### Day-Ahead-Markt

Der **Day-Ahead-Markt** ist die zentrale Auktion für den Folgetag. An der **EPEX SPOT** findet diese Auktion täglich um **12:00 Uhr mittags** statt. Marktteilnehmer geben für jede Stunde des Folgetages Gebote ab – Kaufgebote (Nachfrage) und Verkaufsgebote (Angebot). Aus der Aggregation aller Gebote ergibt sich für jede Stunde ein **markträumender Preis** (*Market Clearing Price*, MCP).

{{1}}
Der Day-Ahead-Markt ist der **liquideste und wichtigste Referenzmarkt** für Strompreise in Europa. Die hier ermittelten Preise dienen als Basis für viele Verträge, Abrechnungen und auch für die Berechnung der **Marktprämie** im EEG (dazu mehr in Kapitel 4.4).

#### Intraday-Markt

Der **Intraday-Markt** ermöglicht Korrekturen nach der Day-Ahead-Auktion. Seit 2017 gibt es **Intraday-Auktionen** für Viertelstundenprodukte.

{{1}}
Am Intraday-Markt kann auch **kontinuierlich gehandelt** werden (*Continuous Trading*): Gebote können laufend eingestellt und sofort mit passenden Gegengeboten zusammengeführt werden (*Pay-as-Bid*).  Der Intraday-Handel an der EPEX SPOT öffnet um 15:00 Uhr am Vortag und läuft bis **5 Minuten vor Lieferbeginn**. 

{{2}}
Dieser Markt ist besonders wichtig für die Integration erneuerbarer Energien: Wenn sich am Nachmittag herausstellt, dass die Windprognose für den Abend deutlich von der Day-Ahead-Prognose abweicht, können Erzeuger und Händler ihre Positionen kurzfristig anpassen. Auch für **Batteriespeicher** bietet der Intraday-Markt attraktive Möglichkeiten, da hier Preisvolatilitäten oft besonders ausgeprägt sind.

#### Hands-On: kontinuierlicher Handel

![](./fig/kontinuierlicher_handel.png "Übungsblatt kontinuierlicher Handel")

[Übungblatt kontinuierlicher Handel](https://ckew-7e3905.fh-muenster.io/kontinuierlicher_handel.ods) (Tabellenkalkultion)

#### Akteure im Strommarkt

Die Liberalisierung der europäischen Strommärkte hat zu einer Vielzahl von Akteuren geführt:

| Akteur                               | Rolle                                                                                              |
|--------------------------------------|----------------------------------------------------------------------------------------------------|
| **Erzeuger**                         | Betreiben Kraftwerke, bieten Strom am Markt an                                                     |
| **Übertragungsnetzbetreiber (TSO)**  | Betreiben das Höchstspannungsnetz, verantwortlich für Systemstabilität und Regelenergiebeschaffung |
| **Verteilnetzbetreiber (DSO)**       | Betreiben Hoch-, Mittel- und Niederspannungsnetze, stellen den Netzanschluss bereit                |
| **Händler / Broker**                 | Handeln Strom an Börsen und OTC, oft ohne eigene Erzeugung oder Verbrauch                          |
| **Lieferanten / Vertriebe**          | Beliefern Endkunden mit Strom, beschaffen am Großhandelsmarkt                                      |
| **Aggregatoren**                     | Bündeln kleine dezentrale Erzeuger, Speicher und flexible Lasten zu handelbaren Portfolios         |
| **Endkunden**                        | Beziehen Strom, zunehmend auch als *Prosumer* aktiv                                                |
| **Bilanzkreisverantwortliche (BKV)** | Verantworten die bilanzielle Ausgeglichenheit eines Bilanzkreises gegenüber dem TSO                |


#### Negative Strompreise

In Stunden mit sehr hoher erneuerbarer Einspeisung und gleichzeitig niedriger Nachfrage (z. B. sonniger, windiger Sonntagnachmittag) kann es vorkommen, dass das Stromangebot die Nachfrage übersteigt, selbst wenn alle regelbaren Kraftwerke auf ihr technisches Minimum heruntergefahren sind. In dieser Situation fallen die Preise auf **null oder sogar in den negativen Bereich**.

![](./fig/epexspot20260502.png "Negative Strompreise an einem sonnigen Maifeiertag.")

{{1}}
*****
Warum bieten Erzeuger zu negativen Preisen an?

- **Technische Inflexibilität:** Das Herunterfahren und Wiederanfahren großer Kohle- oder Kernkraftwerke ist teuer und zeitaufwendig. Es kann günstiger sein, für einige Stunden Geld dafür zu „bezahlen", weiter einspeisen zu dürfen, als das Kraftwerk abzuschalten.
- **Förderanreize:** Erneuerbare-Energien-Anlagen erhielten bis vor einigen Jahren auch bei negativen Preisen eine feste Einspeisevergütung (seit der EEG-Reform mit sogenannten 6-Stunden-Regelungen teilweise eingeschränkt).
- **Vertragliche Bindungen:** Manche Erzeuger haben sich am Terminmarkt zur Lieferung verpflichtet und müssen bei Nichterfüllung Strafzahlungen leisten.
*****

{{2}}
Im Jahr 2023 gab es an der EPEX SPOT für die deutsche Gebotszone bereits über 300 Stunden mit negativen Day-Ahead-Preisen – mit steigender Tendenz.

#### Regelenergieprodukte

Es gibt drei Qualitäten von Regelenergie, die sich nach **Aktivierungsgeschwindigkeit** und **Einsatzdauer** unterscheiden:

| Produkt                                                                     | Aktivierung   | Dauer          | Typische Anbieter                                      |
|-----------------------------------------------------------------------------|---------------|----------------|--------------------------------------------------------|
| **FCR** (*Frequency Containment Reserve*, Primärregelleistung)              | ≤ 30 Sekunden | ≤ 15 Minuten   | Batteriespeicher, Pumpspeicher, schnelle Gasturbinen   |
| **aFRR** (*automatic Frequency Restoration Reserve*, Sekundärregelleistung) | ≤ 5 Minuten   | bis 60 Minuten | Kraftwerke, Pumpspeicher, Batterien, steuerbare Lasten |
| **mFRR** (*manual Frequency Restoration Reserve*, Minutenreserve)           | ≤ 15 Minuten  | bis 60 Minuten | Kraftwerke, Notstromaggregate, steuerbare Lasten       |

{{1}}
![](./fig/PrimSekTertRegelung.png "Abrufschema der verschiedenen Regelleistungsprodukte.")

#### Präqualifikation und Ausschreibung

Wer Regelenergie anbieten möchte, muss sich zunächst **präqualifizieren** – also nachweisen, dass die technische Einheit (Kraftwerk, Speicher, steuerbare Last) die geforderten Leistungs- und Zeitanforderungen zuverlässig erfüllen kann. Die Ausschreibung erfolgt:

- Für **FCR**: täglich, als gemeinsame europäische Ausschreibung über die Plattform PICASSO (seit 2022 zunehmend harmonisiert).
- Für **aFRR** und **mFRR**: ebenfalls täglich, zunehmend über europäische Plattformen (MARI, PICASSO).

{{1}}
*****
Die Vergütung besteht aus zwei Komponenten:

- **Leistungspreis** (*Capacity Price*): Vergütung dafür, dass die Leistung bereitgehalten wird (in EUR/MW).
- **Arbeitspreis** (*Energy Price*): Vergütung für die tatsächlich abgerufene Energie (in EUR/MWh).
*****

#### Erlöspotenziale für Batteriespeicher

Der Regelenergiemarkt ist für **Batteriespeicher** interessant, da sie die Anforderungen

- schnelle Reaktionszeit, 
- präzise Leistungsbereitstellung, 
- bidirektionaler Betrieb erfüllen. 

{{1}}
Insbesondere **FCR**: Batteriespeicher können FCR-Leistung bereitstellen, ohne tatsächlich große Energiemengen umsetzen zu müssen. Die Batterie pendelt um ihren Arbeitspunkt und stellt Leistung symmetrisch (positiv und negativ) bereit.

{{2}}
Allerdings sind die FCR-Preise in den letzten Jahren deutlich gesunken, da immer mehr Batteriespeicher auf den Markt drängen. Für die Wirtschaftlichkeit eines Speichers ist es daher zunehmend wichtig, **mehrere Erlösquellen zu kombinieren** (*Revenue Stacking*): Regelenergie, Day-Ahead-Arbitrage, Intraday-Handel, Peak Shaving und ggf. weitere Dienstleistungen.

#### Bilanzkreismanagement und Ausgleichsenergie

Das deutsche Energiesystem ist in **Bilanzkreise** (*Balancing Groups*) unterteilt. 

> Ein Bilanzkreis ist ein virtuelles Konto, in dem Einspeisungen und Entnahmen für einen bestimmten Verantwortungsbereich erfasst werden. Der **Bilanzkreisverantwortliche** (BKV) ist dafür verantwortlich, dass sein Bilanzkreis zu jeder Viertelstunde ausgeglichen ist.

{{1}}
Weicht die tatsächliche Einspeisung von der geplanten ab, entsteht ein **Ungleichgewicht** (*Imbalance*). Der TSO gleicht dieses physisch durch Regelenergie aus und stellt dem BKV die Kosten als **Ausgleichsenergie** (*Imbalance Energy*) in Rechnung. Der Ausgleichsenergiepreis (*Imbalance Price*) ist in der Regel deutlich höher (oder niedriger) als der Spotmarktpreis – er wirkt als **Anreiz**, die eigene Prognose möglichst genau zu halten.

#### Selbsttest

Ein Batteriespeicher soll FCR-Leistung bereitstellen. Welche Anforderung muss er dafür erfüllen?

[( )] Er muss innerhalb von 15 Minuten seine volle Leistung abrufen können.
[(x)] Er muss innerhalb von 30 Sekunden auf Frequenzabweichungen reagieren und die angebotene Leistung bereitstellen können.
[( )] Er muss mindestens 4 Stunden lang Energie liefern können.
[( )] Er muss ausschließlich positive Regelenergie bereitstellen (nur einspeisen, nicht aufnehmen).
[[?]] Schauen Sie auf die Aktivierungszeit von FCR in der Tabelle oben.

Was ist der Hauptgrund dafür, dass der Ausgleichsenergiepreis (*Imbalance Price*) in der Regel vom Day-Ahead-Preis abweicht?

[( )] Weil Ausgleichsenergie immer von Gaskraftwerken bereitgestellt wird.
[(x)] Weil der Ausgleichsenergiepreis einen Anreiz setzen soll, die eigene Bilanzkreisposition möglichst genau zu halten – er ist bewusst als Strafpreis gestaltet.
[( )] Weil der Ausgleichsenergiepreis politisch festgelegt wird.
[[?]] Überlegen Sie, was passieren würde, wenn der Ausgleichsenergiepreis identisch mit dem Day-Ahead-Preis wäre – welchen Anreiz hätte ein BKV dann, seine Prognose zu verbessern?

---

### 4.4 Dezentralisierung und neue Marktakteure

Die Energiewende verändert die **Struktur des Energiesystems**. Statt weniger großer Kraftwerke speisen zunehmend Millionen kleiner, dezentraler Anlagen ins Netz ein – PV-Dachanlagen, kleine Windräder, Blockheizkraftwerke, Batteriespeicher. Diese Entwicklung bringt neue Akteure, neue Geschäftsmodelle und neue Anforderungen an die Steuerungstechnik hervor.

#### Vom Verbraucher zum *Prosumer*

Der klassische Stromkunde war ein passiver Verbraucher: Er bezog Strom und zahlte dafür. Mit eigener PV-Anlage und Batteriespeicher wird er zum **Prosumer** (*Producer + Consumer*) – er erzeugt und verbraucht Strom, speichert ihn und speist Überschüsse ins Netz ein. 

{{1}}
Für den Prosumer stellt sich eine komplexe Optimierungsfrage: Wann lohnt es sich, den eigenen Strom selbst zu verbrauchen, wann ihn zu speichern, wann einzuspeisen und wann doch Netzstrom zu beziehen? 

#### Bürgerenergiegemeinschaften und *Energy Sharing*

Die europäische **Clean Energy for All Europeans**-Richtlinie ermöglicht **Energiegemeinschaften** (*Renewable Energy Communities*, *Citizen Energy Communities*): Zusammenschlüsse von Bürgern, Unternehmen und Kommunen, die gemeinsam Energie erzeugen, speichern, verbrauchen und teilen. 

{{1}}
Das Konzept des **Energy Sharing** erlaubt es, lokal erzeugten Strom nicht nur physisch, sondern auch bilanziell innerhalb der Gemeinschaft aufzuteilen – potenziell unter Reduzierung von Netzentgelten und Umlagen.

#### Virtuelle Kraftwerke (*VPP*)

Ein **virtuelles Kraftwerk** (*Virtual Power Plant*, VPP) ist ein Zusammenschluss vieler kleiner, dezentraler Erzeugungs-, Speicher- und Verbrauchseinheiten, die über eine zentrale Steuerungsplattform koordiniert werden und am Energiemarkt als **ein Akteur** auftreten. 

``` ascii Virtuelles Kraftwerk (VPP).
                                                                    
   +-----+   +-----+   +-----+   +-----+   +------+   +-----+       
   | PV  |   | PV  |   | Wind|   |BHKW |   |Batt. |   |Last |       
   |Dach1|   |Dach2|   |     |   |     |   |speich|   |flex.|       
   +--+--+   +--+--+   +--+--+   +--+--+   +--+---+   +--+--+       
      |         |         |         |         |          |          
      +----+----+---------+---------+---------+----------+          
           |                                                        
           v                                                        
   +-------+--------+                                               
   | VPP-Plattform  |      Aggregation und Optimierung              
   | (Zentrale      |                                               
   |  Steuerung)    |                                               
   +-------+--------+                                               
           |                                                        
     +-----+------+                                                 
     |            |                                                 
     v            v                                                 
  +------+   +--------+                                             
  |Strom-|   |Regel-  |                                             
  |markt |   |energie-|                                             
  |      |   |markt   |                                             
  +------+   +--------+                                             
```
{{1}}
*****
Ein VPP kann:

- am Day-Ahead- und Intraday-Markt handeln,
- Regelenergie bereitstellen,
- Flexibilität aus vielen kleinen Einheiten bündeln und vermarkten.
*****

#### Microgrids: Definition und Topologien

> Ein **Microgrid** ist ein lokales Energiesystem, das Erzeugung, Speicherung und Verbrauch umfasst und in der Regel im **Netzbetrieb** (verbunden mit dem öffentlichen Netz) arbeitet, aber auch für den **Inselbetrieb** (autark) konzipiert werden kann. 

{{1}}
*****
Typische Microgrids finden sich:

- in **Energieparks** (Kombination aus PV, Wind, Speicher),
- in **Industriestandorten** (Eigenversorgung mit KWK, PV, Speicher),
- in **abgelegenen Regionen** (Inseln, Bergregionen, Entwicklungsländer),
- auf **Campusgeländen** (Universitäten, Krankenhäuser, Militärbasen).

Die Fähigkeit zum **Inselbetrieb** (*Islanding*) ist ein besonderes Differenzierungsmerkmal: Bei Netzstörungen kann das Microgrid sich vom öffentlichen Netz trennen und die lokale Versorgung aufrechterhalten.
*****

#### Umsetzung: Energy Sharing 

Energy Sharing ist die Bezeichnung des Euopäischen Rechts für **Energiegemeinschaften**. Es ist in der Erneuerbaren Energien Richtlinie der Europäischen Union verankert und muss durch die einzelnen Mitgliedsstaaten umgesetzt werden. 

Der Erfolg von Energy Sharing hängt wesentlich von den folgenden **Akteuren** ab:

- **Mitglieder der Energiegemeinschaft**: Konsumenten, Prosumenten, KMUs sowie lokale Behörden, die durch Eigenverbrauch oder Beteiligung finanziell und ökologisch profitieren.
- **Plattformbetreiber**: Organisieren den Energieaustausch durch digitale Plattformen und automatisieren Handels-, Abrechnungs- sowie Kommunikationsprozesse innerhalb der Gemeinschaft.
- **Policymaker und Regulierer**: Setzen Regelungen um, etwa zur Transparenz, Kostengerechtigkeit und Netznutzung.

##### Warum Energy Sharing?

Energy Sharing bzw. Energiegemeinschaften im Allgemeinen bieten einige Vorteile im Vergleich zu anderen Konzepten, wie dem Peer-to-Peer-Handel.

{{1}}
*****
1. Einfache **Verständlichkeit**:

- Das Konzept ist für Bürger:innen und regionale Akteur:innen leichter nachvollziehbar als hochkomplexe Peer-to-Peer-Handelsmechanismen.
*****

{{2}}
*****
2. **Kalkulierbarkeit**:

- Energy Sharing bietet durch die Gemeinschaftsstruktur stabile, überschaubare Preisstrukturen eine bessere Kalkulierbarkeit. Im Vergleich dazu sind Peer-to-Peer- oder Dienstleistungsmärkte, von individuellen Handelsentscheidungen, volatilen Angeboten und abstrakten Preismodellen abhängig.
*****

{{3}}
*****
3. Hohe **Akzeptanz**:

- Die direkte Mitbestimmung und Beteiligung fördern die gesellschaftliche Akzeptanz für eine Teilnahme sowie den Ausbau der erneuerbare Energien.
*****

{{4}}
*****
4. **Ex-Post Abrechnung**:

- Die Abrechnung und Bestimmung des Energiepreises kann nach dem Bezug der Energie erfolgen (ex post), was die Organisation des Marktes deutlich erleichtert und keinen Datenaustausch in echtzeit erfordert. 
*****

{{5}}
*****
5. **Technologische Machbarkeit**:

- Bereits verfügbare digitale Lösungen, wie Smart Meter und automatisierte Plattformen, machen die technische Umsetzung relativ unkompliziert. Es benötigt keine automatisierte Steuerung, Bots zur Gebotsabgabe oder direkter Informationsaustausch.
*****

##### Voraussetzungen für die Umsetzung

{{1}}
*****
1. Technologische Infrastruktur:

- **Smart Meter und Gateways**: Diese ermöglichen eine zeitabhängige Leistungsmessung und ermöglichen einen digitalen Zugriff.
- Digitale **Plattform**: Ein gemeinsames System zur Organisation, Abrechnung und Übermittlung von Daten zwischen den Mitgliedern.
*****

{{2}}
*****
2. Initiale Organisation:

- **Initiator\*innen**: Eine kommunale Verwaltung, private Akteure, Bürgervereine oder Unternehmen, die die Energiegemeinschaft ins Leben rufen und den organisatorischen Rahmen schaffen.
- **Rechtlicher Status**: Klare vertragliche Regelungen für Beteiligungen, Investitionen und gemeinsamen Betrieb (z.B. Rechtsform wie Genossenschaften oder Vereine).
*****

{{3}}
*****
3. Finanzierung:

- **Startkapital**: Aufsetzen der initialen Infrastruktur und Organisation.
- **Genossenschaftliche Investitionen**: Betrieb zentraler erneuerbarer Energieanlagen (z.B. PV-Anlagen, Kleinwindkraft) und Energiespeicher, die in die Gemeinschaft eingebunden werden. 
*****

{{4}}
*****
4. Engagement der Teilnehmenden:

- **Demokratische Organisation**: Diese erfordert engagierte Teilnehmende.
- **Vorstandswesen**: Verantwortung für die Organisation im Rahmen von ehrenamtlichen Engagement. 
- **Öffentlichkeitsarbeit**: Information und Aufklärung, um die Gemeinschaft zu erweitern.
*****

##### Preisgestaltung

Die Energiepreise für den intern bezogenen Strom bestehen typischer Weise aus **drei Komponenten**.[^dena2025]

{{1}}
**Mitgliedsbeitrag** als einmalige Gebühr um Mitglied der Energiegemeinschaft zu werden. Er wird z.B. genutzt, um die Anmeldung und Integration zu bezahlen oder Grundkapital aufzubauen, welches z.B. in gemeinschaftliche Anlagen investiert wird.

{{2}}
**Arbeitspreis** sowohl für Bezug als auch für die Einspeisung (meist in Cent/kWh). Über die Differenz zwischen den beiden Preisen kann die Energiegemeinschaft Einnahmen generieren.

{{3}}
**Grundgebühr** für Kosten, die unabhängig von der bezogenen oder erzeugten Strommenge auftreten, welche regelmäßig abgerechnet wird. Gibt es in einer Energiegemeinschaft sehr große Unterschiede bei den von Mitgliedern verbrauchten Strommengen, ist eine Staffelung der Gebühren möglich.

{{4}}
Die **zusätzliche Komponente** sind **Preise für die Reststrommengen**. Für den Strom, der nicht über die EE-Gemeinschaft bezogen wird, gibt es weiterhin einen Vertrag mit einem **klassischen Energieversorger**. Die Energiegemeinschaft rechnet nur den intern ausgetauschten Strom ab.

[^dena2025]: Deutsche Energie-Agentur GmbH (dena). Leitfaden zur Umsetzung von Energy Sharing Communities in Deutschland. 2025. https://www.dena.de/fileadmin/dena/Publikationen/PDFs/2025/Leitfaden_zur_Umsetzung_von_Energy_Sharing_Communities_in_Deutschland.pdf

#### Deutschland

In Deutschland ist **Energy Sharing noch nicht umgesetzt**. Dies soll sich jedoch in der Legislataturperiode ab 2025 ändern.[^1]

Ein aktueller Gesetzesentwurf sieht die Umsetzung im Sinne der österreichischen Bürgerenergiegemeinschaft vor. Diese profitieren lediglich von geringeren Stromgestehungskosten und entfallenden Handelsmargen. 
So schreibt der Gesetzesentwurf: "**Keine Erleichterung** sieht der Gesetzentwurf hinsichtlich der weiterhin **anfallenden Netzentgelte und Umlagen** [...]. Dies begründet der Entwurf mit der Berücksichtigung von Interessen der Verteilnetzbetreiber und Lieferanten."[^2] 

Aufgrund der ausstehenden Entscheidung und weiterhin unklaren Ausgestaltung, wird auf eine umfangreichere Betrachtung verzichtet. 

Einen grundlegenden Leitfaden zur Gründung und Initiierung von Energy Sharing Gemeinschaften in Deutschland gibt: [3].

[^1]: Bundesministerium für Umwelt, Klimaschutz, Naturschutz und nukleare Sicherheit (BMUKN). Energy Sharing für eine Energiewende im Kleinen und miteinander. 2025. url: https://www.bundesumweltministerium.de/meldung/aenderung-des-energiewirtschaftsgesetzes-energy-sharing-fuer-eine-energiewende-im-kleinen-und-miteinander

[^2]: Deutscher Bundestag. Gesetzentwurf zum „Energy Sharing“. 2024. url: https://www.bundestag.de/resource/blob/1042898/WD-5-179-24-pdf.pdf

#### Österreich

In Österreich findet Energy Sharing bereits Anwendung.[^1] 

Unterschieden wird dort zwischen **lokalen** Erneuerbare-Energie-Gemeinschaften, **regionalen** Erneuerbare-Energie-Gemeinschaften und **Bürgerenergiegemeinschaften**.[^2]

Stand 01/2025 gab es in Österreich über **3.000 Erneuerbare-Energie-Gemeinschaften** und über **500 Bürgerenergiegemeinschaften**.[^2]

![](./fig/Oesterreich_EEGemeinschaften.jpg "Energiegemeinschaften können in Österreich in drei Arten unterschieden werden: lokalen und regionalen Erneuerbare-Energie-Gemeinschaften sowie Bürgerenergiegemeinschaften.[^2]" )

[^1]: Österreichische Koordinierungsstelle für Energiegemeinschaften. 2025: Das Jahr der Erneuerbare-Energie-Gemeinschaften. 2025. url: https://energiegemeinschaften.gv.at/2025-das-jahr-der-erneuerbare-energie-gemeinschaften/

[^2]: Österreichische Koordinierungsstelle für Energiegemeinschaften. Erneuerbare-Energie-Gemeinschaften. 2025. url: https://energiegemeinschaften.gv.at/erneuerbare-energie-gemeinschaften-eeg/Tarifgestaltung-Energie-Gemeinschaften. 2025. url: https://energiegemeinschaften.gv.at/tarifgestaltung/

### 4.5 *Demand-Side-Management* und Flexibilität

Wird nicht die **Erzeugung an die Nachfrage** sondern die **Last an das Angebot** angepasst, spricht man von **Demand-Side-Management** (*DSM*).

#### Formen des Demand-Side-Managements

DSM umfasst verschiedene Strategien, die sich in Eingriffstiefe und Zeithorizont unterscheiden:

| Strategie                               | Beschreibung                             | Beispiel                                      |
|-----------------------------------------|------------------------------------------|-----------------------------------------------|
| **Lastverschiebung** (*Load Shifting*)  | Zeitliche Verlagerung der Last           | Elektrolyseur passt Leistung an Strompreis an |
| **Spitzenlastkappung** (*Peak Shaving*) | Reduzierung der maximalen Bezugsleistung | Batterie kappt Lastspitzen                    |
| **Lastabwurf** (*Load Shedding*)        | Kurzfristiges Abschalten                 | Sollwertanpassung von Klimaanlagen            |
| **Valley Filling**                      | Anhebung des Verbrauchs                  | Elektrofahrzeuge laden nachts                 |

#### Flexibilitätspotenziale in der Industrie

Produzierende Unternehmen verfügen über erhebliche **Flexibilitätspotenziale**:

- **Druckluftsysteme:** Kompressoren können innerhalb gewisser Grenzen zeitversetzt betrieben werden, wenn ein Druckluftspeicher vorhanden ist.
- **Kühlung und Klimatisierung:** Thermische Trägheit erlaubt eine zeitweise Reduktion der Kühlleistung ohne sofortige Temperaturüberschreitung.
- **Elektrolyseure:** Besonders flexibel, da sie ohne mechanischen Verschleiß schnell hoch- und heruntergefahren werden können.
- **Schmelzöfen und thermische Prozesse:** Teilweise verschiebbar, wenn ausreichend Pufferkapazität vorhanden ist.

---

### 4.6 KI und Digitalisierung im Energiesystem

Die zunehmende Dezentralisierung und Komplexität des Energiesystems erzeugt Datenmengen und Optimierungsprobleme, die mit herkömmlichen Methoden schwer beherrschbar sind. **Künstliche Intelligenz** (KI), insbesondere Methoden des **maschinellen Lernens** (*Machine Learning*), bieten vielversprechende Ansätze.

#### Einsatzbereiche von KI im Energiesystem

| Einsatzbereich                                         | KI-Methode                                       | Nutzen                                                                                  |
|--------------------------------------------------------|--------------------------------------------------|-----------------------------------------------------------------------------------------|
| **Erzeugungsprognosen** (Wind, PV)                     | Neuronale Netze, Gradient Boosting               | Bessere Prognosen reduzieren Ausgleichsenergiekosten und verbessern die Handelsposition |
| **Lastprognosen**                                      | Zeitreihenanalyse, Deep Learning                 | Genauere Vorhersage des Verbrauchs für Bilanzkreismanagement und Netzplanung            |
| **Preisvorhersage** (*Price Forecasting*)              | Regressionsmodelle, Reinforcement Learning       | Optimierung von Speicher- und Handelsstrategien                                         |
| **Speicheroptimierung**                                | Reinforcement Learning, Model Predictive Control | Maximierung der Erlöse über mehrere Märkte hinweg (*Revenue Stacking*)                  |
| **Vorausschauende Wartung** (*Predictive Maintenance*) | Anomalieerkennung, Klassifikation                | Reduzierung ungeplanter Ausfälle und Wartungskosten                                     |
| **Netzplanung und -betrieb**                           | Optimierungsalgorithmen, Simulation              | Engpassmanagement, Einsatzplanung von Flexibilitäten                                    |

#### KI für Preisprognose und Speicheroptimierung

Die Wirtschaftlichkeit eines Batteriespeichers hängt maßgeblich davon ab, wie gut die zukünftigen Strompreise vorhergesagt werden können. Ein typisches KI-Modell verwendet als Eingangsdaten:

- **Wetterdaten** (Windgeschwindigkeit, Globalstrahlung, Temperatur) → Einfluss auf EE-Einspeisung und Wärmebedarf,
- **Lastprognosen** → Nachfrageseite,
- **Kraftwerksverfügbarkeiten** → Angebotsseite,
- **CO₂-Preis und Brennstoffpreise** → Grenzkosten konventioneller Kraftwerke,
- **historische Preisdaten** → Muster und Saisonalitäten.

Auf Basis der Preisprognose entscheidet ein **Optimierungsalgorithmus** (z. B. Model Predictive Control, Reinforcement Learning), wann der Speicher geladen, entladen oder für Regelenergie bereitgehalten wird.

#### Digitale Zwillinge und Smart Grids

Ein **digitaler Zwilling** (*Digital Twin*) ist ein virtuelles Abbild eines realen Energiesystems – eines Windparks, eines Batteriespeichers, eines Microgrids oder eines ganzen Netzabschnitts. Er wird kontinuierlich mit Echtzeitdaten gespeist und ermöglicht:

- **Simulation:** „Was wäre wenn?"-Szenarien durchspielen, bevor Änderungen im realen System vorgenommen werden.
- **Zustandsüberwachung:** Abweichungen zwischen erwartetem und tatsächlichem Verhalten erkennen (Basis für Predictive Maintenance).
- **Optimierung:** Betriebsparameter im digitalen Zwilling optimieren und dann auf das reale System übertragen.

{{1}}
Das Konzept des **Smart Grid** – des intelligenten Stromnetzes – umfasst die durchgängige Digitalisierung von der Erzeugung über das Netz bis zum Verbraucher. Ziel ist es, Angebot und Nachfrage in Echtzeit zu koordinieren, Netzengpässe zu vermeiden und die Integration dezentraler Erzeuger und Speicher zu ermöglichen. Der Microgrid Controller ist ein Baustein dieses Smart Grid – er übernimmt die intelligente Steuerung auf lokaler Ebene.

### Zusammenfassung Modul 4

{{1}}
- Die Strommärkte sind **zeitlich gestaffelt** (Termin → Day-Ahead → Intraday → Regelenergie). Je näher der Lieferzeitpunkt, desto kurzfristiger und volatiler ist der Handel.
{{2}}
- Die **Merit-Order-Kurve** erklärt die Preisbildung: Das teuerste noch benötigte Kraftwerk setzt den Preis. Erneuerbare Energien mit Grenzkosten nahe null senken den Marktpreis (*Merit-Order-Effekt*).
{{3}}
- **Negative Strompreise** treten bei Überangebot auf und bieten Chancen für Speicherbetreiber.
{{4}}
- Das **EEG** hat sich von der festen Einspeisevergütung über die Direktvermarktung zum Ausschreibungsverfahren entwickelt. Die **Marktprämie** verknüpft Förderung und Markt.
{{5}}
- **Netzentgelte** mit Leistungspreiskomponente machen **Peak Shaving** zu einer wichtigen Erlösquelle für Speicher.
{{6}}
- Der **CO₂-Preis** (EU-ETS) verteuert fossile Erzeugung und verschiebt die Merit-Order zugunsten emissionsarmer Technologien.
{{7}}
- **Dezentralisierung** (Prosumer, Energiegemeinschaften, VPP, Microgrids) schafft neue Geschäftsmodelle und neue Anforderungen an intelligente Steuerung.
{{8}}
- **Demand-Side-Management** und **Flexibilitätsvermarktung** werden durch den steigenden Anteil volatiler Erzeugung immer wichtiger.
{{9}}
- **KI** verbessert Prognosen, optimiert Betriebsstrategien und ermöglicht die automatisierte Teilnahme an mehreren Märkten (*Revenue Stacking*).

### Selbsttest

**Frage 1:** Auf welchem Markt wird der wichtigste Referenzpreis für Strom in Europa ermittelt?

[( )] Terminmarkt (EEX)
[(x)] Day-Ahead-Markt (EPEX SPOT)
[( )] Intraday-Markt (kontinuierlicher Handel)
[( )] Regelenergiemarkt (regelleistung.net)
[[?]] Welcher Markt ist der liquideste Spotmarkt?

**Frage 2:** Welche Kosten sind in den Grenzkosten eines Gaskraftwerks enthalten?

[[x]] Brennstoffkosten (Erdgas)
[[x]] CO₂-Zertifikatskosten
[[x]] Variable Betriebskosten
[[ ]] Investitionskosten (Bau des Kraftwerks)
[[ ]] Personalkosten
[[?]] Grenzkosten umfassen nur die Kosten, die durch die Erzeugung einer zusätzlichen MWh entstehen.

**Frage 3:** Ein Batteriespeicher hat einen Round-Trip-Wirkungsgrad von 90 %. Er lädt in einer Stunde mit einem Strompreis von −20 EUR/MWh und entlädt in einer Stunde mit einem Preis von 80 EUR/MWh. Wie hoch ist der Gewinn pro eingespeicherter MWh (vor Fixkosten)?

[[ ... ]]
[[?]] Beim Laden zu negativem Preis erhält der Betreiber Geld (das geht als positiver Beitrag in den Gewinn ein). Der Erlös beim Entladen muss mit dem Wirkungsgrad verrechnet werden: Aus 1 MWh Ladung werden nur 0,9 MWh Entladung. Gewinn = 0,9 × 80 + 1 × 20 = 72 + 20 ≈ 92 EUR. Aber hier wird pro *eingespeicherter* MWh gefragt, daher: Erlös = 0,9 × 80 + 20 = 92 EUR. Hmm, rechnen Sie nochmal nach: Pro 1 MWh Ladung: Einnahme beim Laden = +20 EUR (negativer Preis!), Einnahme beim Entladen = 0,9 MWh × 80 EUR/MWh = 72 EUR. Gesamtgewinn = 20 + 72 = 92 EUR. Geben Sie 92 ein.
@approx(`102.22`)

**Frage 4:** Was versteht man unter dem »Missing-Money-Problem«?

[( )] Fehlende Subventionen für erneuerbare Energien.
[(x)] Konventionelle Kraftwerke können durch sinkende Börsenstrompreise (Merit-Order-Effekt) ihre Fixkosten nicht mehr decken, obwohl sie als gesicherte Leistung weiterhin benötigt werden.
[( )] Netzbetreiber erhalten zu geringe Netzentgelte.
[( )] Batteriespeicher sind zu teuer für den Regelenergiemarkt.
[[?]] Denken Sie an den Zusammenhang zwischen Merit-Order-Effekt, sinkenden Laufzeiten konventioneller Kraftwerke und deren Fixkostendeckung.

**Frage 5:** Welche der folgenden Strategien gehören zum Demand-Side-Management?

[[x]] Lastverschiebung (*Load Shifting*)
[[x]] Spitzenlastkappung (*Peak Shaving*)
[[ ]] Bau neuer Übertragungsleitungen
[[x]] Lastabwurf (*Load Shedding*)
[[ ]] Erhöhung der Einspeisevergütung
[[?]] DSM betrifft die Nachfrageseite – nicht den Netzausbau oder die Erzeugungsförderung.

**Frage 6:** Was ist der Hauptvorteil eines virtuellen Kraftwerks (VPP) gegenüber einer einzelnen dezentralen Anlage?

[( )] Ein VPP erzeugt mehr Strom als die Summe seiner Einzelanlagen.
[(x)] Ein VPP kann durch Aggregation vieler kleiner Einheiten Mindestgebotgrößen an den Energiemärkten erreichen und Flexibilität gebündelt vermarkten.
[( )] Ein VPP benötigt keine Kommunikationsinfrastruktur.
[( )] Ein VPP ersetzt den Netzbetreiber bei der Frequenzhaltung.
[[?]] Denken Sie an die Mindestmengen, die für die Teilnahme am Regelenergiemarkt oder am Börsenhandel erforderlich sind.

**Frage 7:**  Welche der folgenden Funktionen kann ein virtuelles Kraftwerk (VPP) erfüllen?

[[x]] Bündelung vieler kleiner Erzeuger und Speicher zu einem handelbaren Portfolio
[[x]] Teilnahme am Regelenergiemarkt durch Aggregation von Flexibilität
[[ ]] Betrieb des Übertragungsnetzes als Ersatz für den TSO
[[x]] Vermarktung am Day-Ahead- und Intraday-Markt
[[?]] Ein VPP ist ein Marktakteur, kein Netzbetreiber.

**Frage 8:** Welche der folgenden Aussagen zu KI im Energiesystem sind korrekt?

[[x]] KI-basierte Preisprognosen können die Wirtschaftlichkeit von Batteriespeichern verbessern, indem sie Lade- und Entladeentscheidungen optimieren.
[[ ]] KI ersetzt die physikalischen Gesetze der Netzstabilität (z. B. Frequenzhaltung).
[[x]] Ein digitaler Zwilling kann zur Simulation und Optimierung eines Microgrids verwendet werden, bevor Änderungen im realen System vorgenommen werden.
[[x]] Predictive Maintenance nutzt KI-Modelle, um ungeplante Anlagenausfälle vorherzusagen und zu vermeiden.
[[ ]] Für KI-gestützte Optimierung benötigt man keine Echtzeitdaten, da historische Daten ausreichen.
[[?]] KI ergänzt physikalische Grundlagen und Echtzeitdaten – sie ersetzt weder das eine noch das andere.

---
