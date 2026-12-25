---
description: Vollständiges Nachhaltigkeits-Screening eines Projekts – Energie-Hotspots, Infrastruktur, Web-Gewicht, SCI-Kennzahl und Umweltaussagen – mit Gesamtbericht und Maßnahmenplan.
argument-hint: "[Pfad]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(which *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/green) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Nachhaltigkeits-Screening

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rahmen.md` für Normen, Methoden und Rechtslage. Bei DACH Unterschiede je Land ausweisen.

Projekt: $ARGUMENTS (leer = Projektwurzel). Organisation: ${user_config.organisation}. Ausgabe: `${user_config.ausgabe_ordner}/`.

Nacheinander nach den Anweisungen der Skills, mit einer Zeile Fortschritt im Chat:
1. `energie-hotspots`
2. `infrastruktur` (wenn Infrastruktur-Code vorhanden ist)
3. `web-gewicht` (wenn das Projekt eine Weboberfläche hat)
4. `sci-kennzahl` (mit Annahmen, wenn keine Messdaten vorliegen)
5. `green-claims`

Danach `${user_config.ausgabe_ordner}/nachhaltigkeits-bericht.md`: Management-Zusammenfassung mit Ampel, Kennzahlen (Hotspots, Regionen, Web-Gewicht, SCI-Spanne, riskante Aussagen), Maßnahmenplan mit Wirkung, Aufwand und Kosteneffekt, Bausteine für Nachhaltigkeitsbericht und Blauer-Engel-Kriterien, Links und Hinweisblock.

**Genauigkeit:** Jede Aussage im Bericht muss sich auf eine eigene Fundstelle (Datei:Zeile) stützen. Übernimm keine Befunde aus anderen Berichten, ohne sie selbst nachzuprüfen. Zähle alle Zahlen der Zusammenfassung (z. B. hoch/mittel/niedrig) aus der Befundtabelle aus und prüfe vor dem Speichern, dass sie übereinstimmen. **Schweregrade** (immer genau diese drei): hoch = ausnutzbar oder klarer Rechtsverstoß mit Außenwirkung (z. B. Zugangsdaten im Code, SQL-Injection, Art.-9-Daten ungeschützt, Tracking ohne Einwilligung); mittel = Pflicht verletzt oder Risiko, aber begrenzt oder intern (z. B. personenbezogene Daten im Log, fehlender Hinweis, unpräzise Version); niedrig = Verbesserung oder guter Brauch ohne akutes Risiko. Kein „kritisch“ verwenden.
