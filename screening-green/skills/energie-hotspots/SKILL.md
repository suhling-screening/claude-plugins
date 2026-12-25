---
description: Findet Energie- und Ressourcenfresser im Code – Polling, Busy Waits, N+1-Abfragen, fehlendes Caching, unnötige KI-Aufrufe, große Bibliotheken, Debug-Logging – und schlägt sparsamere Varianten vor. Nutzen bei "Energieverbrauch", "Green Coding", "effizienter Code", "Performance und CO2", "Cloud-Kosten senken".
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/green) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Energie-Hotspots im Code

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rahmen.md` für Normen, Methoden und Rechtslage. Bei DACH Unterschiede je Land ausweisen.

1. Scan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/green_scan.py" "$ARGUMENTS"`.
2. Jeden Code-Treffer im Kontext bewerten: Wie oft läuft die Stelle (pro Anfrage, pro Sekunde, einmal am Tag)? Häufig laufende Stellen zuerst.
3. Gezielt zusätzlich prüfen: Caching (HTTP, Anwendung, Datenbank), Hintergrundjobs und Cron-Häufigkeit, Websockets statt Polling, Komprimierung (gzip/brotli), Batch statt Einzelaufrufe, Datenaufbewahrung (alte Daten löschen spart Speicher und Backups).
4. Für KI-Aufrufe: Antwort-Caching, kleineres Modell für einfache Aufgaben, Prompt-Länge, Batch-API, Embeddings wiederverwenden.
5. Je Befund einen konkreten Fix im Code-Stil des Projekts und eine grobe Wirkung (hoch/mittel/niedrig) angeben. Nebeneffekt Kosten nennen: Was Energie spart, spart meist auch Cloud-Kosten.

## Ergebnis
`${user_config.ausgabe_ordner}/energie-hotspots.md`: Kurzfazit, Tabelle Wirkung | Befund | Datei:Zeile | Häufigkeit | Fix, Top-5-Maßnahmen. Hinweisblock aus `${CLAUDE_PLUGIN_ROOT}/vorlagen/hinweis.md` anhängen.
