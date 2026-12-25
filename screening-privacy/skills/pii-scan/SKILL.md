---
description: Findet personenbezogene Daten im Code (Felder, Datenbankschemata, Logs, Testdaten, Hardcodes) und stuft sie nach DSGVO ein, inklusive besonderer Kategorien nach Art. 9. Nutzen, wenn gefragt wird, wo ein Projekt personenbezogene Daten verarbeitet, bei "PII-Scan", "personenbezogene Daten finden" oder vor einem Datenschutz-Audit.
argument-hint: "[Pfad, Standard: Projektwurzel]"
allowed-tools: Read, Grep, Glob, LS
---

**Einstellungen:** Frage zu Beginn einmal kurz nach dem Rechtsraum (DE, AT, CH oder DACH), falls er nicht schon genannt ist; ohne Antwort gilt DE. Den Verantwortlichen und den Datenschutzbeauftragten übernimmst du aus dem Gespräch; sonst setzt du die Platzhalter [Verantwortlichen eintragen] und [Datenschutzbeauftragten eintragen oder nicht benannt]. Berichte schreibst du in den Ordner docs/datenschutz im Projekt. Nenne getroffene Annahmen im Bericht.

# Personenbezogene Daten im Code finden

**Rechtsraum:** der gewählte Rechtsraum. Lies zuerst `../../vorlagen/rechtsraeume.md` (vom Ordner dieses Skills aus) und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Ziel: eine belastbare Liste, wo dieses Projekt personenbezogene Daten (Art. 4 Nr. 1 DSGVO) erhebt, speichert, loggt oder weitergibt.

## Ablauf

1. **Musterscan mit Grep** (lokal, ohne Netzwerk): die Muster aus `references/suchmuster.md` im Pfad `die angegebene Auswahl` durchsuchen, ist kein Pfad angegeben, in der Projektwurzel. Je Kategorie Anzahl und Fundstellen (Datei:Zeile) notieren.
2. **Treffer im Kontext prüfen.** Der Scan liefert Hinweise, keine Gewissheit. Für jede Kategorie die wichtigsten Fundstellen lesen und entscheiden:
   - Echter Personenbezug oder falscher Treffer (z. B. `address` als Speicheradresse, `health` als Health-Check)?
   - Wo entsteht das Datum (Formular, API, Import), wo wird es gespeichert (Tabelle, Datei, Cache), wo verlassen es das System (Log, Drittanbieter, Export)?
3. **Zusätzlich gezielt suchen**, was ein Musterscan übersieht: Datenbankschemata und Migrationen, ORM-Modelle, API-Schemata (OpenAPI, GraphQL), Formulare im Frontend, Export- und Importfunktionen, Backups.
4. **Kategorien zuordnen** nach `references/datenkategorien.md`. Besondere Kategorien (Art. 9) und strafrechtliche Daten (Art. 10) immer gesondert hervorheben.
5. **Risiken markieren:** personenbezogene Daten in Logs, im Klartext gespeicherte Passwörter, echte Daten in Testdateien oder Seeds, fehlende Löschlogik, IP-Adressen ohne Kürzung.

## Ergebnis

Schreibe `docs/datenschutz/pii-scan.md` (Ordner bei Bedarf anlegen) mit:

1. Kurzfazit in 3 Sätzen: Umfang, Art.-9-Daten ja/nein, größtes Risiko.
2. Tabelle **Datenkategorien**: Kategorie | Betroffene (Kunden, Beschäftigte, Nutzer ...) | Fundstellen (Datei:Zeile, max. 3) | Speicherort | Art. 9/10.
3. Tabelle **Risiken**: Risiko | Fundstelle | Schwere (hoch/mittel/niedrig) | Konkreter Fix.
4. **Prüfpunkte** für den Datenschutzbeauftragten (rechtliche Fragen, die du nicht entscheidest).
5. Den Hinweisblock aus `../../vorlagen/hinweis.md` (vom Ordner dieses Skills aus) unverändert am Ende.

Gib im Chat nur das Kurzfazit und den Pfad zum Bericht aus. Zitiere keine echten personenbezogenen Werte aus dem Code in den Bericht, sondern nur Datei und Zeile.
