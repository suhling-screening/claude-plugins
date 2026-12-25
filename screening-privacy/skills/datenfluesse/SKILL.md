---
description: Analysiert, wohin personenbezogene Daten fließen - Empfänger, Auftragsverarbeiter, Drittanbieter-SDKs, Drittlandtransfers, Cookies und Tracking (DSGVO Art. 28, 44 ff., § 25 TDDDG). Nutzen bei Fragen nach Datenflüssen, Drittanbietern, Cookie-Banner, US-Transfers oder für die Datenschutzerklärung.
argument-hint: "[Pfad oder Komponente]"
allowed-tools: Read, Grep, Glob, LS
---

**Einstellungen:** Frage zu Beginn einmal kurz nach dem Rechtsraum (DE, AT, CH oder DACH), falls er nicht schon genannt ist; ohne Antwort gilt DE. Den Verantwortlichen und den Datenschutzbeauftragten übernimmst du aus dem Gespräch; sonst setzt du die Platzhalter [Verantwortlichen eintragen] und [Datenschutzbeauftragten eintragen oder nicht benannt]. Berichte schreibst du in den Ordner docs/datenschutz im Projekt. Nenne getroffene Annahmen im Bericht.

# Datenflüsse und Empfänger analysieren

**Rechtsraum:** der gewählte Rechtsraum. Lies zuerst `../../vorlagen/rechtsraeume.md` (vom Ordner dieses Skills aus) und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Ziel: eine vollständige Liste, welche personenbezogenen Daten das System an wen übermittelt, mit Ort der Verarbeitung und offenen Rechtsfragen.

## Ablauf

1. Liegt ein aktueller Bericht `docs/datenschutz/pii-scan.md` vor, ihn als Ausgangspunkt lesen. Sonst die Abschnitte **Drittanbieter und Dienste** sowie **Cookies und lokaler Speicher** aus `skills/pii-scan/references/suchmuster.md` mit Grep durchsuchen.
2. **Abhängigkeiten prüfen:** `package.json`, `requirements*.txt`, `pyproject.toml`, `Gemfile`, `go.mod`, `composer.json`, `pom.xml`, `build.gradle`, Dockerfiles, Infrastruktur-Code (Terraform, Helm, CDK). Jede Bibliothek, die Daten an einen externen Dienst sendet, ist ein Empfänger.
3. **Ausgehende Aufrufe finden:** HTTP-Clients (`fetch`, `axios`, `requests`, `http.Client`), Webhooks, Mail- und SMS-Versand, Queues, Exporte, Einbettungen im Frontend (Skripte, Fonts, iFrames, Maps, Videos).
4. **Für jeden Empfänger** bestimmen: welche Datenkategorien, Zweck, Rolle (Auftragsverarbeiter, eigener Verantwortlicher, gemeinsam Verantwortlicher - als Prüfpunkt formulieren), Region der Verarbeitung laut Konfiguration (z. B. `region: eu-central-1`), Drittland ja/nein.
5. **Drittlandtransfers** nach `references/drittanbieter.md` einordnen. Ob ein Transfer zulässig ist (Angemessenheitsbeschluss, EU-US Data Privacy Framework mit Zertifizierung, Standardvertragsklauseln plus TIA), ist ein Prüfpunkt, keine Feststellung.
6. **Endgeräte-Zugriffe (§ 25 TDDDG):** jedes Cookie, Local Storage, Pixel oder Fingerprinting erfassen und als technisch notwendig oder einwilligungspflichtig vorschlagen. Prüfen, ob Skripte vor einer Einwilligung geladen werden.

## Ergebnis

Schreibe `docs/datenschutz/datenfluesse.md` mit:

1. Kurzfazit: Zahl der Empfänger, Zahl der Drittlandtransfers, einwilligungspflichtige Zugriffe ohne Consent-Steuerung.
2. Ein Mermaid-Diagramm (`flowchart LR`) der Flüsse: Betroffene → System → Empfänger, Drittländer markiert.
3. Tabelle **Empfänger**: Dienst | Zweck | Datenkategorien | Rolle (Vorschlag) | Ort | Drittland | AVV/DPA nötig | Fundstelle.
4. Tabelle **Cookies und Endgerätezugriffe**: Name/Mechanismus | Anbieter | Zweck | Vorschlag notwendig/einwilligungspflichtig | Lädt vor Consent ja/nein.
5. Prüfpunkte und konkrete Empfehlungen (z. B. Fonts lokal hosten, IP kürzen, EU-Region wählen).
6. Hinweisblock aus `../../vorlagen/hinweis.md` (vom Ordner dieses Skills aus).
