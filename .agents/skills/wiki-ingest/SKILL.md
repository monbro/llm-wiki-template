---
name: wiki-ingest
description: >-
  Compiles and integrates new raw source documents from raw/ into the interlinked
  LLM Wiki. Use this skill whenever the user adds files to raw/, asks to ingest,
  import, process, or summarize a new source/article/paper/note into the wiki
  (e.g., "ingest", "Quelle einspeisen", "verarbeite raw/...").
---

# Wiki Ingest Workflow

Eine einzelne Rohquelle berührt typischerweise mehrere Knoten im Wissensgraphen (1 Quellenseite + relevante Konzept-, Entitäts- und Syntheseseiten). Ziel ist **Integration statt Isolation**.

## Ablauf (Schritt für Schritt)

### 1. Orientierung im bestehenden Graphen
1. Lies `index.md` vollständig, um alle existierenden Seiten, Kategorien und Namenskonventionen zu überblicken.
2. Prüfe bei mehreren neuen Dateien in `raw/` (z. B. >3 Quellen auf einmal): Frage kurz nach, ob einzeln mit Zwischenfazit (Goldstandard für maximale Tiefe) oder im Batch verarbeitet werden soll, falls der Nutzer das nicht bereits festgelegt hat.

### 2. Rohquelle gründlich lesen & extrahieren
1. Lies die Zieldatei in `raw/` vollständig (verändere sie **niemals**).
2. Extrahiere mental oder in einer kurzen Planungsskizze:
   - **Bibliografie / Kontext:** Autor, Datum, Typ, Hauptthese.
   - **Kernaussagen & harte Fakten:** Zahlen, Definitionen, Mechanismen, Argumente.
   - **Knoten-Kandidaten:** Zu welchem aktiven Projekt unter `wiki/projects/` passt die Quelle? Welche bestehenden Seiten in `wiki/concepts/`, `wiki/entities/` oder `wiki/synthesis/` werden ergänzt?
   - **Konflikte:** Widerspricht etwas bestehenden Wiki-Aussagen? Lies dafür die betroffenen bestehenden Wiki-Seiten gegen.

### 3. Quellenseite erstellen (`wiki/sources/<slug>.md`)
Lege eine strukturierte Zusammenfassung der Quelle an (oder aktualisiere sie, falls genau diese Quelle erneut geprüft wird):
- Vollständiges YAML-Frontmatter (`type: source`, `sources: [raw/<datei>]`).
- **TL;DR (2–4 Sätze):** Warum ist diese Quelle relevant?
- **Zentrale Erkenntnisse & Belege:** Prägnante Bulletpoints mit Verweisen auf konkrete Abschnitte/Seiten der Rohdatei.
- **Verknüpfte Projekte, Konzepte & Entitäten:** Direkte relative Markdown-Links auf alle berührten Seiten im Wiki.

### 4. Wissensgraph aktualisieren (`projects/`, `concepts/`, `entities/`, `synthesis/`)
1. **Pragmatismus-Regel („Projekt vor Enzyklopädie“):** Dokumentiere primär in `wiki/sources/` und `wiki/projects/`. Lagere Konzepte oder Entitäten erst dann als eigene Seite unter `wiki/concepts/` oder `wiki/entities/` aus, wenn sie projektübergreifend bzw. in mehreren Quellen zentral vorkommen oder der Nutzer es ausdrücklich wünscht.
2. **Bestehende Seiten anreichern:** Ergänze neue Fakten, Perspektiven oder Beispiele chirurgisch am passenden Ort. Bei Projektseiten immer auch den Abschnitt **„Aktueller Recherchestand“** frisch verdichten. Aktualisiere `updated:` und ergänze die neue Rohquelle unter `sources:` im Frontmatter.
3. **Widersprüche sichtbar machen:** Bei Konflikten mit älteren Quellen nutze einen `> [!WARNING] Widerspruch`-Callout mit beiden Quellenbelegen und setze ggf. `status: needs-review`.
4. **Bidirektionale Vernetzung:** Stelle sicher, dass neue Seiten sowohl ausgehende Links besitzen als auch von mindestens einer bestehenden Projekt-, Konzept-, Entitäts- oder Quellenseite verlinkt werden (keine Waisen-Seiten!).

### 5. Katalog, Audit-Log & Validierung
1. **`index.md` aktualisieren:** Jede neu erstellte Seite in der passenden Sektion mit einer präzisen 1-Zeilen-Zusammenfassung eintragen; bestehende Beschreibungen anpassen, falls sich der Fokus erweitert hat.
2. **`log.md` fortschreiben (Append-only am Dateiende):**
   ```markdown
   ## [YYYY-MM-DD] INGEST | <Kurztitel der Quelle>
   - **Quelle:** `raw/<dateiname>`
   - **Neu angelegt:** `wiki/sources/...`, `wiki/concepts/...`
   - **Aktualisiert:** `wiki/concepts/...`, `wiki/entities/...`
   - **Notizen / Konflikte:** <Kurzer Hinweis auf besondere Erkenntnisse oder offene Widersprüche>
   ```
3. **Pflicht-Validierung ausführen:**
   Starte `python3 .agents/skills/wiki-lint/scripts/audit_wiki.py` und behebe gemeldete kaputte Links, fehlende Frontmatter-Felder oder nicht indizierte Seiten sofort vor Abschluss deiner Antwort.
