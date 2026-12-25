---
description: Prüft Webseiten, Web-Apps und Onlineshops im Quellcode auf Barrierefreiheit nach WCAG 2.1 AA, BFSG (DE), BaFG (AT) und BehiG (CH) – Alternativtexte, Tastaturbedienung, Labels, Kontraste, Fokus, Sprache – und schreibt eine Erklärung zur Barrierefreiheit als Entwurf. Nutzen bei "Barrierefreiheit", "BFSG", "WCAG", "accessibility", "a11y", "Screenreader".
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(npx @axe-core/cli *), Bash(npx pa11y *), Bash(npx lighthouse *), Bash(which *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/compliance) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Barrierefreiheit

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

1. **Betroffenheit klären:** Bietet die Organisation Verbrauchern eine Dienstleistung im elektronischen Geschäftsverkehr an (Shop, Buchung, Konto)? Kleinstunternehmen-Ausnahme? Wenn unklar, als Frage aufnehmen und trotzdem prüfen.
2. Statischer Scan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/compliance_scan.py" "$ARGUMENTS" --modus a11y`.
3. Treffer im Kontext bewerten (z. B. Bild ist dekorativ und hat `alt=""` über eine Komponente; Label kommt über `<label for>`). Komponentenbibliotheken (Button, Icon, Modal) gezielt lesen, weil ein Fehler dort überall wirkt.
4. Was statisch nicht geht, gezielt prüfen: Farbkontraste in Design-Tokens/CSS (4,5:1 Text, 3:1 große Schrift und UI), Überschriftenhierarchie, Landmarks, Fehlermeldungen in Formularen, Modals (Fokusfalle, Escape), Skip-Link, Untertitel bei Videos.
5. Läuft die App lokal und ist axe, pa11y oder Lighthouse verfügbar, dem Nutzer einen Lauf anbieten (nichts ohne Rückfrage installieren).
6. Eine **Erklärung zur Barrierefreiheit** als Entwurf schreiben (Stand der Vereinbarkeit, nicht barrierefreie Inhalte, Kontakt, Marktüberwachungsstelle).

## Ergebnis
`${user_config.ausgabe_ordner}/barrierefreiheit.md`: Betroffenheit, Tabelle Schwere | WCAG-Kriterium | Datei:Zeile | Befund | Fix, Prüfpunkte für manuelle Tests, dann `${user_config.ausgabe_ordner}/erklaerung-barrierefreiheit-entwurf.md`. Hinweisblock aus `${CLAUDE_PLUGIN_ROOT}/vorlagen/hinweis.md` anhängen.
