---
description: Vollständiges Nachhaltigkeits-Screening eines Projekts – Energie-Hotspots, Infrastruktur, Web-Gewicht, SCI-Kennzahl und Umweltaussagen – mit Gesamtbericht und Maßnahmenplan.
argument-hint: "[Pfad]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(which *)
---

# Nachhaltigkeits-Screening

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rahmen.md` für Normen, Methoden und Rechtslage. Bei DACH Unterschiede je Land ausweisen.

Projekt: $ARGUMENTS (leer = Projektwurzel). Organisation: ${user_config.organisation}. Ausgabe: `${user_config.ausgabe_ordner}/`.

Nacheinander nach den Anweisungen der Skills, mit einer Zeile Fortschritt im Chat:
1. `energie-hotspots`
2. `infrastruktur` (wenn Infrastruktur-Code vorhanden ist)
3. `web-gewicht` (wenn das Projekt eine Weboberfläche hat)
4. `sci-kennzahl` (mit Annahmen, wenn keine Messdaten vorliegen)
5. `green-claims`

Danach `${user_config.ausgabe_ordner}/nachhaltigkeits-bericht.md`: Management-Zusammenfassung mit Ampel, Kennzahlen (Hotspots, Regionen, Web-Gewicht, SCI-Spanne, riskante Aussagen), Maßnahmenplan mit Wirkung, Aufwand und Kosteneffekt, Bausteine für Nachhaltigkeitsbericht und Blauer-Engel-Kriterien, Links und Hinweisblock.
