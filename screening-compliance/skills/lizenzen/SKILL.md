---
description: Prüft die Lizenzen aller Open-Source-Abhängigkeiten – Copyleft (GPL, AGPL), unbekannte oder nicht kommerzielle Lizenzen, fehlende Hinweise – und erstellt eine Drittanbieter-Lizenzliste (THIRD-PARTY-NOTICES). Nutzen bei "Lizenzen", "Open Source", "GPL", "Lizenzprüfung", "OSS-Compliance", vor Verkauf oder Due Diligence.
argument-hint: "[Pfad] [Vertriebsmodell: SaaS, Download, App, Gerät, intern]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(npx license-checker *), Bash(pip-licenses *), Bash(which *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/compliance) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Open-Source-Lizenzen

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. **Vertriebsmodell klären** (bestimmt das Risiko): intern, SaaS (AGPL relevant), Download/App/Gerät (GPL relevant), Bibliothek für Dritte.
2. Scan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/compliance_scan.py" "$ARGUMENTS" --modus lizenzen`. Sind keine Pakete installiert, vorhandene Werkzeuge nutzen (license-checker, pip-licenses) oder Lizenzen aus Lockdateien und SBOM bestimmen.
3. Eigene Lizenz prüfen (LICENSE-Datei vorhanden, passt zu package.json/pyproject).
4. Je Risiko-Paket: Wie wird es genutzt (gelinkt, verändert, nur Build-Werkzeug, devDependency)? DevDependencies, die nicht ausgeliefert werden, sind meist unkritisch.
5. Pflichten ableiten: Lizenztexte beilegen, NOTICE-Datei, Quellcode-Angebot bei GPL, Alternativen vorschlagen.

## Ergebnis
`${user_config.ausgabe_ordner}/lizenzen.md`: Vertriebsmodell, Kennzahlen je Lizenzklasse, Tabelle Risiko | Paket | Version | Lizenz | Nutzung | Pflicht/Maßnahme, sowie `${user_config.ausgabe_ordner}/THIRD-PARTY-NOTICES.md` als Entwurf. Hinweisblock anhängen.
