---
description: Prüft, ob ein Software- oder Hardwareprodukt unter den Cyber Resilience Act (EU 2024/2847) fällt, ordnet es einer Klasse zu und gleicht die Anforderungen aus Anhang I mit dem Code ab (SBOM, sichere Voreinstellungen, Updates, Schwachstellenmeldung). Nutzen bei "CRA", "Cyber Resilience Act", "CE-Kennzeichnung Software", "Produkt mit digitalen Elementen".
argument-hint: "[Produktbeschreibung – optional]"
allowed-tools: Read, Grep, Glob, Write
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/security) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Cyber-Resilience-Act-Check

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. **Anwendbarkeit:** Ist es ein Produkt mit digitalen Elementen, das auf dem EU-Markt bereitgestellt wird (Software zum Download, App, Firmware, Gerät, Bibliothek mit kommerzieller Absicht)? Reines SaaS ohne Produktbezug fällt grundsätzlich nicht darunter. Nicht kommerzielle Open Source ist ausgenommen. Rolle bestimmen: Hersteller, Importeur, Händler, Open-Source-Steward.
2. **Klasse:** Standard (Selbstbewertung), wichtiges Produkt Klasse I oder II (Anhang III, z. B. Passwortmanager, VPN, Betriebssysteme, Firewalls), kritisches Produkt (Anhang IV). Einstufung begründen.
3. **Anhang I Teil I und II** mit dem Code abgleichen: sichere Standardkonfiguration, keine bekannten Schwachstellen (Skill `abhaengigkeiten`), Update-Mechanismus, Authentifizierung, Verschlüsselung, Datenminimierung, Protokollierung, SBOM, CVD-Richtlinie (SECURITY.md, security.txt), Supportzeitraum.
4. **Fristen:** Meldepflichten ab 11.9.2026, volle Anwendung ab 11.12.2027. Meldeweg: Frühwarnung 24 h, Meldung 72 h, Abschlussbericht.

## Ergebnis
`${user_config.ausgabe_ordner}/cra-check.md`: Anwendbarkeit mit Begründung, Rolle, Klasse, Tabelle Anforderung | Beleg | Lücke | Maßnahme, fehlende Dokumente (technische Dokumentation, EU-Konformitätserklärung, Nutzerinformationen nach Anhang II). Hinweisblock anhängen.
