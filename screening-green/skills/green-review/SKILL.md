---
description: Nachhaltigkeits-Review einer Code-Änderung – neues Polling, neue große Abhängigkeiten oder Assets, zusätzliche KI-Aufrufe, größere Instanzen, neue Regionen. Nutzen vor einem Merge.
argument-hint: "[Basis-Branch oder Commit-Bereich]"
allowed-tools: Read, Grep, Glob, Bash(git diff *), Bash(git log *), Bash(git status *), Bash(git merge-base *), Bash(python3 *)
---

# Nachhaltigkeits-Review einer Änderung

1. Änderung bestimmen (`$ARGUMENTS` oder Diff gegen `main`/`master`), auch Größe neuer Binärdateien (`git diff --stat`).
2. Prüfen: neue Schleifen mit Abfragen, Polling, fehlendes Caching, neue KI-Aufrufe und Modellwahl, neue große Pakete, neue Bilder und Videos, Änderungen an Instanzgrößen, Replikas, Regionen, Cron-Häufigkeit.
3. Nur belegte Befunde mit grober Wirkung.

## Ergebnis (im Chat)
Urteil in einem Satz, Tabelle Wirkung | Datei:Zeile | Befund | Vorschlag. Schluss: "Schätzung, keine Messung."
