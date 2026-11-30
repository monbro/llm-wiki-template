---
name: wiki-query
description: >-
  Answers questions, compares concepts, and synthesizes insights by navigating the
  compiled LLM Wiki graph first, verifying details in raw/ when needed, and filing
  high-value syntheses back into wiki/synthesis/. Use when the user asks domain
  questions against the wiki, requests comparisons, gap analyses, or briefings.
---

# Wiki Query & Compounding Synthesis Workflow

Beantworte Fragen **primär über den kompilierten Wissensgraphen** statt durch blindes Volltext-Durchsuchen von `raw/`. Nutze `raw/` gezielt zur Tiefenverifikation.

## Ablauf (Schritt für Schritt)

### 1. Index-First-Routing
1. Lies zuerst `index.md`, um alle relevanten Einstiegsseiten (`concepts/`, `entities/`, `synthesis/`, `sources/`) zu identifizieren.
2. Falls `index.md` keinen offensichtlichen Treffer zeigt, nutze gezielte Stichwortsuche in `wiki/` als Fallback.

### 2. Graph-Traversierung & Rohquellen-Check
1. Lies die identifizierten Wiki-Seiten und folge relevanten internen Links (`related` + Inline-Links) 1–2 Ebenen tief.
2. **Gezielter Drilldown in `raw/`:** Wenn der Nutzer exakte Zitate, Zahlen, feine Nuancen oder Randdetails anfragt, öffne die in `sources:` referenzierten Dateien unter `raw/` zur Gegenprüfung.

### 3. Fundierte Antwort formulieren
- Beantworte die Frage präzise und strukturiert mit klickbaren Links auf die verwendeten `wiki/`-Seiten und `raw/`-Quellen.
- Benenne **offene Widersprüche** (`needs-review`) oder **Wissenslücken** (was im Wiki noch *nicht* durch Quellen abgedeckt ist) transparent, statt mit ungekennzeichnetem Weltwissen Lücken zu überdecken. Wenn du ergänzend allgemeines Modellwissen heranziehst, trenne es strikt von belegtem Wiki-Wissen.

### 4. Compounding Loop (Wissen zurückspeichern)
Wertvolle Erkenntnisse dürfen nicht im Chat-Verlauf verloren gehen:
- **Auf expliziten Wunsch** (oder wenn die Anfrage nach einem Vergleich, Deep-Dive, Architektur-Entscheid oder Dossier verlangt): Speichere die ausgearbeitete Synthese direkt als permanente Seite unter `wiki/synthesis/<slug>.md` (inkl. Frontmatter, Links auf Konzepte & `raw/`-Quellen), trage sie in `index.md` ein, protokolliere `## [YYYY-MM-DD] QUERY-SYNTHESIS | <Titel>` in `log.md` und führe `python3 .agents/skills/wiki-lint/scripts/audit_wiki.py` aus.
- **Bei normalen Fragen mit hoher Erkenntnistiefe:** Biete am Ende deiner Antwort in einem kurzen Satz an, die Synthese als neue Seite unter `wiki/synthesis/<slug>.md` im Wiki zu verankern.
