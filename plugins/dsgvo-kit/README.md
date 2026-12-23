# DSGVO-Kit für Claude Code

Ein Plugin von **suhling tooling**, das Datenschutz dort prüft, wo er entsteht: im Code. Für Deutschland (DSGVO, BDSG, TDDDG), Österreich (DSGVO, DSG, TKG 2021) und die Schweiz (revDSG, DSV, FMG).

> Das Plugin erstellt technische Analysen und Entwürfe. Es ist keine Rechtsberatung und ersetzt nicht die Prüfung durch den Datenschutzbeauftragten oder eine fachkundige Beratung.

## Was es kann

| Befehl | Zweck | Ergebnis |
| --- | --- | --- |
| `/dsgvo-kit:pii-scan [pfad]` | Personenbezogene Daten im Code finden, Art.-9-Daten hervorheben | `pii-scan.md` |
| `/dsgvo-kit:datenfluesse [pfad]` | Empfänger, Drittanbieter, Drittlandtransfers, Cookies (§ 25 TDDDG) | `datenfluesse.md` mit Diagramm |
| `/dsgvo-kit:vvt-entwurf` | Entwurf Verzeichnis von Verarbeitungstätigkeiten (Art. 30) | `vvt-entwurf.md` |
| `/dsgvo-kit:tom-entwurf` | TOMs nach Art. 32 aus Code und Infrastruktur, mit Lücken | `tom-entwurf.md` |
| `/dsgvo-kit:avv-check <vertrag>` | AV-Vertrag gegen Art. 28 Abs. 3 prüfen | `avv-check-<anbieter>.md` |
| `/dsgvo-kit:dsfa-check [feature]` | Schwellwertanalyse: ist eine DSFA nötig? | `dsfa-schwellwert.md` |
| `/dsgvo-kit:privacy-review [range]` | Privacy-by-Design-Review eines Diffs | Antwort im Chat |
| `/dsgvo-kit:audit [pfad]` | Alles nacheinander plus Gesamtbericht | `audit-bericht.md` |

Claude nutzt die Skills auch von selbst, wenn eine Frage passt (außer `audit`, das nur per Befehl startet). Der Agent `datenschutz-reviewer` prüft Änderungen eigenständig.

## Installation

```
/plugin marketplace add sta-ps/suhling-tooling-plugins
/plugin install dsgvo-kit@suhling-tooling
```

Lokal testen ohne Marketplace:

```
claude --plugin-dir ./plugins/dsgvo-kit
```

Beim Aktivieren fragt Claude Code vier Einstellungen ab: Rechtsraum (DE, AT, CH oder DACH), Verantwortlicher, Datenschutzbeauftragter und Ausgabeordner (Standard `docs/datenschutz`). Ändern mit `/plugin configure dsgvo-kit@suhling-tooling`.

## Datenschutz des Plugins selbst

- Der Musterscan (`skills/pii-scan/scripts/pii_scan.py`) läuft lokal, nur mit der Python-Standardbibliothek, ohne Netzwerkzugriff.
- Das Plugin enthält keine Hooks und keine MCP-Server und sendet keine Daten an suhling tooling.
- Der Code wird wie jede Claude-Code-Sitzung von Claude verarbeitet; dafür gelten die Bedingungen Ihres Anthropic-Vertrags.

## Grenzen

Der Scan arbeitet mit Mustern und findet nicht jede Verarbeitung. Rechtliche Bewertungen (Rechtsgrundlage, Interessenabwägung, Zulässigkeit von Drittlandtransfers, DSFA-Pflicht) werden als Prüfpunkte markiert und nicht entschieden.

## Lizenz

MIT, siehe `LICENSE`. Keine Gewähr für Vollständigkeit und Richtigkeit der Ergebnisse.
