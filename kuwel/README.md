# KUWEL – Kurswerkstatt mit Emacs und LLM

Dieses Repository enthält eine Experimentierrumgebung für ein **Multi-Agenten-System** zur Entwicklung didaktisch hochwertiger, wissenschaftlich fundierter Lernmaterialien (z. B. in LiaScript). Die Arbeit erfolgt **buffer-orientiert in Emacs** und wird durch ein oder mehrere Large Language Models (LLM) unterstützt, die über LiteLLM bzw. HTTP-Endpunkte (z.B. gpt.fh-muenster.de) angebunden sind.

## Idee

Statt einen »Allzweck-Chat« zu nutzen, wird der Entwicklungsprozess in **vier Phasen** mit jeweils spezialisierten Rollen aufgeteilt:

1. **Analyse-Agent – Ana**  
   Erfragt und strukturiert:
   - Thema und Kontext
   - Zielgruppe und Vorkenntnisse
   - didaktische Lernziele
   - didaktische Mittel und Lernaktivitäten
   - zeitlichen Umfang und Rahmenbedingungen
   - relevante wissenschaftliche und institutionelle Quellen  
   Ergebnis ist ein strukturierter Analyse-Buffer, der als Grundlage für die weitere Planung dient.

2. **Outline-Agent – Olga**  
   Entwickelt auf Basis der Analyse eine **Kursgliederung** mit Modulen/Kapiteln, Untereinheiten und Zuordnung der Lernziele.

3. **Content-Agent – Conrad**  
   Erstellt schrittweise didaktisch aufbereitete Inhalte (z.B. in LiaScript-Syntax), inklusive Beispielen und interaktiven Elementen.

4. **Review-Agent – Regina**  
   Prüft Konsistenz, fachliche Qualität, didaktische Angemessenheit und formale Aspekte, macht auf Schwächen aufmerksam und unterstützt bei Korrekturen.

Die Agenten sind als **Textrollen** definiert (Markdown-Dateien) und arbeiten auf **Emacs-Buffern**, die später vom Nutzer geprüft, angepasst und versioniert werden.

## Emacs-Integration

Die Emacs-Seite ist bewusst einfach gehalten:

- Die Agenten werden über **Befehle** (z.B. `kuwel-agent-analyst`) aufgerufen.
- Emacs:
  - liest die passende Agent-Definition (z.B. `agent-analysis.md`),
  - nimmt den Inhalt des aktuellen Buffers sowie eine kurze Instruktion aus dem Minibuffer,
  - sendet alles an das konfigurierte LLM (über LiteLLM/HTTP),
  - ersetzt den Buffer-Inhalt durch den **vollständig aktualisierten Vorschlag** des Agenten.
- Speichern, Versionierung und manuelle Nachbearbeitung erfolgen wie gewohnt über Emacs und Git.

## Ziel des Projekts

Dieses Repository dient als Grundlage, um:

- einen reproduzierbaren, **phasenorientierten Workflow** für Kursentwicklung zu erproben,
- Rollen und Prompts für spezialisierte Agenten zentral zu verwalten,
- Emacs als offene, skriptbare Oberfläche mit LLM-Unterstützung zu nutzen,
- die entstehenden Materialien (z.B. LiaScript-Kurse) systematisch in Git zu versionieren.

Die Struktur und Rollen können an verschiedene Fachgebiete, Institutionen und LLM-Backends angepasst werden.
