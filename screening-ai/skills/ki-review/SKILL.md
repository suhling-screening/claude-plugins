---
description: KI-Review einer Code-Änderung – neue KI-Anbieter oder Modelle, personenbezogene Daten im Prompt, Prompt Injection, ungeprüfte Modellausgaben, fehlender Chatbot-Hinweis, neue Hochrisiko-Zwecke. Nutzen vor einem Merge, wenn Änderungen KI-Funktionen berühren.
argument-hint: "[Basis-Branch oder Commit-Bereich]"
allowed-tools: Read, Grep, Glob, Bash(git diff *), Bash(git log *), Bash(git status *), Bash(git merge-base *), Bash(python3 *)
---

# KI-Review einer Änderung

1. Änderung bestimmen (`$ARGUMENTS` oder Diff gegen `main`/`master`).
2. Prüfen: neuer Anbieter oder neues Modell (Inventar aktualisieren, AVV/Region), neue Eingabedaten im Prompt (personenbezogen?), Trennung von Nutzereingaben, Ausgabeverarbeitung, Werkzeugrechte von Agenten, neuer Einsatzzweck mit Hochrisiko-Bezug (Anhang III), Transparenzhinweis, Logging von Prompts.
3. Nur belegte Befunde.

## Ergebnis (im Chat)
Urteil in einem Satz, Tabelle Schwere | Datei:Zeile | Befund | Fix, Hinweis falls KI-Inventar oder Risikoklasse aktualisiert werden müssen. Schluss: "Technischer Review, keine Rechtsberatung."
