---
description: Sicherheits-Review einer Code-Änderung (Diff, Branch, Pull Request) – neue Secrets, Injection, fehlende Autorisierung, neue Abhängigkeiten, unsichere Konfiguration. Nutzen bei "Security Review", "Sicherheitsreview", vor einem Merge oder wenn Änderungen Authentifizierung, Eingaben oder Abhängigkeiten berühren.
argument-hint: "[Basis-Branch oder Commit-Bereich, Standard: Änderungen gegenüber main]"
allowed-tools: Read, Grep, Glob, Bash(git diff *), Bash(git log *), Bash(git status *), Bash(git merge-base *), Bash(python3 *)
---

# Sicherheits-Review einer Änderung

1. Änderung bestimmen: `$ARGUMENTS` oder nicht committete Änderungen plus `git diff $(git merge-base HEAD main)...HEAD` (sonst `master`).
2. Geänderte Dateien prüfen: neue Secrets, Benutzereingaben ohne Validierung, SQL/Shell/HTML-Ausgabe, neue Endpunkte ohne Authentifizierung oder Besitzprüfung, neue Abhängigkeiten (Name, Version, Beliebtheit, Typosquatting), gelockerte Konfiguration (CORS, TLS, Debug), Sicherheitslogging.
3. Für neue Abhängigkeiten kurz `scripts/security_scan.py --modus deps` ausführen.
4. Nur belegte Befunde melden.

## Ergebnis (im Chat)
Ein Satz Urteil (**ohne Befund**, **mit Hinweisen**, **blockierend**), dann Tabelle Schwere | Datei:Zeile | Befund | Fix. Schluss: "Technischer Review, kein Penetrationstest."
