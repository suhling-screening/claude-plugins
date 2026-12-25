---
description: Erstellt aus dem Code einen Entwurf für das Verzeichnis von Verarbeitungstätigkeiten (VVT) nach Art. 30 DSGVO. Nutzen bei "VVT", "Verarbeitungsverzeichnis", "Verzeichnis der Verarbeitungstätigkeiten" oder wenn der Datenschutzbeauftragte technische Angaben braucht.
argument-hint: "[Pfad oder Verarbeitungstätigkeit]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, verantwortlicher = [Verantwortlichen eintragen], dsb_kontakt = [Datenschutzbeauftragten eintragen oder 'nicht benannt'], ausgabe_ordner = docs/datenschutz) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Entwurf Verzeichnis von Verarbeitungstätigkeiten (Art. 30 DSGVO)

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsraeume.md` und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Verantwortlicher: ${user_config.verantwortlicher}
Datenschutzbeauftragter: ${user_config.dsb_kontakt}

## Ablauf

1. Vorhandene Berichte in `${user_config.ausgabe_ordner}/` nutzen (`pii-scan.md`, `datenfluesse.md`). Fehlen sie, die Analyse aus den Skills `pii-scan` und `datenfluesse` sinngemäß selbst durchführen.
2. **Verarbeitungstätigkeiten schneiden:** nach Zweck, nicht nach Technik. Typisch: Benutzerkonto, Bestellabwicklung, Newsletter, Kontaktformular, Support, Webanalyse, Fehlerüberwachung, Server-Logs, Bewerbungen. Eine Tätigkeit pro Zweck.
3. Für jede Tätigkeit die Felder aus `references/vvt-vorlage.md` füllen. Was aus dem Code belegbar ist, mit Fundstelle angeben. Was nur der Verantwortliche wissen kann (Rechtsgrundlage, Löschfristen laut Aufbewahrungspflichten, interne Empfänger), als `[PRÜFEN: ...]` mit einem konkreten Vorschlag markieren.
4. **Löschfristen:** im Code nach Löschjobs, TTLs, Retention-Einstellungen suchen. Gibt es keine, das als Lücke vermerken und gängige Fristen als Vorschlag nennen (z. B. § 147 AO, § 257 HGB: 6 bzw. 10 Jahre für Handels- und Buchungsbelege).
5. **TOM-Verweis:** pro Tätigkeit auf `tom-entwurf.md` verweisen statt TOMs zu wiederholen.

## Ergebnis

Schreibe `${user_config.ausgabe_ordner}/vvt-entwurf.md`: kurze Übersichtstabelle aller Tätigkeiten (Nr. | Tätigkeit | Zweck | Rechtsgrundlage-Vorschlag | Drittland), dann je Tätigkeit ein Abschnitt nach Vorlage, am Ende der Hinweisblock aus `${CLAUDE_PLUGIN_ROOT}/vorlagen/hinweis.md`.

Rechtsgrundlagen sind immer Vorschläge. Bei Einwilligung (Art. 6 Abs. 1 lit. a) prüfen, ob der Code die Einwilligung nachweisbar speichert und Widerruf ermöglicht; bei berechtigtem Interesse (lit. f) auf die nötige Interessenabwägung hinweisen.
