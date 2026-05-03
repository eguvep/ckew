<!--
author:    Peter Vennemann
email:     vennemann@fh-muenster.de
version:   0.4.0
date:      03.04.2026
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
In diesem Kurs verstehen wir die wesentlichen physikalischen, thermodynamischen, technischen und wirtschaftlichen **Grundlagen unserer Energieversorgung** mit Fokus auf das **Stromversorgungssystem**. Wir werden aktuelle Entwicklungen einordnen und künftige Entwicklungen bewerten können.

Den Schwerpunkt bilden **konzeptionell dauerhafte** Grundlagen: ökonomische Prinzipien, Marktmechanismen, energiepolitische Rahmenbedingungen und die Struktur zentraler Energiemärkte. Tagesaktuelle Entwicklungen werden anhand dieser Konzepte bewertbar und Implikationen, z. B. für Siemens Produkte, ableitbar.

[PDF-Version des Kursmaterials herunterladen](https://ckew-7e3905.fh-muenster.io/ckew.pdf)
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
		  |<--Grundlagen--->|   |<----------------Stromerzeugung und Übertragung------------->|
		  Begriffe ThD Mengen   Th.-KW Biog.-BS PV  ST  Wind  Wasser  KE  Drehstrom Netzführung
  Tag 2: 

    8:30          10:00   10:15        11:45           12:45  13:45   14:00  15:00
    +-----------------+   +----------------+           +----------+   +-----------+ 
    |       90        |   |       90       |           |    60    |   |    60     | Abreise
    +-----------------+   +----------------+           +----------+   +-----------+
    |<--Speicher und Wasserstoff--->|<-----------Märkte und Regulierung---------->|
	PSW  CAES Carnot-B BESS  H2 PtX   Merit.O. Regulierung  Handel E.Sharing DSM KI

```
*****

---
