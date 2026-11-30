# LLM Wiki Template

**English** · [Deutsch](#deutsch)

A template for your personal Markdown knowledge base, maintained for you by an AI agent, for example in VS Code.

You provide links, articles and notes. The agent reads them, summarizes them, links them to what you already know and cites the source. Your knowledge grows instead of disappearing into open tabs and old chats.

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

## Datenschutz

- **Halte dein Wiki privat.** Es sammelt schnell Persönliches, und Git merkt sich auch gelöschte Inhalte.
- Der Agent committet lokal selbständig, pusht aber nur nach deiner Zustimmung.
- Was der Agent liest, geht an den Anbieter des Sprachmodells. Prüfe das, bevor du sensible Daten ablegst.

## Lizenz

[MIT](LICENSE): frei nutzbar, privat und kommerziell.
