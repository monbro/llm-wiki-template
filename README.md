# LLM Wiki Template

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
