---
description: Findet personenbezogene Daten im Code (Felder, Datenbankschemata, Logs, Testdaten, Hardcodes) und stuft sie nach DSGVO ein, inklusive besonderer Kategorien nach Art. 9. Nutzen, wenn gefragt wird, wo ein Projekt personenbezogene Daten verarbeitet, bei "PII-Scan", "personenbezogene Daten finden" oder vor einem Datenschutz-Audit.
argument-hint: "[Pfad, Standard: Projektwurzel]"
allowed-tools: Read, Grep, Glob, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, verantwortlicher = [Verantwortlichen eintragen], dsb_kontakt = [Datenschutzbeauftragten eintragen oder 'nicht benannt'], ausgabe_ordner = docs/datenschutz) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Personenbezogene Daten im Code finden

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsraeume.md` und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Ziel: eine belastbare Liste, wo dieses Projekt personenbezogene Daten (Art. 4 Nr. 1 DSGVO) erhebt, speichert, loggt oder weitergibt.

## Ablauf

1. **Musterscan ausführen** (lokal, ohne Netzwerk):
   `python3 "${CLAUDE_PLUGIN_ROOT}/skills/pii-scan/scripts/pii_scan.py" "$ARGUMENTS"`
   Ist kein Pfad angegeben, die Projektwurzel nehmen. Bei großen Projekten mit `--max-treffer 800` erneut aufrufen, wenn `treffer_gesamt` deutlich über `treffer_ausgegeben` liegt.
2. **Treffer im Kontext prüfen.** Der Scan liefert Hinweise, keine Gewissheit. Für jede Kategorie die wichtigsten Fundstellen lesen und entscheiden:
   - Echter Personenbezug oder falscher Treffer (z. B. `address` als Speicheradresse, `health` als Health-Check)?
   - Wo entsteht das Datum (Formular, API, Import), wo wird es gespeichert (Tabelle, Datei, Cache), wo verlassen es das System (Log, Drittanbieter, Export)?
3. **Zusätzlich gezielt suchen**, was ein Musterscan übersieht: Datenbankschemata und Migrationen, ORM-Modelle, API-Schemata (OpenAPI, GraphQL), Formulare im Frontend, Export- und Importfunktionen, Backups.
4. **Kategorien zuordnen** nach `references/datenkategorien.md`. Besondere Kategorien (Art. 9) und strafrechtliche Daten (Art. 10) immer gesondert hervorheben.
5. **Risiken markieren:** personenbezogene Daten in Logs, im Klartext gespeicherte Passwörter, echte Daten in Testdateien oder Seeds, fehlende Löschlogik, IP-Adressen ohne Kürzung.

## Ergebnis

Schreibe `${user_config.ausgabe_ordner}/pii-scan.md` (Ordner bei Bedarf anlegen) mit:

1. Kurzfazit in 3 Sätzen: Umfang, Art.-9-Daten ja/nein, größtes Risiko.
2. Tabelle **Datenkategorien**: Kategorie | Betroffene (Kunden, Beschäftigte, Nutzer ...) | Fundstellen (Datei:Zeile, max. 3) | Speicherort | Art. 9/10.
3. Tabelle **Risiken**: Risiko | Fundstelle | Schwere (hoch/mittel/niedrig) | Konkreter Fix.
4. **Prüfpunkte** für den Datenschutzbeauftragten (rechtliche Fragen, die du nicht entscheidest).
5. Den Hinweisblock aus `${CLAUDE_PLUGIN_ROOT}/vorlagen/hinweis.md` unverändert am Ende.

Gib im Chat nur das Kurzfazit und den Pfad zum Bericht aus. Zitiere keine echten personenbezogenen Werte aus dem Code in den Bericht, sondern nur Datei und Zeile.
