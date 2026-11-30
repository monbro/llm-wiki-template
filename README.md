# LLM Wiki Template

**English** · [Deutsch](#deutsch)

A template for your personal Markdown knowledge base, maintained for you by an AI agent, for example in VS Code.

You provide links, articles and notes. The agent reads them, summarizes them, links them to what you already know and cites the source. Your knowledge grows instead of disappearing into open tabs and old chats.

> **Origin:** This template builds on Andrej Karpathy's idea file [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). See [what is the same and what differs](#origin-and-differences).

> **Note:** The agent instructions are written in German, and the agent writes wiki pages in German by default. For English, tell it so or change the language rule in [AGENTS.md](AGENTS.md).

## Quick start

1. Click **Use this template** on GitHub and create a **private** repository.
2. Clone it and open the folder in VS Code.
3. Start an AI agent with file access (e.g. GitHub Copilot in agent mode, Codex or Claude Code).
4. Just ask, in plain language.

The agent's rules are in [AGENTS.md](AGENTS.md). If your agent does not read this file automatically, start with: "Read AGENTS.md and follow it."

The helper scripts need Python 3.9 or newer.

## Examples

**Work through open tabs**
> Here are 5 links about home servers. Sort them in: https://…

The agent archives the pages, proposes where they belong and waits for your approval before changing the wiki.

**Add your own documents**
> I put a transcript into `raw/`. Process it.

**Ask questions**
> What do we know about backup strategies so far? Where do the sources disagree?

**Keep a comparison**
> Compare the three tools and save that as a synthesis.

**Clean up**
> Check the wiki for broken links and contradictions.

Save pages behind a login or paywall yourself (e.g. with a web clipper) to `raw/inbox/`.

## Structure

| Path | Content |
|---|---|
| `raw/` | Original sources, never modified |
| `wiki/` | Pages maintained by the agent: projects, sources, concepts, entities, syntheses |
| `index.md` | Table of contents, your starting point |
| `log.md` | Change log |
| `.agents/skills/` | Workflows for tab triage, ingest, queries and checks |

Check the structure yourself:

```bash
python3 .agents/skills/wiki-lint/scripts/audit_wiki.py
```

## Origin and differences

The idea comes from Andrej Karpathy: [llm-wiki.md](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) (April 2026). It describes the pattern and deliberately leaves the implementation open. This template is one independent implementation of it, not an official one.

### Same as the original idea

- Instead of searching raw documents anew for every question (RAG), the agent builds a persistent, interlinked Markdown wiki that grows over time.
- Three layers: immutable raw sources, a wiki maintained by the agent, and a schema file with the rules.
- Three core operations: ingest, query and lint.
- `index.md` as the catalog and `log.md` as a chronological, append-only log.
- Good answers can be saved back into the wiki; contradictions are flagged.
- You choose sources and ask questions, the agent does the bookkeeping. Everything is plain files in Git.

### Different in this template

| Topic | Original idea | This template |
|---|---|---|
| Level of detail | Abstract idea, to be worked out with your agent | Ready-made rules in `AGENTS.md`, four skills, two Python scripts |
| Organization | Entity, concept, summary and synthesis pages | Adds research projects as the main entry point; concept and entity pages only when they are needed |
| Reach of one source | May touch 10–15 pages | Primarily source and project pages |
| Collecting sources | You curate them, e.g. with a web clipper | Additionally tab triage: paste links, the agent archives them as new files in `raw/` |
| Your involvement | Your choice, from closely supervised to batch | Tab triage always stops for your approval before changing the wiki |
| Evidence | Answers with citations | Every factual claim in the wiki must trace back to `raw/`; fixed frontmatter |
| Lint | Health check by the LLM | Script for structural checks plus review by the LLM |
| Git | Version history comes for free | The agent commits on its own, pushes only with your approval |
| Editor and language | Obsidian on the side; no language set | Aimed at agents in e.g. VS Code; German by default |

**Not included:** a search engine such as qmd, image downloading, slide decks (Marp), charts or Dataview queries. You can add them yourself.

## Privacy

- **Keep your wiki private.** It quickly collects personal information, and Git remembers deleted content too.
- The agent commits locally on its own, but only pushes with your approval.
- Whatever the agent reads is sent to the language model provider. Check this before adding sensitive data.

## License

[MIT](LICENSE): free for private and commercial use.

---

# Deutsch

Eine Vorlage für deine persönliche Wissensbasis in Markdown, die ein KI-Agent für dich pflegt, zum Beispiel in VS Code.

Du lieferst Links, Artikel und Notizen. Der Agent liest sie, fasst sie zusammen, verlinkt sie mit vorhandenem Wissen und belegt Aussagen mit der Quelle. So wächst dein Wissen, statt in offenen Tabs und alten Chats zu verschwinden.

> **Ursprung:** Diese Vorlage baut auf Andrej Karpathys Ideen-Datei [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) auf. Siehe [was identisch ist und was abweicht](#ursprung-und-unterschiede).

## Schnellstart

1. Oben auf GitHub **Use this template** wählen und ein **privates** Repository anlegen.
2. Das Repository klonen und den Ordner in VS Code öffnen.
3. Einen KI-Agenten mit Dateizugriff starten (z. B. GitHub Copilot im Agent-Modus, Codex oder Claude Code).
4. Loslegen, in normaler Sprache.

Die Regeln für den Agenten stehen in [AGENTS.md](AGENTS.md). Liest dein Agent diese Datei nicht automatisch, sag ihm zu Beginn: „Lies AGENTS.md und halte dich daran.“

Für die Hilfsskripte brauchst du Python 3.9 oder neuer.

## Beispiele

**Offene Tabs abarbeiten**
> Hier sind 5 Links zum Thema Heimserver. Sortiere sie ein: https://…

Der Agent archiviert die Seiten, schlägt eine Zuordnung vor und wartet auf dein Okay, bevor er das Wiki ändert.

**Eigene Dokumente einarbeiten**
> Ich habe ein Transkript nach `raw/` gelegt. Verarbeite es.

**Fragen stellen**
> Was wissen wir bisher über Backup-Strategien? Wo widersprechen sich die Quellen?

**Vergleich festhalten**
> Vergleiche die drei Tools und speichere das als Synthese.

**Aufräumen**
> Prüfe das Wiki auf kaputte Links und Widersprüche.

Seiten hinter Login oder Paywall speicherst du selbst (z. B. mit einem Web Clipper) nach `raw/inbox/`.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `raw/` | Originalquellen, werden nicht verändert |
| `wiki/` | Vom Agenten gepflegte Seiten: Projekte, Quellen, Konzepte, Entitäten, Synthesen |
| `index.md` | Inhaltsverzeichnis, dein Einstieg |
| `log.md` | Protokoll der Änderungen |
| `.agents/skills/` | Abläufe für Tab-Triage, Ingest, Fragen und Prüfung |

Struktur selbst prüfen:

```bash
python3 .agents/skills/wiki-lint/scripts/audit_wiki.py
```

## Ursprung und Unterschiede

Die Idee stammt von Andrej Karpathy: [llm-wiki.md](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) (April 2026). Sie beschreibt das Muster und lässt die Umsetzung bewusst offen. Diese Vorlage ist eine eigenständige Umsetzung davon, keine offizielle.

### Identisch mit der Ursprungsidee

- Statt Rohdokumente bei jeder Frage neu zu durchsuchen (RAG), baut der Agent ein dauerhaftes, vernetztes Markdown-Wiki auf, das mit der Zeit wächst.
- Drei Schichten: unveränderliche Rohquellen, ein vom Agenten gepflegtes Wiki und eine Schema-Datei mit den Regeln.
- Drei Kernoperationen: Ingest, Query und Lint.
- `index.md` als Katalog und `log.md` als chronologisches Append-only-Protokoll.
- Gute Antworten können ins Wiki zurückfließen; Widersprüche werden markiert.
- Du wählst Quellen aus und stellst Fragen, der Agent übernimmt die Pflegearbeit. Alles sind einfache Dateien in Git.

### Anders in dieser Vorlage

| Thema | Ursprungsidee | Diese Vorlage |
|---|---|---|
| Konkretheit | Abstrakte Idee, die du mit deinem Agenten ausarbeitest | Fertige Regeln in `AGENTS.md`, vier Skills, zwei Python-Skripte |
| Gliederung | Entitäts-, Konzept-, Zusammenfassungs- und Syntheseseiten | Zusätzlich Recherche-Projekte als Haupteinstieg; Konzept- und Entitätsseiten erst bei Bedarf |
| Reichweite einer Quelle | Kann 10–15 Seiten berühren | Primär Quellen- und Projektseiten |
| Quellen sammeln | Du stellst sie zusammen, z. B. mit einem Web Clipper | Zusätzlich Tab-Triage: Links einfügen, der Agent archiviert sie als neue Dateien in `raw/` |
| Deine Beteiligung | Frei wählbar, von eng begleitet bis Batch | Die Tab-Triage stoppt immer für deine Freigabe, bevor sie das Wiki ändert |
| Belege | Antworten mit Quellenangaben | Jede faktische Aussage im Wiki muss auf `raw/` rückführbar sein; festes Frontmatter |
| Lint | Gesundheitscheck durch das LLM | Skript für die Strukturprüfung plus Review durch das LLM |
| Git | Versionsgeschichte gibt es gratis dazu | Der Agent committet selbständig, pusht nur nach deiner Zustimmung |
| Editor und Sprache | Obsidian nebenher; keine Sprache vorgegeben | Auf Agenten z. B. in VS Code ausgerichtet; standardmäßig Deutsch |

**Nicht enthalten:** eine Suchmaschine wie qmd, Bild-Download, Foliensätze (Marp), Diagramme oder Dataview-Abfragen. Das kannst du selbst ergänzen.

## Datenschutz

- **Halte dein Wiki privat.** Es sammelt schnell Persönliches, und Git merkt sich auch gelöschte Inhalte.
- Der Agent committet lokal selbständig, pusht aber nur nach deiner Zustimmung.
- Was der Agent liest, geht an den Anbieter des Sprachmodells. Prüfe das, bevor du sensible Daten ablegst.

## Lizenz

[MIT](LICENSE): frei nutzbar, privat und kommerziell.
