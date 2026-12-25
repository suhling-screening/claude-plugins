---
description: Gleicht Code, Konfiguration und Pipeline mit den technischen Controls aus ISO/IEC 27001:2022 Anhang A (Kapitel 8) ab und zeigt, welche Nachweise vorhanden sind und welche fehlen. Nutzen bei "ISO 27001", "Anhang A", "Annex A", "Audit-Nachweise", "ISMS".
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/security) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# ISO/IEC 27001:2022 Anhang A – technische Controls

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. Die Liste `references/anhang-a-technisch.md` durchgehen. Für jedes Control im Projekt nach Belegen suchen (Konfiguration, Code, CI-Dateien, README, Infrastruktur-Code).
2. Je Control einstufen: **belegt** (mit Fundstelle), **teilweise**, **kein Beleg im Code** (kann organisatorisch geregelt sein), **nicht anwendbar**.
3. Organisatorische Controls (5.x), Personal (6.x) und physische (7.x) nur nennen, wenn der Code Hinweise liefert. Sie gehören in die Beratung.

## Ergebnis
`${user_config.ausgabe_ordner}/iso27001-anhang-a.md`: Tabelle Control | Titel | Stand | Beleg (Datei) | Empfehlung, dann Hinweis, welche Nachweise ein Auditor zusätzlich verlangen wird. Hinweisblock anhängen.
