# suhling screening green – Die Grüne Eule

**Nachhaltigkeit beginnt im Quellcode.** Ein Plugin für Claude Code von suhling tooling.

Die Grüne Eule zeigt dir, wo deine Software unnötig Strom, Rechenleistung und Daten verbraucht, und wie du das änderst. Fast immer sinken dabei auch deine Cloud-Kosten. Außerdem schützt sie dich vor Greenwashing-Aussagen, die ab September 2026 verboten sind.

## Was sie für dich tut

- **Findet Energiefresser im Code:** ständiges Abfragen, doppelte Datenbankzugriffe, fehlendes Caching, unnötige KI-Aufrufe.
- **Prüft deine Cloud:** Region und Strommix, zu große Server, Testumgebungen, die nachts durchlaufen, Speicher ohne Löschregeln.
- **Wiegt deine Website:** große Bilder, Videos, Schriften und Skripte, mit CO2-Schätzung je Seitenaufruf.
- **Berechnet die SCI-Kennzahl** nach ISO/IEC 21031 als nachvollziehbare Schätzung.
- **Prüft Umweltaussagen** wie "klimaneutral" oder "grünes Hosting" und schlägt belegbare Formulierungen vor.
- **Schaut bei jeder Änderung mit.**

## Befehle

| Befehl | Was passiert |
| --- | --- |
| `/screening-green:audit` | Komplettes Nachhaltigkeits-Screening mit Bericht |
| `/screening-green:energie-hotspots` | Energiefresser im Code |
| `/screening-green:infrastruktur` | Cloud, Region, Server, Speicher |
| `/screening-green:web-gewicht` | Seitengewicht und CO2 je Seitenaufruf |
| `/screening-green:sci-kennzahl` | Software Carbon Intensity (ISO/IEC 21031) |
| `/screening-green:green-claims` | Umweltaussagen auf Greenwashing prüfen |
| `/screening-green:green-review` | Review einer Änderung vor dem Merge |

## Installation

```
/plugin marketplace add suhling-screening/claude-plugins
/plugin install screening-green@suhling-screening
```

Der Scanner arbeitet lokal ohne Netzwerk.

**Wichtig:** Alle Werte sind Schätzungen, keine Messung, keine Zertifizierung und keine Rechtsberatung.

Lizenz: MIT · suhling tooling GmbH
