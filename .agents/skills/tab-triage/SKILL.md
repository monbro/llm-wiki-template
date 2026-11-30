---
name: tab-triage
description: >-
  Triages browser tab dumps, URL lists, or short research braindumps with links
  into raw/ archives and active wiki/projects/ pages using a mandatory human
  confirmation stop before editing wiki/. Use whenever the user pastes one or
  more URLs/links, shares a Brave tab session, or asks to process raw/inbox/
  clippings into research projects.
---

# Tab-Triage Workflow (Browser-Tabs → Recherche-Projekte)

Pragmatischer 4-Schritte-Workflow für tägliche Link-Listen und Braindumps mit festem Rückfrage-Loop vor jedem Schreibzugriff auf `wiki/`.

## Fester Ablauf

### Schritt 1: Abrufen & Archivieren (`raw/`)
1. Prüfe zusätzlich `raw/inbox/`, falls der Nutzer dort bereits lokal geclippte Dateien abgelegt hat.
2. Rufe für jede übergebene URL den Inhalt ab:
   - **Standardweg:** Führe das Hilfsskript aus (benötigt Netzwerkzugriff außerhalb der Sandbox):
     ```bash
     python3 .agents/skills/tab-triage/scripts/fetch_url.py "<URL>" --out-dir raw
     ```
   - **JS-gerenderte öffentliche Seiten:** Meldet das Skript `JS_REQUIRED` (leere SPA-Shell), delegiere das Auslesen der öffentlichen Seite an den `browser`-Subagenten und speichere den extrahierten Inhalt selbst sauber als `raw/YYYY-MM-DD-kebab-case.md` (mit YAML-Kopf: `source_url`, `fetched_at`, `title`, `immutable: true`).
3. **Striktes Halluzinations- & Bypass-Verbot:**
   - Ist eine Seite durch Login, Paywall, Bot-Schutz oder CAPTCHA blockiert (`BLOCKED_AUTH_OR_BOT` oder HTTP 401/403/429), **rate oder halluziniere niemals Inhalte** und versuche keinen Schutz zu umgehen.
   - Markiere die URL klar als **nicht abrufbar** (mit Grund) und nenne sie am Ende von Schritt 3 explizit als Kandidat für den Web-Clipper-Drop nach `raw/inbox/`.
4. Bestehende Dateien in `raw/` bleiben strikt unverändert (nur neue Dateien anlegen).

### Schritt 2: Orientierung & Zuordnungsvorschlag
1. Lies `index.md` vollständig sowie alle potenziell relevanten Projektseiten unter `wiki/projects/`.
2. Klassifiziere jede erfolgreich archivierte Quelle (sowie ggf. neue Dateien aus `raw/inbox/`):
   - **(a) Bestehendes Projekt:** Passt direkt zu einer existierenden Seite in `wiki/projects/`.
   - **(b) Neues Projekt / neuer Ansatz:** Begründet eine neue Projektseite oder eine Abspaltung.
   - **(c) Allgemeine Wissensnotiz:** Relevantes Wissen ohne Projektbindung (`wiki/sources/`, ggf. Verlinkung bestehender Seiten).
   - **(d) Verwerfen / Nur Archiv:** Geringer Mehrwert oder Duplikat – bleibt lediglich in `raw/` (oder ignorieren).

### Schritt 3: Pflicht-Stopp (Triage-Dialog)
> [!IMPORTANT]
> **HARTER STOPP:** Schreibe oder ändere **nichts** unter `wiki/`, `index.md` oder `log.md`, bevor der Nutzer deinen Vorschlag bestätigt hat!

Präsentiere dem Nutzer:
1. **Kompakte Übersicht (genau 1 Zeile pro Link):** Status (`Archiviert` / `Nicht abrufbar`), Kurztitel, `raw/`-Dateiname und konkreter Zuordnungsvorschlag `(a)–(d)`.
2. **Nachreich-Liste (falls nötig):** Welche blockierten URLs per Web-Clipper in `raw/inbox/` gelegt werden sollten.
3. **Maximal 3 gezielte, kurze Rückfragen** (z. B. ob Thema X ein eigenes Projekt werden soll, ob zwei Links zusammengehören oder welcher Fokus wichtig ist).

### Schritt 4: Verarbeitung nach Freigabe
Erst nach der Antwort des Nutzers:
1. Lege für jede freigegebene Quelle eine `wiki/sources/<slug>.md`-Seite an (vollständiges Frontmatter + Beleglink auf `raw/...`).
2. Erstelle neue Projektseiten nach dem Standard-Template aus `AGENTS.md` bzw. aktualisiere bestehende `wiki/projects/<slug>.md`-Seiten – insbesondere den Abschnitt **„Aktueller Recherchestand“** (immer frisch verdichten, nicht bloß chronologisch anhängen!) sowie Erkenntnisse/Widersprüche, offene Fragen und verknüpfte Quellen.
3. **Pragmatismus-Regel („Projekt vor Enzyklopädie“):** Lege *keine* reflexartigen Seiten unter `wiki/concepts/` oder `wiki/entities/` an, außer ein Konzept/eine Entität taucht projektübergreifend bzw. in mehreren Quellen zentral auf oder der Nutzer wünscht es ausdrücklich.
4. Aktualisiere `index.md` (neue Projekte ganz oben unter `## Aktive Projekte`) und hänge einen strukturierten `TAB-TRIAGE`-Eintrag an `log.md` an.
5. Führe abschließend den Struktur-Check aus:
   ```bash
   python3 .agents/skills/wiki-lint/scripts/audit_wiki.py
   ```
   und behebe alle gemeldeten Strukturfehler vor deiner Abschlussantwort.
