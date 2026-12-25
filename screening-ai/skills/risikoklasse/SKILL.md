---
description: Ordnet jedes KI-System nach der KI-Verordnung ein – verboten (Art. 5), hochriskant (Anhang I/III), transparenzpflichtig (Art. 50) oder minimal – und bestimmt die Rolle (Anbieter, Betreiber) mit den daraus folgenden Pflichten und Fristen. Nutzen bei "Risikoklasse", "Hochrisiko", "AI Act Einstufung", "verbotene KI", "sind wir Anbieter".
argument-hint: "[KI-System oder Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/ai) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Risikoklasse nach der KI-Verordnung

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende Normen, Fristen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

Grundlage: das KI-Inventar (Skill `ki-inventar`). Fehlt es, zuerst erstellen.

Für jedes KI-System anhand `references/einstufung.md`:
1. **Ist es ein KI-System** im Sinne von Art. 3 Nr. 1 (maschinengestützt, gewisse Autonomie, leitet aus Eingaben Ausgaben ab)? Reine Regeln ohne Lernen oder Inferenz meist nicht.
2. **Verboten?** Art. 5 durchgehen. Bei Treffer sofort hervorheben.
3. **Hochrisiko?** Anhang I (Sicherheitsbauteil eines regulierten Produkts) oder Anhang III (Bereich). Ausnahme nach Art. 6 Abs. 3 prüfen (nur vorbereitende oder eng begrenzte Aufgabe, kein Profiling).
4. **Transparenzpflichtig?** Art. 50 (Chatbot, synthetische Inhalte, Deepfakes, Emotionserkennung, biometrische Kategorisierung).
5. **Rolle** bestimmen und Pflichten zuordnen, mit Frist aus dem Rechtsrahmen.
6. Fehlen Angaben zum Einsatzzweck, nicht raten, sondern als Frage aufnehmen.

## Ergebnis
`${user_config.ausgabe_ordner}/ki-risikoklasse.md`: Tabelle KI-System | KI-System ja/nein | Art. 5 | Hochrisiko (Anhang, Nr.) | Art. 50 | Rolle | wichtigste Pflichten | ab wann, Begründung je System, offene Fragen. Hinweisblock anhängen.
