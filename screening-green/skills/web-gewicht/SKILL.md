---
description: Schätzt das Gewicht von Webseiten (Bilder, Videos, Schriften, JavaScript, CSS, Drittanbieter-Skripte) und den CO2-Ausstoß je Seitenaufruf nach dem Sustainable Web Design Model und prüft die W3C Web Sustainability Guidelines. Nutzen bei "Website CO2", "Seitengewicht", "Web Sustainability", "WSG", "Website nachhaltig".
argument-hint: "[Pfad oder lokale URL]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(npx lighthouse *), Bash(which *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/green) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Web-Gewicht

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rahmen.md` für Normen, Methoden und Rechtslage. Bei DACH Unterschiede je Land ausweisen.

1. Scan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/green_scan.py" "$ARGUMENTS"` (Abschnitt `assets`).
2. Assets bewerten: große Bilder (über 300 KB), alte Formate (PNG/JPG statt WebP/AVIF), fehlendes Lazy Loading, responsive Bilder (srcset), Videos mit Autoplay, Anzahl Schriftdateien und -schnitte, große Bundles, Drittanbieter-Skripte (Tracking, Chat-Widgets, Videos).
3. Läuft die Seite lokal und ist Lighthouse verfügbar, einen Lauf anbieten und die übertragene Datenmenge verwenden. Sonst das Gewicht aus den Build-Dateien schätzen und das klar sagen.
4. CO2 je Seitenaufruf nur als Schätzung mit Methode (Sustainable Web Design Model, CO2.js) angeben; ohne gemessene Übertragungsmenge keine Zahl erfinden, sondern die Spanne begründen.
5. W3C-WSG-Punkte prüfen, die im Code sichtbar sind: dunkler Modus, Reduzierung von Animationen (`prefers-reduced-motion`), Caching, Komprimierung, grünes Hosting (The Green Web Foundation).

## Ergebnis
`${user_config.ausgabe_ordner}/web-gewicht.md`: Gewicht nach Typ, größte Dateien, Schätzung CO2 je Aufruf mit Methode, Maßnahmen mit Einsparpotenzial. Hinweisblock anhängen.
