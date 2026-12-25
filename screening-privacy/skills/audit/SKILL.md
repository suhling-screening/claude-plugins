---
description: Vollständiges DSGVO-Audit eines Projekts - führt PII-Scan, Datenflussanalyse, TOM-Entwurf, VVT-Entwurf und DSFA-Schwellwertanalyse nacheinander aus und fasst alles in einem Bericht zusammen.
argument-hint: "[Pfad]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(git log *), Bash(git status *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, verantwortlicher = [Verantwortlichen eintragen], dsb_kontakt = [Datenschutzbeauftragten eintragen oder 'nicht benannt'], ausgabe_ordner = docs/datenschutz) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# DSGVO-Audit

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsraeume.md` und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Projekt: $ARGUMENTS (leer = Projektwurzel)
Verantwortlicher: ${user_config.verantwortlicher}
Ausgabe: `${user_config.ausgabe_ordner}/`

Führe die folgenden Schritte nacheinander aus. Jeder Schritt folgt den Anweisungen des genannten Skills dieses Plugins und schreibt seine eigene Datei. Nach jedem Schritt im Chat eine Zeile Fortschritt melden.

1. `pii-scan` → `pii-scan.md`
2. `datenfluesse` → `datenfluesse.md`
3. `tom-entwurf` → `tom-entwurf.md`
4. `vvt-entwurf` → `vvt-entwurf.md`
5. `dsfa-check` für das Gesamtsystem → `dsfa-schwellwert.md`

Danach `${user_config.ausgabe_ordner}/audit-bericht.md` schreiben:

1. **Management-Zusammenfassung** (max. 10 Zeilen): Reifegrad Ampel (rot/gelb/grün) mit Begründung, die 5 wichtigsten Maßnahmen.
2. **Kennzahlen:** Datenkategorien, davon Art. 9, Empfänger, Drittlandtransfers, einwilligungspflichtige Zugriffe, TOM-Lücken, DSFA-Ergebnis.
3. **Maßnahmenplan:** Tabelle Maßnahme | Bereich | Priorität (sofort / 30 Tage / 90 Tage) | Aufwand (S/M/L) | Verantwortlich (Entwicklung / DSB / Geschäftsführung).
4. **Offene rechtliche Prüfpunkte**, gesammelt aus allen Einzelberichten.
5. Links auf die Einzelberichte.
6. Hinweisblock aus `${CLAUDE_PLUGIN_ROOT}/vorlagen/hinweis.md`.

Schreibe keine echten personenbezogenen Werte aus dem Code in die Berichte.

**Genauigkeit:** Jede Aussage im Bericht muss sich auf eine eigene Fundstelle (Datei:Zeile) stützen. Übernimm keine Befunde aus anderen Berichten, ohne sie selbst nachzuprüfen. Zähle alle Zahlen der Zusammenfassung (z. B. hoch/mittel/niedrig) aus der Befundtabelle aus und prüfe vor dem Speichern, dass sie übereinstimmen. **Schweregrade** (immer genau diese drei): hoch = ausnutzbar oder klarer Rechtsverstoß mit Außenwirkung (z. B. Zugangsdaten im Code, SQL-Injection, Art.-9-Daten ungeschützt, Tracking ohne Einwilligung); mittel = Pflicht verletzt oder Risiko, aber begrenzt oder intern (z. B. personenbezogene Daten im Log, fehlender Hinweis, unpräzise Version); niedrig = Verbesserung oder guter Brauch ohne akutes Risiko. Kein „kritisch“ verwenden.
