# suhling screening privacy – Die Datenschutz-Eule

**Datenschutz beginnt im Quellcode.** Ein Plugin für Claude Code von suhling tooling.

Die Datenschutz-Eule schaut sich deine Software an und sagt dir in verständlichen Worten, wo personenbezogene Daten stecken und was du tun solltest. Sie arbeitet direkt in Claude Code, du musst keine Fragebögen ausfüllen.

## Was sie für dich tut

- **Findet persönliche Daten:** Namen, E-Mails, IP-Adressen, Gesundheitsdaten und mehr, auch versteckt in Logs und Testdaten.
- **Zeigt, wohin Daten fließen:** Google Analytics, Fonts, Fehler-Tracking, KI-Dienste, Cookies und ob Daten in die USA gehen.
- **Schreibt Entwürfe für deine Pflichtunterlagen:** Verarbeitungsverzeichnis, technische und organisatorische Maßnahmen (TOMs), Prüfung, ob eine Datenschutz-Folgenabschätzung nötig ist.
- **Prüft Verträge mit Dienstleistern:** gleicht AV-Verträge mit den gesetzlichen Pflichtpunkten ab und zeigt, was fehlt.
- **Schaut bei jeder Änderung mit:** Bevor neuer Code live geht, meldet sie neue Datenschutzrisiken.
- **Kennt drei Länder:** Deutschland (DSGVO, BDSG, TDDDG), Österreich (DSGVO, DSG, TKG 2021) und die Schweiz (revDSG, DSV, FMG).

## So startest du

`/screening-privacy:audit` prüft das ganze Projekt und legt einen Bericht mit Ampel und Maßnahmenplan an.

Alle Befehle:

| Befehl | Zweck | Ergebnis |
| --- | --- | --- |
| `/screening-privacy:pii-scan [pfad]` | Personenbezogene Daten im Code finden, Art.-9-Daten hervorheben | `pii-scan.md` |
| `/screening-privacy:datenfluesse [pfad]` | Empfänger, Drittanbieter, Drittlandtransfers, Cookies (§ 25 TDDDG) | `datenfluesse.md` mit Diagramm |
| `/screening-privacy:vvt-entwurf` | Entwurf Verzeichnis von Verarbeitungstätigkeiten (Art. 30) | `vvt-entwurf.md` |
| `/screening-privacy:tom-entwurf` | TOMs nach Art. 32 aus Code und Infrastruktur, mit Lücken | `tom-entwurf.md` |
| `/screening-privacy:avv-check <vertrag>` | AV-Vertrag gegen Art. 28 Abs. 3 prüfen | `avv-check-<anbieter>.md` |
| `/screening-privacy:dsfa-check [feature]` | Schwellwertanalyse: ist eine DSFA nötig? | `dsfa-schwellwert.md` |
| `/screening-privacy:privacy-review [range]` | Privacy-by-Design-Review eines Diffs | Antwort im Chat |
| `/screening-privacy:audit [pfad]` | Alles nacheinander plus Gesamtbericht | `audit-bericht.md` |

Claude nutzt die Prüfungen auch von selbst, wenn eine Frage passt (außer `audit`, das nur per Befehl startet). Der Agent `datenschutz-reviewer` prüft Änderungen eigenständig.

## Installation

```
/plugin marketplace add suhling-screening/claude-plugins
/plugin install screening-privacy@suhling-screening
```

Beim Aktivieren fragt Claude Code vier Einstellungen ab: Rechtsraum (DE, AT, CH oder DACH), Verantwortlicher, Datenschutzbeauftragter und Ausgabeordner (Standard `docs/datenschutz`). Ändern mit `/plugin configure screening-privacy@suhling-screening`.

**Wichtig:** Die Eule liefert technische Analysen und Entwürfe, keine Rechtsberatung. Die Ergebnisse sollte dein Datenschutzbeauftragter prüfen.

## Datenschutz des Plugins selbst

- Der Musterscan läuft lokal mit der eingebauten Suche von Claude Code (Muster in `skills/pii-scan/references/suchmuster.md`), ohne Programme und ohne Netzwerkzugriff.
- Das Plugin enthält keine Hooks und keine MCP-Server und sendet keine Daten an suhling tooling.
- Der Code wird wie jede Claude-Code-Sitzung von Claude verarbeitet; dafür gelten die Bedingungen Ihres Anthropic-Vertrags.

## Grenzen

Der Scan arbeitet mit Mustern und findet nicht jede Verarbeitung. Rechtliche Bewertungen (Rechtsgrundlage, Interessenabwägung, Zulässigkeit von Drittlandtransfers, DSFA-Pflicht) werden als Prüfpunkte markiert und nicht entschieden.

## Lizenz

MIT, siehe `LICENSE`. Keine Gewähr für Vollständigkeit und Richtigkeit der Ergebnisse.
