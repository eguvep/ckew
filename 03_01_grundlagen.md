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
