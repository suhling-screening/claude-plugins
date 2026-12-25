---
description: Prüft die Transparenzpflichten nach Art. 50 KI-Verordnung im Code – Chatbot-Hinweis, Kennzeichnung KI-generierter Bilder, Videos, Audio und Texte (Wasserzeichen, Metadaten, C2PA), Deepfakes – und schlägt konkrete Umsetzungen vor. Nutzen bei "Transparenz", "Art. 50", "KI kennzeichnen", "Chatbot-Hinweis", "Wasserzeichen".
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/ai) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Transparenzpflichten (Art. 50)

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende Normen, Fristen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. KI-Inventar heranziehen oder `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/ai_scan.py" "$ARGUMENTS"` ausführen.
2. Für jede Stelle, an der Menschen mit KI interagieren oder KI-Inhalte sehen, prüfen:
   - **Chatbot/Assistent:** Gibt es vor oder bei der ersten Interaktion einen klaren Hinweis "Sie sprechen mit einer KI"? Wo im Frontend?
   - **Generierte Medien:** Werden Bilder, Audio, Video maschinenlesbar markiert (C2PA-Manifest, IPTC `digitalSourceType=trainedAlgorithmicMedia`, Wasserzeichen des Anbieters)? Gehen Metadaten beim Speichern oder Komprimieren verloren?
   - **Generierte Texte für die Öffentlichkeit** (Blog, News, Social Media): Gibt es eine redaktionelle Kontrolle oder einen Hinweis?
   - **Deepfakes:** Werden reale Personen, Orte, Ereignisse nachgeahmt? Dann Offenlegung.
3. Konkrete Code-Vorschläge im Stil des Projekts machen (z. B. Hinweis-Komponente, Metadaten beim Upload setzen).

## Ergebnis
`${user_config.ausgabe_ordner}/ki-transparenz.md`: Tabelle Stelle (Datei) | Pflicht (Art. 50 Abs.) | Stand | Maßnahme, Frist (2.8.2026, Schonfrist Abs. 2 bis 2.12.2026). Hinweisblock anhängen.
