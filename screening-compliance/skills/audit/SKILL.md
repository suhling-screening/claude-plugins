---
description: Vollständiges Compliance-Screening eines Projekts – Barrierefreiheit, Open-Source-Lizenzen und Pflichten im Online-Handel – mit Gesamtbericht und Maßnahmenplan.
argument-hint: "[Pfad]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(which *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/compliance) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Compliance-Screening

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

Projekt: $ARGUMENTS (leer = Projektwurzel). Organisation: ${user_config.organisation}. Ausgabe: `${user_config.ausgabe_ordner}/`.

Nacheinander nach den Anweisungen der Skills, mit einer Zeile Fortschritt im Chat:
1. `barrierefreiheit` (wenn das Projekt eine Oberfläche hat)
2. `lizenzen`
3. `online-handel` (wenn Bestell-, Abo- oder Buchungsfunktionen gefunden werden)

Danach `${user_config.ausgabe_ordner}/compliance-bericht.md`: Management-Zusammenfassung mit Ampel, Kennzahlen, Maßnahmenplan (Priorität, Aufwand, verantwortlich), Abmahn- und Bußgeldrisiken zuerst, offene Fragen, Links und Hinweisblock.

**Genauigkeit:** Jede Aussage im Bericht muss sich auf eine eigene Fundstelle (Datei:Zeile) stützen. Übernimm keine Befunde aus anderen Berichten, ohne sie selbst nachzuprüfen. Zähle alle Zahlen der Zusammenfassung (z. B. hoch/mittel/niedrig) aus der Befundtabelle aus und prüfe vor dem Speichern, dass sie übereinstimmen. **Schweregrade** (immer genau diese drei): hoch = ausnutzbar oder klarer Rechtsverstoß mit Außenwirkung (z. B. Zugangsdaten im Code, SQL-Injection, Art.-9-Daten ungeschützt, Tracking ohne Einwilligung); mittel = Pflicht verletzt oder Risiko, aber begrenzt oder intern (z. B. personenbezogene Daten im Log, fehlender Hinweis, unpräzise Version); niedrig = Verbesserung oder guter Brauch ohne akutes Risiko. Kein „kritisch“ verwenden.
