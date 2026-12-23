---
description: Compliance-Review einer Code-Änderung – neue Abhängigkeiten mit riskanter Lizenz, Barrierefreiheitsfehler in neuen Komponenten, geänderte Bestell- oder Kündigungsstrecken. Nutzen vor einem Merge, wenn Frontend, Checkout oder Abhängigkeiten geändert wurden.
argument-hint: "[Basis-Branch oder Commit-Bereich]"
allowed-tools: Read, Grep, Glob, Bash(git diff *), Bash(git log *), Bash(git status *), Bash(git merge-base *), Bash(python3 *)
---

# Compliance-Review einer Änderung

1. Änderung bestimmen (`$ARGUMENTS` oder Diff gegen `main`/`master`).
2. Neue Abhängigkeiten: Lizenz bestimmen (Paketangabe lesen), Copyleft oder unbekannt melden.
3. Geänderte Markup-Dateien: Kriterien aus dem Skill `barrierefreiheit` (Alternativtext, Label, Tastatur, Fokus).
4. Bestell-, Abo-, Kündigungs- oder Preislogik geändert: Checkliste des Skills `online-handel` für die betroffenen Punkte.

## Ergebnis (im Chat)
Urteil in einem Satz, Tabelle Schwere | Datei:Zeile | Befund | Fix. Schluss: "Technischer Review, keine Rechtsberatung."
