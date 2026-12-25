# suhling screening

<img src="assets/logo-suhling-tooling.png" alt="suhling tooling" width="320">

**Datenschutz beginnt im Quellcode.** KI-gestützte Prüfungen für Claude Code von suhling tooling.

| Ordner | Plugin | Stand |
| --- | --- | --- |
| [screening-privacy](screening-privacy/README.md) | Die Datenschutz-Eule: DSGVO, BDSG, österr. DSG, revDSG | 0.4.0, installierbar |
| [screening-security](screening-security/README.md) | ISO 27001, NIS-2, Cyber Resilience Act | 0.1.0, installierbar |
| [screening-ai](screening-ai/README.md) | KI-Verordnung, ISO 42001 | 0.1.0, installierbar |
| [screening-compliance](screening-compliance/README.md) | Barrierefreiheit, Open-Source-Lizenzen, Online-Handel | 0.1.0, installierbar |
| [screening-green](screening-green/README.md) | Nachhaltigkeit von Software | 0.1.0, installierbar |

## Installation

Starten Sie im Terminal Claude Code mit `claude`. Geben Sie dann **in Claude Code** die folgenden Befehle ein, jeden einzeln mit Enter. Befehle mit „/“ am Anfang funktionieren nicht direkt im Terminal.

```
/plugin marketplace add suhling-screening/claude-plugins
/plugin install screening-privacy@suhling-screening
/plugin install screening-security@suhling-screening
/plugin install screening-ai@suhling-screening
/plugin install screening-compliance@suhling-screening
/plugin install screening-green@suhling-screening
```

**Einstellungen:** Jede Eule fragt nach Rechtsraum (DE, AT, CH oder DACH), Organisation und Ausgabeordner. Sie können die Werte gleich bei der Installation im Terminal setzen, zum Beispiel für Österreich:

```
claude plugin install screening-compliance@suhling-screening --config rechtsraum=AT --config organisation="Muster GmbH, Wien"
```

Fehlt eine Einstellung, fragt die Eule beim ersten Lauf nach dem Rechtsraum und nimmt sonst DE.

Jede Eule hat einen Befehl `audit`, der alles auf einmal prüft, z. B. `/screening-security:audit`. Alle Scanner arbeiten lokal ohne Netzwerk. Technische Prüfungen, keine Rechtsberatung.
