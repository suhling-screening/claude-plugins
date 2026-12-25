---
description: Führt eine Schwellwertanalyse durch, ob für ein Feature oder System eine Datenschutz-Folgenabschätzung (DSFA) nach Art. 35 DSGVO nötig ist, anhand der DSK-Muss-Liste und der EDSA-Kriterien. Nutzen bei "DSFA", "Datenschutz-Folgenabschätzung", "DPIA" oder bei neuen Features mit Profiling, Überwachung, KI, Gesundheits- oder Standortdaten.
argument-hint: "[Feature, Pfad oder Beschreibung]"
allowed-tools: Read, Grep, Glob, LS
---

**Einstellungen:** Frage zu Beginn einmal kurz nach dem Rechtsraum (DE, AT, CH oder DACH), falls er nicht schon genannt ist; ohne Antwort gilt DE. Den Verantwortlichen und den Datenschutzbeauftragten übernimmst du aus dem Gespräch; sonst setzt du die Platzhalter [Verantwortlichen eintragen] und [Datenschutzbeauftragten eintragen oder nicht benannt]. Berichte schreibst du in den Ordner docs/datenschutz im Projekt. Nenne getroffene Annahmen im Bericht.

# Schwellwertanalyse DSFA (Art. 35 DSGVO)

**Rechtsraum:** der gewählte Rechtsraum. Lies zuerst `../../vorlagen/rechtsraeume.md` (vom Ordner dieses Skills aus) und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Gegenstand: die angegebene Auswahl

## Ablauf

1. Gegenstand verstehen: Code, README, Tickets lesen. Vorhandene Berichte in `docs/datenschutz/` nutzen. Ist unklar, was geprüft werden soll, kurz nachfragen.
2. **Art. 35 Abs. 3** prüfen (Regelbeispiele: systematische umfassende Bewertung mit Rechtswirkung, umfangreiche Art.-9/10-Daten, systematische umfangreiche Überwachung öffentlicher Bereiche).
3. **Nationale Liste:** DE: DSK-Muss-Liste; AT: DSFA-V (Muss-Liste) und DSFA-AV (Ausnahmen); CH: keine Liste, Art. 22 DSG und die Regelbeispiele in Art. 22 Abs. 2 (umfangreiche Bearbeitung besonders schützenswerter Daten, systematische umfangreiche Überwachung öffentlicher Bereiche). Für DE: (Liste der Verarbeitungstätigkeiten, für die eine DSFA durchzuführen ist) gegen den Gegenstand halten, siehe `references/dsfa-kriterien.md`.
4. **EDSA-Kriterien (WP 248)** zählen. Faustregel der Aufsichtsbehörden: ab zwei erfüllten Kriterien ist eine DSFA in der Regel erforderlich.
5. Jedes Kriterium mit Beleg aus dem Code oder der Beschreibung begründen. Was nur der Verantwortliche wissen kann (Umfang, Zahl der Betroffenen), als Prüfpunkt markieren.

## Ergebnis

Schreibe `docs/datenschutz/dsfa-schwellwert.md`:

1. Ergebnis: **DSFA erforderlich** / **DSFA nicht erforderlich** / **unklar, Prüfpunkte klären**, mit Begründung in 2-3 Sätzen. Das Ergebnis ist eine Empfehlung; die Entscheidung trifft der Verantwortliche nach Rat des DSB (Art. 35 Abs. 2).
2. Tabelle Kriterien: Kriterium | Quelle (Art. 35 Abs. 3 / DSK / EDSA) | erfüllt ja/nein/unklar | Beleg.
3. Falls DSFA erforderlich: Gliederung nach Art. 35 Abs. 7 als nächste Schritte und die drei wichtigsten Risiken für Betroffene.
4. Hinweisblock aus `../../vorlagen/hinweis.md` (vom Ordner dieses Skills aus).
