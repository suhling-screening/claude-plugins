---
description: Vollständiges DSGVO-Audit eines Projekts - führt PII-Scan, Datenflussanalyse, TOM-Entwurf, VVT-Entwurf und DSFA-Schwellwertanalyse nacheinander aus und fasst alles in einem Bericht zusammen.
argument-hint: "[Pfad]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, LS
---

**Einstellungen:** Frage zu Beginn einmal kurz nach dem Rechtsraum (DE, AT, CH oder DACH), falls er nicht schon genannt ist; ohne Antwort gilt DE. Den Verantwortlichen und den Datenschutzbeauftragten übernimmst du aus dem Gespräch; sonst setzt du die Platzhalter [Verantwortlichen eintragen] und [Datenschutzbeauftragten eintragen oder nicht benannt]. Berichte schreibst du in den Ordner docs/datenschutz im Projekt. Nenne getroffene Annahmen im Bericht.

# DSGVO-Audit

**Rechtsraum:** der gewählte Rechtsraum. Lies zuerst `../../vorlagen/rechtsraeume.md` (vom Ordner dieses Skills aus) und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Projekt: der angegebene Pfad, sonst die Projektwurzel
Verantwortlicher: der Verantwortliche (siehe Einstellungen)
Ausgabe: `docs/datenschutz/`

Führe die folgenden Schritte nacheinander aus. Jeder Schritt folgt den Anweisungen des genannten Skills dieses Plugins und schreibt seine eigene Datei. Nach jedem Schritt im Chat eine Zeile Fortschritt melden.

1. `pii-scan` → `pii-scan.md`
2. `datenfluesse` → `datenfluesse.md`
3. `tom-entwurf` → `tom-entwurf.md`
4. `vvt-entwurf` → `vvt-entwurf.md`
5. `dsfa-check` für das Gesamtsystem → `dsfa-schwellwert.md`

Danach `docs/datenschutz/audit-bericht.md` schreiben:

1. **Management-Zusammenfassung** (max. 10 Zeilen): Reifegrad Ampel (rot/gelb/grün) mit Begründung, die 5 wichtigsten Maßnahmen.
2. **Kennzahlen:** Datenkategorien, davon Art. 9, Empfänger, Drittlandtransfers, einwilligungspflichtige Zugriffe, TOM-Lücken, DSFA-Ergebnis.
3. **Maßnahmenplan:** Tabelle Maßnahme | Bereich | Priorität (sofort / 30 Tage / 90 Tage) | Aufwand (S/M/L) | Verantwortlich (Entwicklung / DSB / Geschäftsführung).
4. **Offene rechtliche Prüfpunkte**, gesammelt aus allen Einzelberichten.
5. Links auf die Einzelberichte.
6. Hinweisblock aus `../../vorlagen/hinweis.md` (vom Ordner dieses Skills aus).

Schreibe keine echten personenbezogenen Werte aus dem Code in die Berichte.

**Genauigkeit:** Jede Aussage im Bericht muss sich auf eine eigene Fundstelle (Datei:Zeile) stützen. Übernimm keine Befunde aus anderen Berichten, ohne sie selbst nachzuprüfen. Zähle alle Zahlen der Zusammenfassung (z. B. hoch/mittel/niedrig) aus der Befundtabelle aus und prüfe vor dem Speichern, dass sie übereinstimmen. **Schweregrade** (immer genau diese drei): hoch = ausnutzbar oder klarer Rechtsverstoß mit Außenwirkung (z. B. Zugangsdaten im Code, SQL-Injection, Art.-9-Daten ungeschützt, Tracking ohne Einwilligung); mittel = Pflicht verletzt oder Risiko, aber begrenzt oder intern (z. B. personenbezogene Daten im Log, fehlender Hinweis, unpräzise Version); niedrig = Verbesserung oder guter Brauch ohne akutes Risiko. Kein „kritisch“ verwenden.
