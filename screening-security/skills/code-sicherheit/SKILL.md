---
description: Prüft den Quellcode auf typische Sicherheitslücken nach OWASP Top 10 (Injection, XSS, schwache Kryptografie, fehlende Zugriffskontrolle, unsichere Konfiguration, SSRF) und schlägt konkrete Fixes vor. Nutzen bei "Sicherheitslücken", "OWASP", "Code-Sicherheit", "SAST" oder vor einem Pentest.
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/security) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Code-Sicherheit nach OWASP Top 10

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. Musterscan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/security_scan.py" "$ARGUMENTS" --modus code`.
2. Treffer lesen und bewerten. Ein Muster ist nur ein Hinweis: Ist die Eingabe wirklich vom Nutzer kontrollierbar? Gibt es Validierung oder Escaping davor?
3. Gezielt prüfen, was ein Musterscan nicht sieht, anhand `references/owasp-pruefliste.md`: Authentifizierung und Sitzungen, Autorisierung je Endpunkt (IDOR), CSRF, Rate Limiting, Sicherheits-Header, Fehlerbehandlung, Logging sicherheitsrelevanter Ereignisse, Datei-Uploads.
4. Falls im Projekt vorhanden, vorhandene Werkzeuge nutzen statt eigene Annahmen (z. B. Semgrep- oder CodeQL-Konfiguration, ESLint-Security-Regeln) und deren Ergebnisse einbeziehen.

## Ergebnis
`${user_config.ausgabe_ordner}/code-sicherheit.md`: Kurzfazit, Befunde Schwere | OWASP-Kategorie | Datei:Zeile | Befund | Fix (im Code-Stil des Projekts), dann Prüfpunkte ohne Befund. Hinweisblock anhängen.
