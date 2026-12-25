---
description: Führt eine Schwellwertanalyse durch, ob für ein Feature oder System eine Datenschutz-Folgenabschätzung (DSFA) nach Art. 35 DSGVO nötig ist, anhand der DSK-Muss-Liste und der EDSA-Kriterien. Nutzen bei "DSFA", "Datenschutz-Folgenabschätzung", "DPIA" oder bei neuen Features mit Profiling, Überwachung, KI, Gesundheits- oder Standortdaten.
argument-hint: "[Feature, Pfad oder Beschreibung]"
allowed-tools: Read, Grep, Glob, Write
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, verantwortlicher = [Verantwortlichen eintragen], dsb_kontakt = [Datenschutzbeauftragten eintragen oder 'nicht benannt'], ausgabe_ordner = docs/datenschutz) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Schwellwertanalyse DSFA (Art. 35 DSGVO)

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsraeume.md` und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Gegenstand: $ARGUMENTS

## Ablauf

1. Gegenstand verstehen: Code, README, Tickets lesen. Vorhandene Berichte in `${user_config.ausgabe_ordner}/` nutzen. Ist unklar, was geprüft werden soll, kurz nachfragen.
2. **Art. 35 Abs. 3** prüfen (Regelbeispiele: systematische umfassende Bewertung mit Rechtswirkung, umfangreiche Art.-9/10-Daten, systematische umfangreiche Überwachung öffentlicher Bereiche).
3. **Nationale Liste:** DE: DSK-Muss-Liste; AT: DSFA-V (Muss-Liste) und DSFA-AV (Ausnahmen); CH: keine Liste, Art. 22 DSG und die Regelbeispiele in Art. 22 Abs. 2 (umfangreiche Bearbeitung besonders schützenswerter Daten, systematische umfangreiche Überwachung öffentlicher Bereiche). Für DE: (Liste der Verarbeitungstätigkeiten, für die eine DSFA durchzuführen ist) gegen den Gegenstand halten, siehe `references/dsfa-kriterien.md`.
4. **EDSA-Kriterien (WP 248)** zählen. Faustregel der Aufsichtsbehörden: ab zwei erfüllten Kriterien ist eine DSFA in der Regel erforderlich.
5. Jedes Kriterium mit Beleg aus dem Code oder der Beschreibung begründen. Was nur der Verantwortliche wissen kann (Umfang, Zahl der Betroffenen), als Prüfpunkt markieren.

## Ergebnis

Schreibe `${user_config.ausgabe_ordner}/dsfa-schwellwert.md`:

1. Ergebnis: **DSFA erforderlich** / **DSFA nicht erforderlich** / **unklar, Prüfpunkte klären**, mit Begründung in 2-3 Sätzen. Das Ergebnis ist eine Empfehlung; die Entscheidung trifft der Verantwortliche nach Rat des DSB (Art. 35 Abs. 2).
2. Tabelle Kriterien: Kriterium | Quelle (Art. 35 Abs. 3 / DSK / EDSA) | erfüllt ja/nein/unklar | Beleg.
3. Falls DSFA erforderlich: Gliederung nach Art. 35 Abs. 7 als nächste Schritte und die drei wichtigsten Risiken für Betroffene.
4. Hinweisblock aus `${CLAUDE_PLUGIN_ROOT}/vorlagen/hinweis.md`.
