---
description: Inventarisiert alle Abhängigkeiten (SBOM), findet ungepinnte Versionen, fehlende Lockdateien und bekannte Schwachstellen über vorhandene Audit-Werkzeuge. Nutzen bei "SBOM", "Abhängigkeiten", "veraltete Pakete", "CVE", "Lieferkette" oder für den Cyber Resilience Act.
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(npm audit *), Bash(npm ls *), Bash(pip-audit *), Bash(osv-scanner *), Bash(syft *), Bash(trivy *), Bash(cargo audit *), Bash(govulncheck *), Bash(which *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/security) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Abhängigkeiten und SBOM

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. Inventar: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/security_scan.py" "$ARGUMENTS" --modus deps`.
2. Prüfen, welche Audit-Werkzeuge installiert sind (`which osv-scanner trivy syft pip-audit npm cargo-audit govulncheck`) und die passenden ausführen. **Nichts ohne Rückfrage installieren**, und dem Nutzer sagen, dass diese Werkzeuge Paketnamen an öffentliche Schwachstellendatenbanken senden.
3. Ist kein Werkzeug vorhanden: Inventar bewerten (ungepinnte Versionen, fehlende Lockdatei, bekannte aufgegebene Pakete) und die Installation von osv-scanner oder trivy empfehlen.
4. SBOM: Ist syft oder trivy vorhanden, eine CycloneDX-SBOM erzeugen (`syft dir:. -o cyclonedx-json`). Sonst aus dem Inventar eine einfache SBOM-Tabelle schreiben und auf BSI TR-03183-2 verweisen.

## Ergebnis
`${user_config.ausgabe_ordner}/abhaengigkeiten.md`: Kennzahlen (Ökosysteme, Anzahl direkt, ungepinnt, Lockdateien), Schwachstellen Schwere | Paket | Version | CVE/GHSA | behoben in | Maßnahme, dann Lieferketten-Empfehlungen (Dependabot/Renovate, Audit in CI, Lizenzprüfung mit screening-compliance). Hinweisblock anhängen.
