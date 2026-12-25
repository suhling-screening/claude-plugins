---
description: Prüft Cloud- und Server-Infrastruktur im Code (Terraform, Bicep, Kubernetes, Docker, CI) auf Nachhaltigkeit – Region und Strommix, Überdimensionierung, Autoscaling, Abschalten von Testumgebungen, Speicher-Lebenszyklus, Log-Aufbewahrung. Nutzen bei "Cloud CO2", "grüne Region", "Rechenzentrum", "Infrastruktur nachhaltig", "FinOps".
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/green) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Infrastruktur

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rahmen.md` für Normen, Methoden und Rechtslage. Bei DACH Unterschiede je Land ausweisen.

1. Scan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/green_scan.py" "$ARGUMENTS"` (Abschnitt `infrastruktur`).
2. Bewerten:
   - **Region:** Welche Regionen werden genutzt? Gibt es eine Region mit deutlich saubererem Strom bei gleicher Rechtslage (Datenschutz, Latenz)? Werte nicht erfinden; auf Electricity Maps oder das Carbon-Dashboard des Anbieters verweisen.
   - **Größe:** Passen Instanzgrößen und Mindestreplikas zur Last? Gibt es Autoscaling, Scale-to-Zero, Spot/Preemptible für Batch-Jobs, ARM-Instanzen?
   - **Laufzeit:** Werden Test- und Staging-Umgebungen nachts und am Wochenende abgeschaltet? CI-Pipelines mit Caching?
   - **Speicher:** Lebenszyklusregeln, kalte Speicherklassen, Löschfristen für Backups und Logs.
   - **GPU:** nur wo nötig, Auslastung.
3. Fehlende IaC-Informationen als Fragen sammeln (manuell angelegte Ressourcen sieht der Code nicht).

## Ergebnis
`${user_config.ausgabe_ordner}/infrastruktur.md`: genutzte Regionen und Ressourcen, Tabelle Wirkung | Befund | Datei | Maßnahme | Nebeneffekt Kosten, offene Fragen. Hinweisblock anhängen.
