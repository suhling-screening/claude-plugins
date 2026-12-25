---
description: Findet Passwörter, API-Schlüssel, Tokens und private Schlüssel im Code, in Konfigurationsdateien und optional in der Git-Historie und erklärt, wie man sie rotiert. Nutzen bei "Secrets", "API-Key im Code", "Passwort committet", vor einem Release oder wenn ein Repo öffentlich werden soll.
argument-hint: "[Pfad] [--git-historie]"
allowed-tools: Read, Grep, Glob, Bash(python3 *), Bash(git log *), Bash(git check-ignore *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/security) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Secrets im Code finden

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. Scan ausführen: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/security_scan.py" "$ARGUMENTS" --modus secrets`. Will der Nutzer die Historie prüfen oder soll das Repo öffentlich werden, `--git-historie` anhängen.
2. Jeden Treffer im Kontext prüfen: Testwert, Platzhalter, öffentlicher Schlüssel (kein Befund) oder echtes Secret? Bei `.env`-Dateien mit `git check-ignore` prüfen, ob sie ignoriert werden.
3. **Niemals ein Secret vollständig ausgeben**, auch nicht im Bericht. Nur maskiert (erste 4 Zeichen).
4. Für jedes echte Secret Maßnahmen nennen: sofort beim Anbieter rotieren (ein gelöschtes Secret bleibt in der Historie gültig), in Secret-Manager oder Umgebungsvariable verschieben (z. B. Azure Key Vault, AWS Secrets Manager, Doppler, 1Password), `.gitignore` ergänzen, Pre-Commit-Hook (z. B. gitleaks) einrichten. Historie nur nach Absprache bereinigen (git filter-repo), da das alle Klone betrifft.

## Ergebnis
`${user_config.ausgabe_ordner}/secrets-scan.md`: Kurzfazit, Tabelle Schwere | Art | Datei:Zeile oder Commit | maskierter Wert | Maßnahme, danach Vorbeugung. Hinweisblock aus `${CLAUDE_PLUGIN_ROOT}/vorlagen/hinweis.md` anhängen.
