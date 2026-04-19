<!--
author:    Peter Vennemann
email:     vennemann@fh-muenster.de
version:   0.0.1
date:      16.04.2026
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

Die Energieversorgung, und in besonderem Maß die Stromversorgung, ist heute Lebensnerv und Rückgrat unserer Gesellschaft, ohne die zivilisiertes Leben nicht mehr vorstellbar ist.

![](./fig/logo.svg)

In diesem Kurs verstehen wir die wesentlichen physikalischen, technischen und wirtschaftlichen Grundlagen des Stromversorgungssystems. Wir werden aktuelle Entwicklungen einordnen und künftige Entwicklungen bewerten können.

[PDF-Version des Kursmaterials herunterladen](...)

{{1}}
*****
**Haben Sie konkrete Erwartungen an diese Veranstaltung?**

[[___ ___ ___]]

*****

{{2}}
*****
**Geplante Lernziele:**

- physikalische Begriffe wie Energie, Arbeit, Leistung, Wirkungsgrad und thermodynamische Grenzen korrekt erklären und Größenordnungen einordnen
*****

{{3}}
- Aufbau und die Funktionsweise des deutschen Stromversorgungssystems (Erzeugung, Transport, Verteilung, Speicherung) beschreiben

{{4}}
- wichtige Stromerzeugungstechnologien – konventionell und regenerativ,Vor- und Nachteile kennen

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
                09:30         11:00   11:15     12:30           13:30     14:45   15:00   16:00
                +-----------------+   +-------------+           +-------------+   +-----------+ 
    Anreise     |       90        |   |     75      |           |      75     |   |    60     |
                +-----------------+   +-------------+           +-------------+   +-----------+
  Tag 2: 

    8:30          10:00   10:15        11:45           12:45  13:45   14:00  15:00
    +-----------------+   +----------------+           +----------+   +-----------+ 
    |       90        |   |       90       |           |    60    |   |    60     | Abreise
    +-----------------+   +----------------+           +----------+   +-----------+
  

```
*****

---
