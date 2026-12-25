---
description: Prüft einen Auftragsverarbeitungsvertrag (AVV, DPA, Data Processing Agreement) gegen die Pflichtinhalte nach Art. 28 Abs. 3 DSGVO und markiert fehlende oder schwache Klauseln. Nutzen, wenn ein AVV, DPA oder Vertrag mit einem Dienstleister geprüft werden soll.
argument-hint: "<Pfad zum Vertrag (PDF, DOCX, MD, TXT)>"
allowed-tools: Read, Grep, Glob, LS
---

**Einstellungen:** Frage zu Beginn einmal kurz nach dem Rechtsraum (DE, AT, CH oder DACH), falls er nicht schon genannt ist; ohne Antwort gilt DE. Den Verantwortlichen und den Datenschutzbeauftragten übernimmst du aus dem Gespräch; sonst setzt du die Platzhalter [Verantwortlichen eintragen] und [Datenschutzbeauftragten eintragen oder nicht benannt]. Berichte schreibst du in den Ordner docs/datenschutz im Projekt. Nenne getroffene Annahmen im Bericht.

# AV-Vertrag gegen Art. 28 DSGVO prüfen

**Rechtsraum:** der gewählte Rechtsraum. Lies zuerst `../../vorlagen/rechtsraeume.md` (vom Ordner dieses Skills aus) und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Zu prüfender Vertrag: die angegebene Auswahl

## Ablauf

1. Den Vertrag lesen. PDF mit dem Read-Werkzeug öffnen. Bei DOCX um eine PDF- oder Textfassung bitten, wenn das Lesen nicht gelingt. Ist kein Pfad angegeben, nachfragen.
2. Für CH: Art. 9 DSG kennt keinen festen Pflichtkatalog. Die Checkliste dann als Best Practice anwenden und fehlende Punkte als "empfohlen" statt "Pflicht" kennzeichnen; zwingend sind Vertrag, Gewährleistung der Datensicherheit und Genehmigung von Unterauftragsbearbeitern. Unterliegt der Vertrag auch der DSGVO, gilt Art. 28 voll.
3. Jeden Punkt der Checkliste `references/art28-checkliste.md` prüfen und mit Fundstelle (Ziffer/Abschnitt, kurzes Zitat höchstens ein Satz) belegen.
4. Bewertung je Punkt: **erfüllt**, **teilweise / unklar**, **fehlt**. Nur aus dem Vertragstext bewerten, nicht aus Annahmen über den Anbieter.
5. Zusätzlich prüfen: Anlagen vorhanden (TOMs, Liste der Unterauftragsverarbeiter, Beschreibung der Verarbeitung), Drittlandtransfer und Garantien (SCC-Modul, DPF), Haftung und Vertragsstrafen (nur benennen), Vorrang des AVV vor AGB.
6. Liegt `docs/datenschutz/datenfluesse.md` vor, abgleichen: deckt der AVV die Datenkategorien und Zwecke ab, die das System tatsächlich an diesen Anbieter sendet?

## Ergebnis

Schreibe `docs/datenschutz/avv-check-<anbieter>.md`:

1. Gesamturteil in einem Satz: unterschriftsreif aus technischer Sicht / nachzuverhandeln / ungeeignet, mit Zahl der fehlenden Pflichtpunkte.
2. Prüfmatrix: Nr. | Pflichtinhalt | Norm | Status | Fundstelle | Anmerkung.
3. Nachverhandlungsliste mit konkreten Formulierungsvorschlägen für fehlende Punkte, als Entwurf gekennzeichnet.
4. Hinweisblock aus `../../vorlagen/hinweis.md` (vom Ordner dieses Skills aus).

Keine Aussagen zur Wirksamkeit des Vertrags insgesamt treffen; das ist Rechtsberatung und bleibt Prüfpunkt.
