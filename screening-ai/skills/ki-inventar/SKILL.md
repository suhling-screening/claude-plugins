---
description: Erstellt ein Inventar aller KI-Komponenten im Code – LLM-APIs (OpenAI, Claude, Gemini, Mistral), lokale Modelle, ML-Bibliotheken, Modelldateien, Prompts, Vektordatenbanken – mit Anbieter, Zweck, Datenfluss und Region. Nutzen bei "KI-Inventar", "welche KI nutzen wir", "AI Act Bestandsaufnahme" oder als erster Schritt jeder KI-Prüfung.
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/ai) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# KI-Inventar

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende Normen, Fristen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. Scan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/ai_scan.py" "$ARGUMENTS"`.
2. Für jede gefundene Komponente im Code nachlesen: **Zweck** (was macht die KI hier, für wen), **Eingaben** (welche Daten gehen hinein, personenbezogen?), **Ausgaben** (wer sieht sie, werden Entscheidungen über Menschen getroffen?), **Anbieter und Region** (Konfiguration, Endpunkt, Umgebungsvariablen), **Modell und Version**, **Mensch im Prozess** (wird die Ausgabe geprüft?).
3. Falsche Treffer aussortieren (z. B. das Wort "assistant" ohne KI).
4. Eigene Modelle (Modelldateien, Trainingscode) gesondert ausweisen: dann ist die Organisation eher **Anbieter**.

## Ergebnis
`${user_config.ausgabe_ordner}/ki-inventar.md`: Kurzfazit, Tabelle Nr. | KI-System/Funktion | Anbieter/Modell | Zweck | Eingabedaten (personenbezogen ja/nein) | Ausgabe/Entscheidung | Region | Mensch prüft | Fundstellen, offene Fragen an den Fachbereich. Hinweisblock aus `${CLAUDE_PLUGIN_ROOT}/vorlagen/hinweis.md` anhängen.
