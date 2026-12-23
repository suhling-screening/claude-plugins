---
description: Vollständiges Compliance-Screening eines Projekts – Barrierefreiheit, Open-Source-Lizenzen und Pflichten im Online-Handel – mit Gesamtbericht und Maßnahmenplan.
argument-hint: "[Pfad]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(which *)
---

# Compliance-Screening

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

Projekt: $ARGUMENTS (leer = Projektwurzel). Organisation: ${user_config.organisation}. Ausgabe: `${user_config.ausgabe_ordner}/`.

Nacheinander nach den Anweisungen der Skills, mit einer Zeile Fortschritt im Chat:
1. `barrierefreiheit` (wenn das Projekt eine Oberfläche hat)
2. `lizenzen`
3. `online-handel` (wenn Bestell-, Abo- oder Buchungsfunktionen gefunden werden)

Danach `${user_config.ausgabe_ordner}/compliance-bericht.md`: Management-Zusammenfassung mit Ampel, Kennzahlen, Maßnahmenplan (Priorität, Aufwand, verantwortlich), Abmahn- und Bußgeldrisiken zuerst, offene Fragen, Links und Hinweisblock.
