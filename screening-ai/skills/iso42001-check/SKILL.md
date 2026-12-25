---
description: Lückenanalyse gegen ISO/IEC 42001:2023 (KI-Managementsystem) – welche Anforderungen aus Kapitel 4 bis 10 und Anhang A durch Code, Dokumentation und Prozesse belegt sind und welche fehlen. Nutzen bei "ISO 42001", "KI-Managementsystem", "AIMS", "KI-Zertifizierung".
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/ai) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# ISO/IEC 42001 – Lückenanalyse

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende Normen, Fristen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

Anhand `references/iso42001-ueberblick.md` für jede Anforderung Belege suchen (Code, README, Richtlinien im Repo, CI, Tests, Systemkarten). Einstufen: belegt, teilweise, kein Beleg, nicht anwendbar. Organisatorische Punkte, die nicht im Code stehen können, als Fragen an die Organisation sammeln.

## Ergebnis
`${user_config.ausgabe_ordner}/iso42001-luecken.md`: Tabelle Abschnitt | Anforderung | Stand | Beleg | Empfehlung, Reifegrad je Kapitel, Fahrplan zur Zertifizierungsreife. Hinweisblock anhängen.
