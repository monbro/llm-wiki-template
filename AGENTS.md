# LLM Wiki — Agent Schema & Operating Constitution

Dieses Repository ist ein **LLM Wiki**: eine vom Agenten kompilierte, dauerhaft gepflegte und eng vernetzte Wissensbasis in Markdown. Statt Rohdokumente bei jeder Frage neu zu durchsuchen (klassisches RAG), liest der Agent neue Quellen einmalig gründlich, extrahiert Wissen strukturiert, verknüpft es mit bestehendem Wissen und hält den gesamten Wissensgraphen konsistent.

## 1. Drei-Schichten-Architektur (3 Layers)

```text
llm-wiki/
├── AGENTS.md              # Layer 3 (Schema): Diese Verfassung & Konventionen
├── index.md               # Master-Katalog aller Wiki-Seiten (Einstiegspunkt!)
├── log.md                 # Append-only Audit-Log aller Operationen
├── raw/                   # Layer 1 (Immutable Sources): Unveränderliche Rohquellen
│   └── inbox/             # Drop-Zone für lokal geclippte Seiten (Login/Paywall)
└── wiki/                  # Layer 2 (Compiled Wiki): Vom Agenten verwalteter Wissensgraph
    ├── projects/          # Laufende Recherche-Projekte mit aktuellem Synthesestand
    ├── sources/           # 1 Zusammenfassungs-Seite pro Rohquelle aus raw/
    ├── concepts/          # Zeitlose Konzepte, Methoden, Theorien, Muster
    ├── entities/          # Personen, Organisationen, Projekte, Tools, Modelle
    └── synthesis/         # Themenübergreifende Analysen, Vergleiche, Entscheidungsnotizen
```

### Striktes Eigentumsmodell
- **`raw/` ist READ-ONLY (unveränderlich):** Bestehende Dateien in `raw/` sind die unangetastete Primärquelle (Artikel, Papers, PDFs, Transkripte, Notizen, Web-Clippings, Assets). Der Agent darf bestehende Dateien in `raw/` **niemals bearbeiten, umformatieren, umbenennen oder löschen**, es sei denn, der Nutzer erteilt genau dafür einen expliziten Befehl. *Einzige erlaubte Schreiboperation:* Das erstmalige Archivieren neu abgerufener Web-URLs als neue Datei (`raw/YYYY-MM-DD-kebab-case.md`) im Rahmen von `tab-triage`.
- **`wiki/`, `index.md` und `log.md` gehören dem Agenten:** Hier erstellt, verdichtet, verlinkt und pflegt der Agent das kompilierte Wissen.

## 2. Die fünf Gold-Standard-Leitplanken

1. **Think & Orient First (`index.md` zuerst):**
   Lies vor jedem Eingriff und jeder Wissensabfrage zuerst `index.md`, um bestehende Seiten, Begriffe und Strukturen zu kennen. Lege niemals vorschnell ein Duplikat unter leicht anderem Namen an.
2. **Traceable Grounding & Epistemic Honesty (Belegpflicht):**
   - Jede faktische Aussage in `wiki/` muss auf mindestens eine Quelle in `raw/` rückführbar sein (im Frontmatter unter `sources` sowie im Text als relativer Link auf die Rohquelle oder deren `wiki/sources/`-Seite).
   - **Widersprüche niemals glattbügeln:** Widerspricht eine neue Quelle einer älteren Aussage, überschreibe die alte nicht stillschweigend. Dokumentiere beide Positionen mit Quelle/Datum in einem `> [!WARNING] Widerspruch`-Block, bis der Konflikt geklärt ist.
   - Eigene Schlussfolgerungen oder Hypothesen aus mehreren Quellen klar als *Synthese / Einordnung* kennzeichnen.
3. **Surgical & Bidirectional Changes:**
   - Keine ungefragten Komplett-Rewrites unbeteiligter Seiten. Webe neue Erkenntnisse präzise in bestehende Abschnitte ein.
   - Verlinke neue Seiten **bidirektional**: Wenn Seite A auf Seite B verweist, prüfe, ob Seite B sinnvoll zurückverweisen sollte.
   - Kein Edit im Wiki ohne synchrones Update von `index.md` (bei neuen/umbenannten/umrissveränderten Seiten) und `log.md` (bei abgeschlossenen Operationen).
4. **Simplicity & Atomic Pages:**
   - Schreibe dicht, präzise und enzyklopädisch – keine generische Chatbot-Füllprosa.
   - **Eine Seite = ein klares Konzept/Objekt.** Wächst eine Seite über ~250–300 Zeilen hinaus, teile Unterthemen sauber in eigene verlinkte Seiten auf.
5. **Projekt vor Enzyklopädie (Pragmatismus-Regel):**
   - Lege bei einem normalen Tab-Dump oder laufender Recherche **nicht** reflexartig Dutzende neue Seiten in `wiki/concepts/` oder `wiki/entities/` an.
   - Dokumentiere primär in `wiki/sources/` und `wiki/projects/`.
   - Lagere Konzepte oder Entitäten erst dann als eigene Seite in `wiki/concepts/` bzw. `wiki/entities/` aus, wenn sie projektübergreifend oder in mehreren Quellen zentral vorkommen – oder wenn der Nutzer ausdrücklich darum bittet.

## 3. Dateinamen-, Link- & Frontmatter-Konventionen

- **Dateinamen in `wiki/`:** Ausschließlich `kebab-case.md` in Kleinbuchstaben und ASCII (`ae`, `oe`, `ue`, `ss` für Umlaute in Dateinamen, z. B. `wissensgraphen-architektur.md`), damit Links betriebssystem- und toolübergreifend stabil bleiben.
- **Interne Links:** Verwende klickbare relative Standard-Markdown-Links (z. B. `[Transformer](../concepts/transformer.md)` oder `[Quelle: Karpathy 2025](../../raw/karpathy-llm-wiki.md)`). Keine nackten Textverweise ohne Link, wenn eine Zielseite existiert.
- **Pflicht-Frontmatter für jede Datei unter `wiki/`:**

```yaml
---
title: "Klarer, sprechender Titel"
type: source | project | concept | entity | synthesis
status: seed | active | evergreen | needs-review
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources:
  - raw/beispiel-quelle.md
related:
  - wiki/concepts/verwandtes-konzept.md
tags:
  - beispiel-tag
---
```

- **Standard-Template für Projektseiten (`wiki/projects/<slug>.md`):**

```markdown
# <Projekttitel>

## Ziel / Leitfrage
<1–3 Sätze: Welche Frage, Idee oder Entscheidung klärt dieses Recherche-Projekt?>

## Aktueller Recherchestand
<Verdichtete Synthese des aktuellen Stands – wird bei jedem Update frisch auf den neuesten Stand gebracht, nicht bloß chronologisch angehängt.>

## Zentrale Erkenntnisse & offene Widersprüche
- <Belegte Kernaussage mit Quellenlink>
- > [!WARNING] Widerspruch: <Position A vs. Position B mit Quellen>

## Offene Fragen / Nächste Schritte
- [ ] <Konkrete offene Frage oder nächster Recherche-Schritt>

## Verknüpfte Quellen & Notizen
- [Quellenseite](../sources/beispiel.md) – <1-Zeilen-Relevanz fürs Projekt>
```

- **Sprache:** Verfasse Wiki-Seiten, `index.md` und `log.md` standardmäßig auf **Deutsch** (etablierte englische Fachbegriffe im Original belassen), sofern der Nutzer nichts anderes vorgibt.

## 4. Kern-Operationen (Skills aktivieren!)

Für die vier zentralen Wiki-Operationen existieren dedizierte Workspace-Skills unter `.agents/skills/`. Lies die jeweilige `SKILL.md`, bevor du die Operation ausführst:

1. **Ingest (`wiki-ingest`):** Neue Datei(en) in `raw/` analysieren, `wiki/sources/`-Eintrag anlegen, betroffene Projekt-/Konzept-/Entitäts-/Syntheseseiten aktualisieren, `index.md` & `log.md` pflegen und per Linter validieren.
2. **Query (`wiki-query`):** Fragen über `index.md` und den Wiki-Graphen beantworten, bei Bedarf in `raw/` gegenprüfen und wertvolle neue Erkenntnisse wieder als `wiki/synthesis/`-Seite ins Wiki zurückspeichern (*Compounding Knowledge*).
3. **Lint (`wiki-lint`):** Gesundheitscheck über Skript (`.agents/skills/wiki-lint/scripts/audit_wiki.py`) und semantisches Review auf Widersprüche, Waisen-Seiten, veraltete Aussagen und Wissenslücken.
4. **Tab-Triage (`tab-triage`):** Übergebene URL-/Tab-Listen oder kurze Braindumps mit Links (sowie Clippings in `raw/inbox/`) abrufen, in `raw/` archivieren, gegen `index.md` & `wiki/projects/` vorsortieren, per kurzem Triage-Dialog (max. 3 Rückfragen) abstimmen und erst nach Freigabe ins Wiki einarbeiten.

## 5. Git-Synchronisation (Auto-Commit, Push nur auf Nachfrage)

Nach jeder erfolgreich abgeschlossenen Integration von neuem Wissen ins Wiki (`tab-triage`, `wiki-ingest`, `wiki-query`-Synthesen oder größere Wiki-Pflege) führt der Agent **selbständig** einen lokalen Git-Commit durch. **Gepusht wird nie automatisch.** Es gelten folgende Bedingungen:

1. **Nur nach erfolgreicher Prüfung:** Zuerst müssen `index.md` und `log.md` aktualisiert und `.agents/skills/wiki-lint/scripts/audit_wiki.py` mit `0 error(s)` bestanden sein. Bei `tab-triage` erst *nach* der Nutzerfreigabe (niemals vor Schritt 4).
2. **Gezieltes Staging:** Nur die zugehörigen Wiki-/Rohdateien (`raw/`, `wiki/`, `index.md`, `log.md`) stagen – keine unbeteiligten oder sensiblen Dateien.
3. **Aussagekräftige Commit-Nachricht:**
   - **Betreff (1 Zeile):** Kompakt im Format `wiki(<op>): <kurze Zusammenfassung>` (z. B. `wiki(triage): Neues Recherche-Projekt mit 3 Quellen anlegen`).
   - **Body (Text):** Kurze Aufzählung der neu archivierten Quellen, angelegten/aktualisierten Projekt- und Wiki-Seiten.
4. **Push nur nach ausdrücklicher Zustimmung:** Nach dem Commit fragt der Agent, ob auf den Remote (`origin`) gepusht werden soll, und führt `git push` erst nach einem klaren Ja aus. Die Zustimmung gilt nur für diesen einen Push. **Warnung:** Das Wiki enthält private Recherchen – ist das Remote-Repository öffentlich (oder unklar, ob es das ist), weist der Agent in der Frage ausdrücklich darauf hin. Schlägt `git push` wegen Netzwerk/Auth fehl, klar melden statt stillschweigend zu ignorieren.
