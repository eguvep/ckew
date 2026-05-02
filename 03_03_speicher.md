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
