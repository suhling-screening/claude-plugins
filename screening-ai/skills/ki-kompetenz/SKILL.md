---
description: Erstellt einen Plan für KI-Kompetenz nach Art. 4 KI-Verordnung – wer im Unternehmen welche KI nutzt, welches Wissen nötig ist, Schulungsinhalte, Nachweis und eine KI-Nutzungsrichtlinie als Entwurf. Nutzen bei "KI-Kompetenz", "Art. 4", "KI-Schulung", "KI-Richtlinie", "AI Literacy".
argument-hint: "[Rollen oder Abteilungen – optional]"
allowed-tools: Read, Grep, Glob, Write
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/ai) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# KI-Kompetenz (Art. 4) und KI-Richtlinie

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende Normen, Fristen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. Rollen erfragen oder aus dem KI-Inventar ableiten: Entwicklung, Fachbereich, Geschäftsleitung, Kundendienst, Personal.
2. Je Rolle Lernziele: Grundlagen und Grenzen von KI, Halluzinationen, Datenschutz und Vertraulichkeit (keine Kundendaten in private Tools), Urheberrecht, Prompt Injection, Kennzeichnungspflichten, Eskalationsweg.
3. Entwurf einer **KI-Nutzungsrichtlinie**: erlaubte Werkzeuge, verbotene Daten, Prüfpflicht vor Veröffentlichung, Kennzeichnung, Ansprechpartner, Meldung von Vorfällen.
4. Nachweis: Schulungsplan mit Dauer und Turnus, Teilnahmeliste.

## Ergebnis
`${user_config.ausgabe_ordner}/ki-kompetenz.md` (Plan) und `${user_config.ausgabe_ordner}/ki-richtlinie-entwurf.md`. Hinweisblock anhängen.
