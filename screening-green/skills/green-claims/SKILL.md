---
description: Prüft Umweltaussagen auf Website, in der App und in Marketingtexten im Repo ("klimaneutral", "grün", "CO2-neutral", eigene Siegel) auf Greenwashing-Risiken nach der Richtlinie 2024/825 (ab 27.9.2026) und dem UWG und schlägt belegbare Formulierungen vor. Nutzen bei "Greenwashing", "klimaneutral", "Umweltaussage", "Green Claims", "nachhaltig werben".
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/green) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Umweltaussagen (Green Claims)

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rahmen.md` für Normen, Methoden und Rechtslage. Bei DACH Unterschiede je Land ausweisen.

1. Im Repo nach Umweltaussagen suchen (Texte, Übersetzungsdateien, Markdown, Templates): klimaneutral, CO2-neutral, klimapositiv, grün, umweltfreundlich, nachhaltig, öko, eco, green, carbon neutral, net zero, Siegel- und Logodateien.
2. Jede Aussage einordnen: allgemein (ab 27.9.2026 verboten, wenn keine anerkannte hervorragende Umweltleistung), auf Kompensation gestützt (verboten bei Produktaussagen), konkret und belegbar (zulässig mit Beleg), Zukunftsaussage (nur mit überprüfbarem Umsetzungsplan), Siegel (nur mit Zertifizierungssystem oder staatlich).
3. Belegbare Alternativen formulieren, z. B. "Unsere Server laufen in der Region X mit einem Strommix von etwa Y gCO2e/kWh (Quelle, Jahr)" statt "grünes Hosting". Belege aus den anderen Skills (SCI, Infrastruktur) heranziehen.

## Ergebnis
`${user_config.ausgabe_ordner}/green-claims.md`: Tabelle Fundstelle | Aussage | Einordnung | Risiko | Vorschlag | nötiger Beleg. Hinweisblock anhängen und ausdrücklich auf rechtliche Prüfung hinweisen.
