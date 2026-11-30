---
name: wiki-lint
description: >-
  Runs structural and semantic health checks on the LLM Wiki to detect broken links,
  orphan pages, missing frontmatter, index drift, contradictions, duplicate concepts,
  and knowledge gaps. Use when the user asks to lint, audit, clean up, verify, or
  check the health of the wiki (e.g., "lint", "Wiki prüfen", "Health Check").
---

# Wiki Lint & Health-Check Workflow

Hält das Wiki langfristig frei von Entropie, toten Verweisen und unentdeckten Widersprüchen.

## Ablauf (Schritt für Schritt)

### Phase 1: Deterministischer Struktur-Audit (Skript)
Führe zuerst das Prüfskript aus:

```bash
python3 .agents/skills/wiki-lint/scripts/audit_wiki.py
```

Das Skript prüft automatisch:
1. Pflicht-Frontmatter (`title`, `type`, `status`, `created`, `updated`, `sources`, `related`) und gültige Feldwerte.
2. Kaputte relative Markdown-Links (`[...](...)`) innerhalb von `wiki/` und `index.md`.
3. Nicht existierende Pfade unter `sources:` oder `related:` im Frontmatter.
4. Nicht in `index.md` gelistete Seiten unter `wiki/`.
5. **Waisen-Seiten (Orphans):** Seiten unter `wiki/`, auf die keine andere `wiki/`-Seite verlinkt.
6. **Nicht eingespeiste Rohquellen:** Dateien in `raw/`, die noch in keiner `wiki/`-Seite unter `sources:` referenziert werden.
7. **Überlange Seiten:** Seiten mit mehr als 300 Zeilen (Kandidaten für eine Aufteilung).

### Phase 2: Semantisches Tiefen-Review (LLM)
Lies `index.md`, `log.md` und stichprobenartig bzw. vollständig die Seiten in `wiki/` (insb. Seiten mit `status: needs-review` oder thematisch überlappende Seiten) und prüfe auf:
1. **Unmarkierte Widersprüche:** Konflikte zwischen Zahlen, Definitionen oder Empfehlungen über verschiedene Seiten hinweg.
2. **Begriffs-Duplikate / Synonyme:** Zwei Seiten, die dasselbe Konzept unter verschiedenem Namen behandeln und zusammengeführt werden sollten.
3. **Veraltete Aussagen (Stale Claims):** Ältere Seiten, die neuere bereits eingespeiste Quellen in `raw/` noch nicht berücksichtigen.
4. **Fehlende Querverbindungen:** Naheliegende Beziehungen zwischen Konzepten/Entitäten, die noch nicht verlinkt sind.
5. **Hochwertige Wissenslücken:** Wichtige erwähnte Konzepte ohne eigene Seite oder Fragen, für die gezielt neue Quellen in `raw/` gesucht werden sollten.

### Phase 3: Behebung & Protokollierung
- **Sichere Strukturfehler** (fehlende `index.md`-Einträge, offensichtliche Tippfehler in relativen Pfaden, fehlende Rücklinks) direkt chirurgisch beheben und `audit_wiki.py` erneut laufen lassen, bis der Struktur-Check sauber ist.
- **Inhaltliche Eingriffe** (Zusammenführen zweier Seiten, Auflösen inhaltlicher Widersprüche) strukturiert berichten und bei Mehrdeutigkeit mit dem Nutzer abstimmen.
- Hänge abschließend einen Prüfbericht an `log.md` an:
  ```markdown
  ## [YYYY-MM-DD] LINT | Wiki Health Check
  - **Struktur-Status:** <Ergebnis von audit_wiki.py>
  - **Behoben:** <Liste behobener Punkte>
  - **Offene Hinweise / Wissenslücken:** <Kurze Liste für den Nutzer>
  ```
