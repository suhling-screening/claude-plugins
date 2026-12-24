# suhling screening security – Die Sicherheits-Eule

**Sicherheit beginnt im Quellcode.** Ein Plugin für Claude Code von suhling tooling.

Die Sicherheits-Eule schaut sich deine Software an und zeigt in verständlichen Worten, wo Angreifer ansetzen könnten und was du dagegen tun kannst. Sie liefert dir außerdem Nachweise für ISO 27001, NIS-2 und den Cyber Resilience Act.

## Was sie für dich tut

- **Findet Passwörter und Schlüssel im Code**, auch in der Git-Historie, und sagt dir, wie du sie austauschst.
- **Findet typische Sicherheitslücken** nach OWASP Top 10: SQL-Injection, XSS, schwache Verschlüsselung, offene Konfiguration.
- **Prüft deine Abhängigkeiten** und erstellt eine Stückliste (SBOM), wie sie der Cyber Resilience Act verlangt.
- **Zeichnet ein Bedrohungsmodell** nach STRIDE mit Diagramm.
- **Gleicht ISO 27001 Anhang A** mit deinem Code ab und zeigt, welche Nachweise fehlen.
- **Prüft NIS-2 und den Cyber Resilience Act:** Bist du betroffen, und was fehlt noch?
- **Schaut bei jeder Änderung mit**, bevor neuer Code live geht.
- **Kennt drei Länder:** Deutschland (NIS2UmsuCG, BSIG), Österreich (NISG 2026) und die Schweiz (ISG).

## Befehle

| Befehl | Was passiert |
| --- | --- |
| `/screening-security:audit` | Komplettes Sicherheits-Screening mit Bericht, Ampel und Maßnahmenplan |
| `/screening-security:secrets-scan` | Passwörter, API-Schlüssel und Tokens finden |
| `/screening-security:code-sicherheit` | Sicherheitslücken nach OWASP Top 10 |
| `/screening-security:abhaengigkeiten` | Abhängigkeiten, Schwachstellen, SBOM |
| `/screening-security:bedrohungsmodell` | Bedrohungsmodell nach STRIDE |
| `/screening-security:iso27001-check` | ISO 27001 Anhang A, technische Controls |
| `/screening-security:nis2-check` | NIS-2-Betroffenheit und Maßnahmen |
| `/screening-security:cra-check` | Cyber Resilience Act |
| `/screening-security:security-review` | Review einer Änderung vor dem Merge |

Der Agent `sicherheits-reviewer` prüft Änderungen eigenständig.

## Installation

```
/plugin marketplace add suhling-screening/claude-plugins
/plugin install screening-security@suhling-screening
```

## Datenschutz und Netzwerk

Der eingebaute Scanner arbeitet lokal ohne Netzwerk. Nur wenn du Audit-Werkzeuge wie osv-scanner oder trivy installiert hast, fragen diese öffentliche Schwachstellendatenbanken mit Paketnamen ab. Darauf weist die Eule vorher hin.

**Wichtig:** Die Eule liefert eine technische Prüfung, keinen Penetrationstest, keine Zertifizierung und keine Rechtsberatung.

Lizenz: MIT · suhling tooling GmbH
