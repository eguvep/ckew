# Crashkurs Energiewende

Beschreibung:
- Technisch und naturwissenschaftlich anspruchsvoller Intensivkurs zu Grundlagen und
  aktuellen Entwicklungen des Stromversorgungssystems, der Energiemärkte und der Energiewende.
- Ausgerichtet auf den betrieblichen Kontext des Siemens Microgrid Controllers (*Microgrid Controller*).
- Format: 2 Präsenztage, je 4 Blöcke à ca. 90 Minuten; LiaScript-basiert, interaktiv.
- Kurssprache: Deutsch; englische Fachbegriffe werden *kursiv* eingeführt und erläutert.

Zielgruppe:
- Ca. 15 Mitarbeitende bei Siemens aus Vertrieb und Entwicklung im Bereich Microgrid Controller.
- Gemischte Gruppe: Ingenieurinnen und Ingenieure (Elektrotechnik, Energietechnik, ggf.
  Maschinenbau, Informatik) sowie Mitarbeitende mit kaufmännischem Hintergrund.

Vorkenntnisse:
- Technische Teilnehmende: Teilweise Kenntnisse in Elektrotechnik und Energietechnik vorhanden;
  Als Exkurs markierte, vertiefende Zusammenhänge können bei Bedarf übersprungen werden oder im Selbsstudium durchgearbeitet werden.
- Kaufmännische Teilnehmende: Kein technisches Fachstudium vorausgesetzt; physikalische und
  technische Grundlagen werden anschaulich und zugänglich erklärt.
- Alle Teilnehmenden: Kenntnis des Produkts Microgrid Controller aus dem Arbeitsalltag.

Lernziele (Überblick):
- Grundlegende physikalische, technische und wirtschaftliche Zusammenhänge des modernen
  Stromversorgungssystems verstehen und erklären können.
- Aktuelle Entwicklungen der Energiewende einordnen können.
- Implikationen für typische Kundensituationen und Einsatzbereiche des Microgrid Controllers
  ableiten und kommunizieren können.
- Einfache energiewirtschaftliche Berechnungen durchführen und interpretieren können.
- In einer Fallanalyse oder einem Planspiel eine optimale Betriebsstrategie entwickeln und
  begründen können.

---

## Modul 1: Physikalische Grundlagen und Energieflüsse

> **Block 1 – Tag 1, Vormittag vor der Pause (ca. 90 Minuten)**

Kurzbeschreibung:
- Einführung in grundlegende physikalische Begriffe und Größenordnungen rund um Energie und
  Leistung; Überblick über globale und anthropogene Energieflüsse.
- Dieses Modul legt das begriffliche Fundament für alle folgenden Module.
- Besonderer Wert auf Anschaulichkeit und Alltagsbezug für kaufmännische Teilnehmende
  (*Threshold Knowledge*).

Bezug zu Lernzielen:
- Grundlegende physikalische Begriffe korrekt erklären und Größenordnungen einordnen können.
- Energieflüsse im Gesamtsystem verstehen als Vorbereitung auf Erzeugung, Speicherung und Märkte.

Geplante Aktivitäten:
- Erklärender Lehrtext mit eingebetteten Grafiken (z. B. Sankey-Diagramme für Energieflüsse).
- Kleine Berechnungsaufgabe: Einheiten umrechnen, Größenordnungen abschätzen.
- Verständnisfragen / Quiz am Ende des Moduls.

### 1.1 Energie, Leistung und Einheiten

Fokus:
- Begriffe: Energie, Leistung, Arbeit, Wirkungsgrad; SI-Einheiten und gebräuchliche
  Einheiten (kWh, MWh, TWh, GW etc.).
- Größenordnungen und Alltagsvergleiche (z. B. Jahresverbrauch eines Haushalts,
  Leistung eines Kraftwerks).
- Kurzeinführung: Primärenergie, Endenergie, Nutzenergie.

Geplante Interaktivität:
- Verständnisfragen (z. B. Multiple-Choice) zu Einheiten und Größenordnungen.
- Kleine Berechnungsaufgabe mit direktem Feedback (z. B. überraschende Vergleiche wie kleine Dauerleistung (WLAN Repeater) und hohe, nur kurz benötigte Leistung (Backofen) oder Vergleich Energieinhalt 4 Mignon-Zellen, Wassereimer auf 200 m Höhe, Tasse Teewasser erwärmen, ...)
  Abschätzung des Jahresenergieverbrauchs).

### 1.2 Thermodynamische Grundlagen und Wirkungsgradgrenzen

Fokus:
- Erster und zweiter Hauptsatz der Thermodynamik (qualitativ und quantitativ).
- Carnot-Wirkungsgrad: Herleitung, Bedeutung, typische Zahlenwerte.
- Exergie und Anergie: Qualität von Energie (Kurzüberblick).
- Wirkungsgradketten: Beispiele aus Stromerzeugung und -übertragung.

Geplante Interaktivität:
- Berechnungsaufgabe: Carnot-Wirkungsgrad für typische Temperaturen berechnen
  (interaktive Python-Code-Zelle).
- Reflexionsfrage: „Warum kann man Wärme nicht vollständig in Strom umwandeln?
  Was bedeutet das für Speichertechnologien?"

### 1.3 Globale und anthropogene Energieflüsse

Fokus:
- Weltweiter Primärenergieverbrauch: Größenordnung, Träger, regionale Verteilung.
- Anthropogener Energieumsatz im Vergleich zu natürlichen Energieflüssen
  (Solarstrahlung, geothermischer Fluss etc.).
- Deutschlands Energieversorgung: Primärenergiemix, Endenergieverbrauch, Stromerzeugungsmix
  (aktueller Stand).
- Statistische Effekte der Wirkungsgradmethode.
- Kurzüberblick: CO₂-Emissionen und Klimaziele als Rahmenbedingung der Energiewende.

Geplante Interaktivität:
- Sankey-Diagramm oder interaktive Grafik zu Energieflüssen (Visualisierung).
- Diskussionsimpuls: „Welcher Anteil des deutschen Energieverbrauchs ist bereits
  ‚elektrifiziert' (Hochlauf Wärmepumpen, Elektromobilität)? Was bedeutet das für den Primärenergieverbrauch?"
- Abschluss-Quiz Modul 1 (Multiple-Choice, Single-Choice).

---

## Modul 2: Stromerzeugung, Netztechnik und Systemführung

> **Block 2 – Tag 1, Vormittag, nach der Kaffeepause, erster Teil (ca. 75 Minuten) und Nachmittag vor der Kaffeepause, zweiter Teil (ca. 75 Minuten)**

Kurzbeschreibung:
- Überblick über konventionelle und regenerative Stromerzeugungstechnologien sowie
  Kraft-Wärme-Kopplung (*KWK*).
- Kraftwerskpark, einschließlich, Wind- und Wasserkraft in Deutschland. Entwicklung, Kraftwerksstrategie der Bundesregierung.
- Technik Windraftanlage (Komponenten, Aerodynamik, Betzsches Gesetz, Ertragsberechnung)
- Technik PV (Arten, wie Agri-PV, Freiflächen-PV, MPP-Tracking, Bypassdioden, Prüfverfahren, Planungsverfahren, Ertragsberechnung) 
- Grundlagen des Drehstromnetzes, Aufbau der Übertragungs- und Verteilnetze, der Netzebenen und der Systemführung, N-1 Kriterium.
- Spannungshaltung, Phasenschieberbetrieb. Problematik bei Erdkabeln.
- Hochspannungsgleichstromübertragung. Schaltung von Gleichstromstrecken.

Bezug zu Lernzielen:
- Aufbau und Funktionsweise des deutschen Stromversorgungssystems beschreiben können.
- Wichtigste Stromerzeugungstechnologien sowie deren Vor- und Nachteile benennen können.

Geplante Aktivitäten:
- Erklärender Lehrtext mit Tabellen (Vergleich Erzeugungstechnologien) und Grafiken
  (Netzebenen, Systemführung).
- Exkurse (modulare Vertiefungsabschnitte, situativ einbeziehbar).
- Diskussionsimpuls und Abschluss-Quiz.

### 2.1 Konventionelle Stromerzeugung

Fokus:
- Kraftwerkstypen: Dampfkraftwerk (Kohle, Gas, Kernkraft), Gasturbine, GuD-Kraftwerk.
- Wirkungsgrade, typische Leistungsklassen, Regelbarkeit.
- Kraft-Wärme-Kopplung (*KWK*): Prinzip, Vorteile, Einsatzbereiche.
- Bedeutung im aktuellen und künftigen Erzeugungsmix (Rückbau, Kapazitätsreserve, Kraftwerksstrategie).

Geplante Interaktivität:
- Tabelle: Vergleich der Technologien nach Wirkungsgrad, CO₂-Emissionen, Regelbarkeit.
- Verständnisfragen (Single- oder Multiple-Choice).

### 2.2 Regenerative Stromerzeugung

Fokus:
- Photovoltaik (*PV*): Arten (Dach-, Freiflächen-, Agri-PV, Funktionsprinzip, Verschaltung, Umrichtertechnik, MPP-Tracking, Bypassdioden, Systemaufbau, typische Erträge, Flächenbedarf.
- Windkraft (onshore / offshore): Funktionsprinzip, Aerodynamik, Bauteile und Materialien, Standortfaktoren, Volllaststunden, Ertragsberechnung.
- Wasserkraft, Biomasse, Geothermie: Kurzüberblick, auch Fischschutz als aktuelle Aufgabe.
- Volatilität und Systemintegration: Herausforderungen durch schwankende Einspeisung
  (*Duck Curve*, Residuallast).

Geplante Interaktivität:
- Interaktiver Plot: Residuallastkurve in Abhängigkeit vom PV/Wind-Anteil
  (Python-Code-Zelle).
- Diskussionsimpuls: „Was passiert mit dem Stromnetz, wenn der Wind nicht weht und
  die Sonne nicht scheint – und gleichzeitig viele Kraftwerke abgeschaltet sind?"

### 2.3 Drehstromnetz und Netzebenen

Fokus:
- Grundprinzip Drehstrom (qualitativ; technische Details im Exkurs).
- Netzebenen: Übertragungsnetz (Höchstspannung), Verteilnetz (Hoch-, Mittel-, Niederspannung).
- Aufgaben der Netzbetreiber (*TSO*, *DSO*): Übertragungsnetzbetreiber und Verteilnetzbetreiber.
- Netzengpässe und *Redispatch*.
- Hochspannungsgleichstromübertragung. Technik, Schalten, Vor- und Nachteile.

Geplante Interaktivität:
- Grafik: Übersicht Netzebenen mit typischen Spannungsebenen und Verbrauchern.
- Verständnisfragen.

> **Exkurs 2.3-E: Drehstromgrundlagen (vertiefend)**
>
> Fokus: Mathematische Grundlagen des Drehstroms (Phasen, Zeiger, Leistungsdreieck,
> Blindleistung, *cos φ*). Für erfahrene Ingenieurinnen und Ingenieure; kann übersprungen werden.
> Problem bei Erdkabeln.
>
> Geplante Interaktivität: Berechnungsaufgabe zur Blindleistungskompensation.

### 2.4 Systemführung und Netzstabilität

Fokus:
- Frequenz und Spannung als zentrale Regelgrößen des Stromnetzes.
- Momentanreserve, Primär-, Sekundär- und Tertiärregelung (Frequenzhaltung).
- Bilanzkreismanagement und Ausgleichsenergie.
- Systemdienstleistungen (*SDL*): Ausführlich, da sehr relevant für Speicher und Microgrid Controller.
- Auswirkungen der Energiewende auf die Systemstabilität (sinkende Schwungmasse,
  Inertia-Problem).

Geplante Interaktivität:
- Grafik/Animation: Frequenzabweichung und Regelantwort.
- Berechnung des Momentanreserveangebots einer gegebenen Schwungmasse, eventuell in Python-Codeblock.
- Diskussionsimpuls: „Welche Rolle kann ein Batteriespeicher bei der Frequenzhaltung spielen?
  Ist das für unsere Kunden relevant?"
- Abschluss-Quiz Modul 2 (Multiple-Choice, Single-Choice).

---

## Modul 3: Speichertechnologien und Wasserstoff

> **Block 3 – Tag 1, Nachmittag nach der Kaffepause, (ca. 60 Minuten)**

Kurzbeschreibung:
- Zentrales Modul des Kurses mit inhaltlichem Schwerpunkt gemäß Kursanalyse.
- Überblick über alle relevanten Speichertechnologien; besonderer Fokus auf
  Batteriespeicher und Wasserstoff.
- Einordnung nach typischen Einsatzbereichen und energiewirtschaftlichen Kennzahlen.

Bezug zu Lernzielen:
- Wichtigste Speichertechnologien beschreiben und typische Einsatzbereiche einordnen können.
- Einfache Berechnungen zu Speicherkennzahlen (Kapazität, Wirkungsgrad, *LCOE*) durchführen.
- Rolle von Speichern im Energiesystem und für den Microgrid Controller verstehen.

Geplante Aktivitäten:
- Erklärender Lehrtext mit Vergleichstabelle der Technologien.
- Interaktive Berechnungsaufgaben (Python-Code-Zellen).
- Exkurse zu einzelnen Technologien (überspringbar).
- Diskussionsimpulse und Abschluss-Quiz.

### 3.1 Überblick und Klassifikation von Speichertechnologien

Fokus:
- Dimensionen des Vergleichs: Kapazität, Leistung, Entladezeit, Wirkungsgrad,
  Lebensdauer, Kosten, *round-trip efficiency*.
- Anwendungsfelder: kurzfristige Regelenergie, täglicher Ausgleich, saisonale Speicherung.
- Überblickstabelle: Pumpspeicher, Druckluftspeicher (*CAES, AA-CAES*), Lithium-Ionen-Batterie,
  Redox-Flow-Batterie, Wasserstoff, *Power-to-X*, Carnot-Batterie.

Geplante Interaktivität:
- Interaktive Vergleichstabelle oder Radar-Chart (Python-Plot).
- Reflexionsfrage: „Welche Speichertechnologie passt zu welchem Anwendungsfall? Begründung."

### 3.2 Pumpspeicher und mechanische Speicher

Fokus:
- Pumpspeicherkraftwerk: Funktionsprinzip, Wirkungsgrad, Unterscheidung (z. B. Wellenausrichtung), typische Anlagen in Deutschland/Europa.
- Druckluftspeicher (*CAES*, *AA-CAES*): Prinzip und Potenzial. T-s-Diagramm.
- Schwungradspeicher: Kurzüberblick (Relevanz für Kurzzeit-Regelenergie).

Geplante Interaktivität:
- Berechnungsaufgabe: Energieinhalt eines Pumpspeichersees aus Höhe und Volumen abschätzen.

> **Exkurs 3.2-E: Unterseespeicher und thermische Speicher (Carnot-Battery) (*Pumped Heat Energy Storage*): Funktionsprinzip, Effizienz, Einsatzbereiche.
> Kann situativ übersprungen werden.

### 3.3 Batteriespeicher (Schwerpunkt)

Fokus:
- Elektrochemische Grundlagen (qualitativ): Zelle, Modul, System.
- Lithium-Ionen-Technologie: Funktionsprinzip, Zellchemien (NMC, LFP etc.),
  Kenndaten, Degradation, Sicherheit.
- Forschungsschwerpunkte, z. B. günstigerere Rohstoffe wie Natrium, geringeres Gewicht durch aktive Elektroden, geringers Gewicht durch Verwendung des Luftsauerstoffs, weitere Ansätze
- Redox-Flow-Batterien: Prinzip, Vor- und Nachteile, Einsatzbereiche.
- Stationäre Batteriespeicher im Energiesystem: *BESS* (*Battery Energy Storage System*),
  typische Anwendungen (Regelenergie, *Peak Shaving*, Eigenverbrauchsoptimierung,
  Netzdienstleistungen).
- Kostenentwicklung: *LCOE* für Batteriespeicher, Lernkurve.
- Relevanz für den Microgrid Controller: Schnittstellen und Optimierungsaufgaben.

Geplante Interaktivität:
- Berechnungsaufgabe: *LCOE* eines Batteriespeichers schätzen (interaktive Python-Code-Zelle).
- Berechnungsaufgabe: Speicherkapazität für *Peak Shaving* dimensionieren.
- Diskussionsimpuls: „Welche Zellchemie ist für welchen Einsatzfall bei unseren Kunden
  am sinnvollsten?"

### 3.4 Wasserstoff und *Power-to-X*

Fokus:
- Elektrolyse: Typen (alkalisch, PEM, Festoxid), Wirkungsgrade, Systemaufbau.
- Wasserstoff-Farbenlehre: grün, blau, grau, türkis – Kurzüberblick.
- *Hydrogen Ladder*: sinnvolle vs. weniger sinnvolle Einsatzbereiche für Wasserstoff.
- *Power-to-X*: Methan (*Power-to-Gas*), Ammoniak, synthetische Kraftstoffe –
  Prinzip und Wirkungsgradketten.
- Saisonale Speicherung: Potenzial und Herausforderungen.

Geplante Interaktivität:
- Wirkungsgradkette: Interaktive Darstellung (Python-Plot) – von Windstrom zu
  synthetischem Methan und zurück zu Strom.
- Diskussionsimpuls: „Für welche unserer Kundensegmente könnte Wasserstoff als
  Speichertechnologie relevant werden?"
- Abschluss-Quiz Modul 3 (Multiple-Choice, Single-Choice, ggf. numerische Abfrage).

---

## Modul 4: Energiemärkte, Marktdesign und Regulierung

> **Block 4 – Tag 2, Vormittag, (ca. 2 × 90 Minuten)**

Kurzbeschreibung:
- Einführung in die Struktur und Funktionsweise der deutschen und europäischen Energiemärkte (Schwerpunkt!).
- Marktdesign, Preisbildung, Regulierung und energiewirtschaftliche Konzepte,
  die für die Betriebsstrategie des Microgrid Controllers direkt relevant sind.

Bezug zu Lernzielen:
- Funktionsweise zentraler Energiemärkte erklären können (*Merit-Order*, *LCOE*,
  Grenzkostenprinzip, Emissionshandel).
- Marktdaten und Preissignale interpretieren und auf Betriebsstrategien anwenden können.
- Regulatorische Trends auf Relevanz für das eigene Produktfeld einschätzen können.

Geplante Aktivitäten:
- Erklärender Lehrtext mit Grafiken (Merit-Order-Kurve, Marktstruktur).
- Interaktive Python-Simulation zur Merit-Order.
- Berechnungsaufgaben und Diskussionsimpulse.
- Exkurs zu Finanzmarktstrategien (überspringbar).

### 4.1 Struktur der Energiemärkte (Schwerpunkt)

Fokus:
- Marktebenen: Terminmarkt (*Forward Market*), *Day-Ahead*-Markt, *Intraday*-Markt,
  Regelenergiemarkt (*Balancing Market*).
- Finanzielle Märkte
- Handelsplätze: EPEX SPOT, EEX.
- Kontinuierlicher Handel (Funktionsweise)
- OTC
- Akteure: Erzeuger, Händler, Aggregatoren, Netzbetreiber, Endkunden.
- *Unbundling*: Trennung von Erzeugung, Übertragung und Vertrieb (regulatorische Grundlage). Natürliches Monopol und Regulierungsnotwendigkeit
- Internalisierung externer Effekte und Emissionshandel.

Geplante Interaktivität:
- Grafik: Überblick Marktstruktur und Handelsfristen.
- Verständnisfragen.

### 4.2 Preisbildung und *Merit-Order*

Fokus:
- Grenzkostenprinzip: Warum bestimmt das teuerste eingesetzte Kraftwerk den Preis?
- *Merit-Order*-Kurve: Aufbau, Verschiebung durch erneuerbare Energien,
  *Merit-Order-Effekt*.
- Negative Strompreise: Ursachen, Häufigkeit, Folgen für Betriebsstrategien.
- *LCOE* (*Levelized Cost of Energy*): Definition, Berechnung, Vergleich der Technologien.

Geplante Interaktivität:
- Interaktive Merit-Order-Simulation (Python-Code-Zelle): Kraftwerke ein-/ausschalten,
  Preis ablesen.
- Berechnungsaufgabe: *LCOE* für eine PV-Anlage oder einen Batteriespeicher abschätzen.
- Diskussionsimpuls: „Welche Auswirkungen hat ein negativer Strompreis auf die
  Betriebsstrategie eines Batteriespeichers?"

### 4.3 Regelenergiemarkt und Systemdienstleistungen

Fokus:
- Produkte: *FCR* (*Frequency Containment Reserve*), *aFRR*, *mFRR*.
- Präqualifikation und Ausschreibungsverfahren (Kurzüberblick).
- Erlöspotenziale für Batteriespeicher aus Regelenergie.
- *Balancing Groups* und Ausgleichsenergie (*Imbalance Settlement*).

Geplante Interaktivität:
- Berechnungsaufgabe: Erlösschätzung für einen Batteriespeicher im Regelenergiemarkt.
- Verständnisfragen.

### 4.4 Regulierung, EEG und Klimapolitik

Fokus:
- Erneuerbare-Energien-Gesetz (*EEG*): Einspeisevergütung, Direktvermarktung,
  Marktprämie, aktuelle Novellen.
- Netzentgelte und Umlagen: Struktur, Bedeutung für Eigenverbrauchsoptimierung
  und *Peak Shaving*.
- Emissionshandel (*EU-ETS*): Funktionsweise, aktueller CO₂-Preis, Wirkung auf
  die Merit-Order.
- Kraftwerksstrategie und *Capacity Market*: aktuelle Diskussion in Deutschland.
- Europäischer Rahmen: *Fit for 55*, *European Green Deal* (Kurzüberblick).

Geplante Interaktivität:
- Diskussionsimpuls: „Wie verändern steigende CO₂-Preise die Wirtschaftlichkeit
  von Gaskraftwerken und Batteriespeichern?"
- Verständnisfragen.

> **Exkurs 4.4-E: Energiehandelsstrategien (vertiefend)**
>
> Fokus: Arbitragestrategien, Terminmarktabsicherung, *Price Forecasting* –
> für Teilnehmende mit Interesse an der kaufmännischen Tiefe. Kann übersprungen werden.

- Abschluss-Quiz Modul 4 (Multiple-Choice, Single-Choice).

---

## Modul 5: Zukunftsthemen der Energiewende

> **Block 5 – Tag 2, Nachmittag vor der Kaffeepause, (ca. 60 Minuten)**

Kurzbeschreibung:
- Überblick über zentrale Zukunftsthemen: Sektorkopplung, Dezentralisierung,
  *Demand-Side-Management* (*DSM*), *Energy Sharing* und KI im Energiesystem.
- Einordnung dieser Trends in den Kontext des Microgrid Controllers und
  typischer Kundensegmente.

Bezug zu Lernzielen:
- Zukunftsthemen erklären und auf das eigene Produktfeld anwenden können.
- Mögliche künftige Einsatzbereiche des Microgrid Controllers identifizieren und
  argumentativ vertreten können.

Geplante Aktivitäten:
- Kompakter Lehrtext mit Grafiken und Fallbeispielen.
- Diskussionsimpulse als Vorbereitung auf das Planspiel.
- Abschluss-Quiz Modul 5.

### 5.1 Sektorkopplung und Dekarbonisierung

Fokus:
- Begriff und Bedeutung der Sektorkopplung: Strom, Wärme, Verkehr, Industrie.
- Elektrifizierung von Wärme (Wärmepumpen) und Mobilität (E-Mobilität):
  Kurzüberblick, Lastprofile, Netzauswirkungen.
- *All-Electric Society*: Potenziale und Herausforderungen.
- Relevanz für Microgrid Controller: Steuerung von Wärmepumpen, Ladeinfrastruktur,
  industriellen Lasten.

Geplante Interaktivität:
- Diskussionsimpuls: „Welche neuen Lasten und Flexibilitäten entstehen durch
  Sektorkopplung bei unseren Industriekunden?"

### 5.2 Dezentralisierung und neue Marktakteure

Fokus:
- Trend zur Dezentralisierung: *Prosumer*, Bürgerenergiegemeinschaften,
  *Energy Sharing*, virtuelle Kraftwerke (*VPP*).
- *Peer-to-Peer*-Handel und lokale Energiemärkte: Konzepte und regulatorischer
  Rahmen (Kurzüberblick).
- Microgrids: Definition, Topologien, Inselbetrieb vs. Netzbetrieb.
- Einordnung: Welche neuen Geschäftsmodelle entstehen für Betreiber und
  welche Anforderungen stellen diese an den Microgrid Controller?

Geplante Interaktivität:
- Verständnisfragen.
- Diskussionsimpuls: „Welche unserer Kundensegmente könnten von *Energy Sharing*
  oder *VPP*-Konzepten profitieren?"

### 5.3 *Demand-Side-Management* und Flexibilität

Fokus:
- *Demand-Side-Management* (*DSM*): Lastverschiebung, Spitzenlastkappung (*Peak Shaving*),
  *Load Shedding*.
- Flexibilitätspotenziale in produzierenden Unternehmen: steuerbare Lasten,
  Prozesswärme, Druckluftsysteme.
- *Demand Response* in Energiemärkten: Erlöspotenziale, regulatorische Grundlagen.
- Aggregatoren: Rolle und Geschäftsmodell.

Geplante Interaktivität:
- Berechnungsaufgabe: Einsparung durch *Peak Shaving* abschätzen
  (Netzentgelt-Lastspitzenkomponente).
- Diskussionsimpuls: „Welche Flexibilitäten kann der Microgrid Controller bei einem
  typischen Industriekunden aktivieren?"

### 5.4 KI und Digitalisierung im Energiesystem

Fokus:
- Einsatzbereiche von KI im Energiesystem: Erzeugungsprognosen, Lastprognosen,
  Speicher- und Handelsoptimierung, vorausschauende Wartung.
- *Machine Learning* für Preisvorhersage und Betriebsoptimierung (konzeptuell).
- Digitale Zwillinge (*Digital Twin*) und smarte Netze (*Smart Grid*): Kurzüberblick.
- Relevanz für den Microgrid Controller: aktuelle und künftige KI-gestützte Funktionen.

Geplante Interaktivität:
- Diskussionsimpuls: „Welche KI-Funktion hätte für unsere Kunden den größten
  unmittelbaren Mehrwert? Begründung."
- Abschluss-Quiz Modul 5 (Multiple-Choice, Single-Choice).

---

## Modul 6: Planspiel und Abschluss

> **Block 6 – Tag 2, Nachmittag, nach der Kaffeepause (ca. 60 Minuten)**

Kurzbeschreibung:
- Anwendung des erworbenen Wissens in einer praxisnahen Fallanalyse oder einem
  Planspiel in Kleingruppen.
- Umfassendes Abschluss-Quiz zur Lernkontrolle.
- Kursabschluss mit Ausblick und Diskussion.

Bezug zu Lernzielen:
- Optimale Betriebsstrategie für einen Batteriespeicher in einem typischen
  Anwendungsszenario entwickeln und begründen können (Synthese / Bewertung).
- Mögliche künftige Einsatzbereiche des Microgrid Controllers auf Basis von
  Systemkenntnissen und Markttrends identifizieren und argumentativ vertreten können.

Geplante Aktivitäten:
- Gruppenarbeit: Fallanalyse oder Planspiel (Kleingruppen à ca. 3–5 Personen).
- Präsentation und Diskussion der Gruppenergebnisse im Plenum.
- Abschluss-Quiz (umfassend, alle Module).
- Abschlussdiskussion: offene Fragen, Ausblick, Feedback.

### 6.1 Fallanalyse / Planspiel: Betriebsstrategie Batteriespeicher

Fokus:
- Szenario A (Energiepark): Optimale Betriebsstrategie für einen Großbatteriespeicher
  in einem Energiepark (PV + Wind + Speicher) – Erlösoptimierung aus Spotmarkt und
  Regelenergie.
- Szenario B (produzierendes Unternehmen): Einsatz eines Batteriespeichers zur
  Eigenverbrauchsoptimierung, *Peak Shaving* und ggf. Regelenergievermarktung bei
  einem Industriekunden.

> VORSCHLAG: Der Kursleiter wählt vorab eines der beiden Szenarien (oder bietet
> beide parallel an, wenn die Gruppenstruktur es erlaubt). Zahlenwerte und
> Rahmenbedingungen sollten vor dem Kurs konkretisiert und ggf. mit realen
> Marktdaten unterlegt werden.

Aufgabenstellung (Platzhalter):
- Analysiere die gegebene Lastkurve und Marktsituation.
- Entwickle eine optimale Betriebsstrategie für den Batteriespeicher.
- Berechne den erwarteten wirtschaftlichen Vorteil (vereinfacht).
- Identifiziere die Rolle des Microgrid Controllers im Szenario.
- Präsentiere und begründe eure Strategie im Plenum (ca. 5 Minuten pro Gruppe).

Geplante Interaktivität:
- Bereitstellung von Musterdaten als Python-Code-Zelle oder Tabelle (Platzhalter:
  Lastkurve, Spotpreise, Speicherparameter).
- Optionale Visualisierung der Betriebsstrategie per Python-Plot.

### 6.2 Abschluss-Quiz

Fokus:
- Umfassendes Quiz über alle Kursmodule (ca. 15–25 Fragen).
- Typen: Multiple-Choice, Single-Choice, ggf. numerische Abfrage, Lückentext.
- Keine Benotung; rein zur individuellen Lernkontrolle.
- Kniffelige Fragen als Denkanstoß und Gesprächsanlass.

Geplante Interaktivität:
- LiaScript-natives Quiz mit automatischem Feedback.

> OFFENER PUNKT: Umfang und konkrete Fragen des Abschluss-Quiz werden von Conrad
> auf Basis der ausgearbeiteten Modulinhalte erstellt.

### 6.3 Kursabschluss und Ausblick

Fokus:
- Zusammenfassung der zentralen Lerninhalte (kurzer Überblick).
- Offene Diskussionsrunde: „Was nehmen wir mit? Welche Fragen bleiben offen?"
- Ausblick: Wie entwickelt sich das Energiesystem in den nächsten 5–10 Jahren?
  Welche Chancen und Risiken ergeben sich für Siemens und den Microgrid Controller?
- Hinweis auf Quellen und weiterführende Literatur (→ Abschnitt Quellen).

Geplante Interaktivität:
- Offene Reflexionsfrage als Abschluss (kein Quiz; Diskussion im Plenum).

---

## Quellen und weiterführende Literatur

### Wissenschaftliche Literatur und Lehrbücher

**Physikalische Grundlagen und Energietechnik:**
- *Allgemeine Empfehlung:* Einführungslehrbuch zur technischen Thermodynamik
  (zweiter Hauptsatz, Carnot-Wirkungsgrad, Exergie).
- *Allgemeine Empfehlung:* Lehrbuch zur Energietechnik / Energiewandlung
  (Stromerzeugung, Wirkungsgradketten, regenerative Energien).
- Quaschning, V.: *Regenerative Energiesysteme.* Hanser Verlag.
  (Standardwerk zu erneuerbaren Energien, Technik und Systemintegration;
  aktuelle Auflage vor Verwendung prüfen.)

**Elektrische Energieversorgung und Netztechnik:**
- *Allgemeine Empfehlung:* Standardwerk zur elektrischen Energieversorgung
  (Drehstromnetz, Systemführung, Netzstabilität).
- *Allgemeine Empfehlung:* Einschlägige Lehrmaterialien zur Systemführung und
  zum Engpassmanagement.

**Energiemärkte und Energiewirtschaft:**
- *Allgemeine Empfehlung:* Standardlehrbuch zur Energiewirtschaft
  (Marktdesign, Merit-Order, Preisbildung, Regulierung, Emissionshandel).
- *Allgemeine Empfehlung:* Einführung in das Energierecht und Regulierungsrecht
  (*Unbundling*, Netzentgelte, EnWG).

**Speichertechnologien:**
- *Allgemeine Empfehlung:* Überblicksartikel oder Lehrbuchkapitel zu stationären
  Energiespeichern (Pumpspeicher, Druckluftspeicher, Lithium-Ionen-Batterien,
  *Power-to-X*, Wasserstoff, Carnot-Batterien).
- *Allgemeine Empfehlung:* Aktuelle Studien zu Batteriespeicher-Marktpotenzialen
  (z. B. von Fraunhofer ISE, BNEF *Bloomberg New Energy Finance* oder
  IEA *International Energy Agency*).

**Wasserstoff:**
- *Allgemeine Empfehlung:* Aktuelle Übersichtsartikel oder Studien zur
  Wasserstoffwirtschaft (*Hydrogen Ladder*, Farbenlehre Wasserstoff, *Power-to-Gas*),
  z. B. von Fraunhofer-Institut oder Nationale Wasserstoffstrategie der Bundesregierung.

**Zukunftsthemen / Sektorkopplung / KI im Energiesystem:**
- *Allgemeine Empfehlung:* Aktuelle Studien zur Sektorkopplung und *All-Electric Society*
  (z. B. dena, Agora Energiewende, oder wissenschaftliche Artikel in
  *Energy Policy* oder *Applied Energy*).
- *Allgemeine Empfehlung:* Literatur zum Einsatz von KI und *Demand-Side-Management*
  im Energiesystem.

### Institutionelle Quellen und Datenportale

- **Bundesnetzagentur (BNetzA):** Netzregulierung, Redispatch, Bilanzkreismanagement,
  Monitoringberichte. https://www.bundesnetzagentur.de
- **Bundesministerium für Wirtschaft und Klimaschutz (BMWK):** Kraftwerksstrategie,
  EEG, Nationale Wasserstoffstrategie. https://www.bmwk.de
- **Agora Energiewende:** Studien zu Energiewende, Marktdesign, Sektorkopplung.
  https://www.agora-energiewende.de
- **Fraunhofer ISE:** Studien zu PV, Speichern, Energiesystemtransformation.
  https://www.ise.fraunhofer.de
- **IEA (International Energy Agency):** *World Energy Outlook*, Energie­markt­berichte.
  https://www.iea.org
- **ENTSO-E:** Daten und Berichte zum europäischen Übertragungsnetz, Systemführung.
  https://www.entsoe.eu
- **EPEX SPOT:** Europäischer Stromhandel (*Spot Market*, *Intraday*, *Day-Ahead*).
  https://www.epexspot.com
- **Europäische Kommission:** EU-Klimapolitik, *Fit for 55*, *European Green Deal*,
  EU-ETS. https://ec.europa.eu/clima
