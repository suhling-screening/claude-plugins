---
description: Prüft, ob ein Unternehmen voraussichtlich unter NIS-2 fällt (DE NIS2UmsuCG/BSIG, AT NISG 2026, CH ISG), und gleicht die zehn Risikomanagement-Maßnahmen nach Art. 21 mit dem ab, was im Code und in der Infrastruktur belegt ist. Nutzen bei "NIS-2", "NIS2", "BSIG", "NISG", "betroffen", "Registrierung BSI".
argument-hint: "[Branche, Mitarbeiterzahl, Umsatz – optional]"
allowed-tools: Read, Grep, Glob, Write
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/security) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# NIS-2-Check

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende die Normen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

## Teil 1: Betroffenheit (Vorprüfung)
1. Fehlende Angaben beim Nutzer erfragen: Branche (Anhang I/II NIS-2-RL bzw. Anlagen zum BSIG), Mitarbeiterzahl, Jahresumsatz, Bilanzsumme, Sitz, Sonderfälle (DNS, TLD, Cloud, Rechenzentrum, Managed Service Provider, Vertrauensdienste – unabhängig von der Größe).
2. Schwellen (Größenkriterien EU-KMU-Empfehlung): **wichtige Einrichtung** ab 50 Beschäftigten oder mehr als 10 Mio. € Umsatz und Bilanzsumme; **besonders wichtige/wesentliche Einrichtung** ab 250 Beschäftigten oder mehr als 50 Mio. € Umsatz und mehr als 43 Mio. € Bilanzsumme in Anhang-I-Sektoren. Ergebnis als Einschätzung mit Begründung, nie als feste Aussage.
3. Für CH: NIS-2 gilt nicht. Prüfen, ob das Unternehmen eine kritische Infrastruktur nach ISG ist (Meldepflicht Cyberangriffe innerhalb 24 h an das BACS).
4. Indirekte Betroffenheit nennen: Lieferanten von NIS-2-Einrichtungen bekommen vertragliche Sicherheitsanforderungen (Art. 21 lit. d).

## Teil 2: Maßnahmen nach Art. 21
Die zehn Maßnahmen a) bis j) aus `vorlagen/rechtsrahmen.md` durchgehen. Für jede: Belege im Projekt (Backup-Jobs, MFA, Verschlüsselung, Schwachstellenmanagement, Logging, Incident-Runbooks) oder Lücke. Bei Bedarf die Skills `code-sicherheit`, `abhaengigkeiten` und `iso27001-check` einbeziehen.

## Ergebnis
`${user_config.ausgabe_ordner}/nis2-check.md`: Einschätzung der Betroffenheit mit Begründung und offenen Fragen, Tabelle Maßnahme | Beleg | Lücke | Empfehlung, Fristen und Behörde für den Rechtsraum, Pflichten der Geschäftsleitung. Hinweisblock anhängen.
