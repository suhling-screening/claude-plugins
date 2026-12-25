---
description: Vollständiges Sicherheits-Screening eines Projekts – Secrets, Code-Sicherheit, Abhängigkeiten, Bedrohungsmodell, ISO 27001 Anhang A, NIS-2 und CRA – mit einem Gesamtbericht und Maßnahmenplan.
argument-hint: "[Pfad]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(git log *), Bash(git status *), Bash(git check-ignore *), Bash(which *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/security) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Sicherheits-Screening

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

Projekt: $ARGUMENTS (leer = Projektwurzel). Organisation: ${user_config.organisation}. Ausgabe: `${user_config.ausgabe_ordner}/`.

Schritte nacheinander, jeweils nach den Anweisungen des Skills dieses Plugins, nach jedem Schritt eine Zeile Fortschritt im Chat:
1. `secrets-scan` (mit Git-Historie, wenn ein Git-Repo vorhanden ist)
2. `code-sicherheit`
3. `abhaengigkeiten` (externe Audit-Werkzeuge nur, wenn installiert; vorher Hinweis an den Nutzer)
4. `bedrohungsmodell`
5. `iso27001-check`
6. `nis2-check` (Betroffenheit nur, wenn der Nutzer Angaben gemacht hat, sonst offene Fragen notieren)
7. `cra-check`, falls das Projekt ein Produkt ist, das an Kunden ausgeliefert wird

Danach `${user_config.ausgabe_ordner}/sicherheits-bericht.md`:
1. Management-Zusammenfassung (max. 10 Zeilen) mit Ampel und den 5 wichtigsten Maßnahmen.
2. Kennzahlen: Secrets, Befunde je Schwere, Abhängigkeiten mit Schwachstellen, Anhang-A-Abdeckung, NIS-2- und CRA-Einschätzung.
3. Maßnahmenplan: Maßnahme | Bereich | Priorität (sofort / 30 / 90 Tage) | Aufwand S/M/L | verantwortlich.
4. Offene Fragen und Prüfpunkte für Geschäftsleitung und ISB.
5. Links auf die Einzelberichte und Hinweisblock.

Keine Secrets im Klartext in Berichte schreiben.

**Genauigkeit:** Jede Aussage im Bericht muss sich auf eine eigene Fundstelle (Datei:Zeile) stützen. Übernimm keine Befunde aus anderen Berichten, ohne sie selbst nachzuprüfen. Zähle alle Zahlen der Zusammenfassung (z. B. hoch/mittel/niedrig) aus der Befundtabelle aus und prüfe vor dem Speichern, dass sie übereinstimmen. **Schweregrade** (immer genau diese drei): hoch = ausnutzbar oder klarer Rechtsverstoß mit Außenwirkung (z. B. Zugangsdaten im Code, SQL-Injection, Art.-9-Daten ungeschützt, Tracking ohne Einwilligung); mittel = Pflicht verletzt oder Risiko, aber begrenzt oder intern (z. B. personenbezogene Daten im Log, fehlender Hinweis, unpräzise Version); niedrig = Verbesserung oder guter Brauch ohne akutes Risiko. Kein „kritisch“ verwenden.
