# suhling screening compliance – Die Compliance-Eule

**Compliance beginnt im Quellcode.** Ein Plugin für Claude Code von suhling tooling.

Die Compliance-Eule prüft die Pflichten, die man im Code nachsehen kann und die oft zu Abmahnungen führen. Sie sagt dir in verständlichen Worten, was fehlt, und schlägt die Änderung gleich vor.

## Was sie für dich tut

- **Barrierefreiheit:** Prüft deine Website oder App nach WCAG 2.1 AA, wie es das Barrierefreiheitsstärkungsgesetz (DE) und das Barrierefreiheitsgesetz (AT) seit Juni 2025 verlangen, und schreibt die Erklärung zur Barrierefreiheit als Entwurf.
- **Open-Source-Lizenzen:** Findet GPL, AGPL und unbekannte Lizenzen in deinen Abhängigkeiten, bevor ein Kunde oder Käufer fragt, und erstellt die Lizenzliste.
- **Online-Handel:** Prüft Impressum, Bestellbutton, Kündigungsbutton, Widerrufsbutton und Preisangaben und findet veraltete Links auf die abgeschaltete EU-Streitschlichtungsplattform.
- **Schaut bei jeder Änderung mit.**
- **Kennt drei Länder:** Deutschland, Österreich und die Schweiz.

## Befehle

| Befehl | Was passiert |
| --- | --- |
| `/screening-compliance:audit` | Komplettes Compliance-Screening mit Bericht |
| `/screening-compliance:barrierefreiheit` | Barrierefreiheit nach WCAG, BFSG, BaFG |
| `/screening-compliance:lizenzen` | Open-Source-Lizenzen und Lizenzliste |
| `/screening-compliance:online-handel` | Pflichten im Onlineshop und bei Abos |
| `/screening-compliance:compliance-review` | Review einer Änderung vor dem Merge |

## Installation

```
/plugin marketplace add suhling-screening/claude-plugins
/plugin install screening-compliance@suhling-screening
```

Der Scanner arbeitet lokal ohne Netzwerk.

**Wichtig:** Technische Prüfung, keine Rechtsberatung. Pflichttexte bitte rechtlich prüfen lassen.

Lizenz: MIT · suhling tooling GmbH
