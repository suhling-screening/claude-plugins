---
description: Prüft LLM-Anwendungen auf die OWASP Top 10 for LLM Applications 2025 – Prompt Injection, Datenabfluss, unsichere Ausgabeverarbeitung, zu weitreichende Werkzeugrechte, System-Prompt-Leaks, RAG-Schwächen, Kostenmissbrauch. Nutzen bei "Prompt Injection", "LLM-Sicherheit", "Agent sicher", "RAG Sicherheit", "OWASP LLM".
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/ai) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# LLM-Sicherheit nach OWASP Top 10 for LLM 2025

1. Scan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/ai_scan.py" "$ARGUMENTS"`, besonders die Hinweise zu Prompt-Injection und ungeprüfter Ausgabe.
2. Jeden LLM-Aufruf im Code nachverfolgen: Woher kommen Eingaben (Nutzer, Dokumente, Webseiten, E-Mails)? Was passiert mit der Ausgabe (angezeigt, gespeichert, als Code oder SQL ausgeführt, an Werkzeuge übergeben)?
3. Nach `references/owasp-llm-2025.md` prüfen.
4. Fixes vorschlagen: Eingaben trennen und kennzeichnen, Ausgaben validieren und escapen, Werkzeuge mit minimalen Rechten und Bestätigung bei kritischen Aktionen, keine Secrets im System-Prompt, Rate Limits und Token-Budgets, RAG-Dokumente nach Berechtigung filtern.

## Ergebnis
`${user_config.ausgabe_ordner}/llm-sicherheit.md`: Datenfluss je LLM-Aufruf, Tabelle Schwere | LLM-Risiko | Datei:Zeile | Befund | Fix. Hinweisblock anhängen.
