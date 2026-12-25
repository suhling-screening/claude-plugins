---
description: Erstellt aus der Architektur des Codes ein Bedrohungsmodell nach STRIDE mit Datenflussdiagramm, Vertrauensgrenzen, Bedrohungen und Gegenmaßnahmen. Nutzen bei "Bedrohungsmodell", "Threat Model", "STRIDE", "Risikoanalyse" oder für NIS-2 Art. 21 lit. a und CRA.
argument-hint: "[Pfad oder Komponente]"
allowed-tools: Read, Grep, Glob, Write
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/security) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Bedrohungsmodell nach STRIDE

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. Architektur ermitteln: Einstiegspunkte (HTTP-Routen, Queues, Cronjobs, CLI), Datenspeicher, externe Dienste, Authentifizierung, Deployment (Dockerfile, Terraform, Kubernetes, CI).
2. Datenflussdiagramm als Mermaid zeichnen, Vertrauensgrenzen markieren (Internet ↔ App, App ↔ Datenbank, App ↔ Drittanbieter, Admin-Zugang).
3. Für jedes Element die STRIDE-Kategorien prüfen: **S**poofing (Identität), **T**ampering (Manipulation), **R**epudiation (Abstreitbarkeit), **I**nformation Disclosure, **D**enial of Service, **E**levation of Privilege.
4. Je Bedrohung: vorhandene Gegenmaßnahme im Code (mit Datei) oder Lücke. Risiko = Eintrittswahrscheinlichkeit × Auswirkung (je niedrig/mittel/hoch).

## Ergebnis
`${user_config.ausgabe_ordner}/bedrohungsmodell.md`: Systembeschreibung, Mermaid-Diagramm, Tabelle ID | Element | STRIDE | Bedrohung | vorhandene Maßnahme | Risiko | empfohlene Maßnahme, Top-5-Risiken. Hinweisblock anhängen.
