---
description: Prüft Onlineshops, Abo-Dienste und Buchungsstrecken im Code auf Pflichten im Online-Handel – Impressum, Bestellbutton, Kündigungsbutton (§ 312k BGB), Widerrufsbutton (RL 2023/2673), Preisangaben, Widerrufsbelehrung, veraltete OS-Plattform-Links. Nutzen bei "Onlineshop prüfen", "Kündigungsbutton", "Impressum", "Bestellbutton", "Abmahnung vermeiden", "E-Commerce Pflichten".
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/compliance) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Pflichten im Online-Handel

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. Scan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/compliance_scan.py" "$ARGUMENTS" --modus handel`.
2. Geschäftsmodell aus dem Code ableiten: Verkauf an Verbraucher oder nur B2B, Einmalkauf oder Abo, digitale Inhalte.
3. Die Checkliste `references/handel-checkliste.md` durchgehen. Für jede Pflicht: im Code umgesetzt (Datei), fehlt, oder nicht anwendbar.
4. Besonders prüfen: Bestellstrecke (letzter Button-Text, Zusammenfassung vor Bestellung), Abo-Kündigung ohne Login-Hürde, Widerrufsfunktion, Streichpreise mit 30-Tage-Tiefstpreis, Verlinkung der OS-Plattform entfernen.
5. Konkrete Code-Vorschläge (Button-Texte, Kündigungsseite, Widerrufsformular).

## Ergebnis
`${user_config.ausgabe_ordner}/online-handel.md`: Geschäftsmodell, Tabelle Pflicht | Norm | Stand | Fundstelle | Maßnahme, Abmahnrisiken zuerst. Hinweisblock anhängen.
