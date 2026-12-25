---
description: Vollständiges KI-Screening eines Projekts – KI-Inventar, Risikoklasse, Transparenz, LLM-Sicherheit, technische Dokumentation und ISO 42001 – mit Gesamtbericht und Maßnahmenplan.
argument-hint: "[Pfad]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(git log *), Bash(git status *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/ai) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# KI-Screening

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende Normen, Fristen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

Projekt: $ARGUMENTS (leer = Projektwurzel). Organisation: ${user_config.organisation}. Ausgabe: `${user_config.ausgabe_ordner}/`.

Nacheinander, jeweils nach den Anweisungen des Skills, mit einer Zeile Fortschritt im Chat:
1. `ki-inventar`
2. `risikoklasse`
3. `transparenz`
4. `llm-sicherheit` (wenn LLMs genutzt werden)
5. `technische-doku` für jedes Hochrisiko-System, sonst eine kurze Systemkarte je KI-Funktion
6. `iso42001-check` (nur Kurzfassung, wenn der Nutzer keine Zertifizierung plant)

Danach `${user_config.ausgabe_ordner}/ki-bericht.md`: Management-Zusammenfassung mit Ampel, Kennzahlen (KI-Systeme, davon verboten/hochriskant/transparenzpflichtig, Rolle, LLM-Befunde), Fristen-Übersicht, Maßnahmenplan (Priorität, Aufwand, verantwortlich), offene Fragen, Links und Hinweisblock.

Wenn ein System als verboten eingestuft wird, das im Chat sofort und deutlich melden.

**Genauigkeit:** Jede Aussage im Bericht muss sich auf eine eigene Fundstelle (Datei:Zeile) stützen. Übernimm keine Befunde aus anderen Berichten, ohne sie selbst nachzuprüfen. Zähle alle Zahlen der Zusammenfassung (z. B. hoch/mittel/niedrig) aus der Befundtabelle aus und prüfe vor dem Speichern, dass sie übereinstimmen. **Schweregrade** (immer genau diese drei): hoch = ausnutzbar oder klarer Rechtsverstoß mit Außenwirkung (z. B. Zugangsdaten im Code, SQL-Injection, Art.-9-Daten ungeschützt, Tracking ohne Einwilligung); mittel = Pflicht verletzt oder Risiko, aber begrenzt oder intern (z. B. personenbezogene Daten im Log, fehlender Hinweis, unpräzise Version); niedrig = Verbesserung oder guter Brauch ohne akutes Risiko. Kein „kritisch“ verwenden.
