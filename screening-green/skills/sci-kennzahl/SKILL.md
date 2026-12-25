---
description: Berechnet die Software Carbon Intensity (SCI) nach ISO/IEC 21031 als Schätzung – mit Systemgrenze, funktionaler Einheit, Energie, Strommix und grauen Emissionen – und erklärt, wie man sie misst und über Releases verfolgt. Nutzen bei "SCI", "ISO 21031", "CO2 pro Nutzer", "Software Carbon Intensity", "Klimabilanz Software".
argument-hint: "[Anwendung oder Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/green) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# SCI-Kennzahl (ISO/IEC 21031)

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rahmen.md` für Normen, Methoden und Rechtslage. Bei DACH Unterschiede je Land ausweisen.

1. **Systemgrenze** festlegen (welche Komponenten: Frontend, Backend, Datenbank, CI, Endgeräte der Nutzer?).
2. **Funktionale Einheit R** wählen, die zum Produkt passt (je aktiver Nutzer und Monat, je API-Aufruf, je Bestellung).
3. **Daten sammeln:** Beim Nutzer erfragen oder aus Infrastruktur und Monitoring ableiten: Server und Größen, Auslastung, Laufzeit, Region, Anzahl R im Zeitraum. Fehlende Werte als Annahme kennzeichnen.
4. **Rechnen:** E aus Leistungsaufnahme × Auslastung × Zeit (bei Cloud mit veröffentlichten Durchschnittswerten, z. B. Cloud Carbon Footprint Koeffizienten), I aus dem Strommix der Region (Quelle nennen), M anteilig aus grauen Emissionen der Hardware über Lebensdauer. SCI = ((E × I) + M) / R.
5. **Messung verbessern:** Messpunkte vorschlagen (Anbieter-Dashboard, Kepler für Kubernetes, Scaphandre, CodeCarbon für Python, Messung im CI), Kennzahl je Release verfolgen.

## Ergebnis
`${user_config.ausgabe_ordner}/sci-kennzahl.md`: Systemgrenze, R, Rechenweg mit allen Annahmen und Quellen, Ergebnis als Spanne, Hebel zur Senkung, Messplan. Hinweisblock anhängen.
