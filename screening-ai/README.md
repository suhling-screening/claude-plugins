# suhling screening ai – Die KI-Eule

**KI-Verantwortung beginnt im Quellcode.** Ein Plugin für Claude Code von suhling tooling.

Die KI-Eule findet jede KI in deiner Software und sagt dir in verständlichen Worten, was die KI-Verordnung (EU AI Act) davon verlangt und bis wann. Sie prüft außerdem, ob deine KI-Funktionen sicher gebaut sind.

## Was sie für dich tut

- **Findet jede KI im Code:** ChatGPT, Claude, Gemini, Mistral, lokale Modelle, Gesichtserkennung, Chatbots, Bildgeneratoren.
- **Ordnet sie nach der KI-Verordnung ein:** verboten, hochriskant, transparenzpflichtig oder unkritisch, und ob du Anbieter oder Betreiber bist.
- **Prüft die Kennzeichnung:** Chatbot-Hinweis, Wasserzeichen für KI-Bilder, Hinweis bei Deepfakes.
- **Prüft die Sicherheit deiner KI** nach OWASP Top 10 for LLM: Prompt Injection, Datenabfluss, Agenten mit zu vielen Rechten.
- **Schreibt Entwürfe:** technische Dokumentation nach Anhang IV, KI-Richtlinie, Schulungsplan für KI-Kompetenz.
- **Zeigt den Weg zu ISO 42001.**
- **Kennt die neuen Fristen** nach dem Digital Omnibus und die Lage in Deutschland, Österreich und der Schweiz.

## Befehle

| Befehl | Was passiert |
| --- | --- |
| `/screening-ai:audit` | Komplettes KI-Screening mit Bericht und Maßnahmenplan |
| `/screening-ai:ki-inventar` | Alle KI-Komponenten im Code finden |
| `/screening-ai:risikoklasse` | Einstufung nach KI-Verordnung und Rolle |
| `/screening-ai:transparenz` | Kennzeichnungspflichten nach Art. 50 |
| `/screening-ai:llm-sicherheit` | OWASP Top 10 for LLM |
| `/screening-ai:technische-doku` | Technische Dokumentation (Anhang IV) als Entwurf |
| `/screening-ai:ki-kompetenz` | Schulungsplan und KI-Richtlinie (Art. 4) |
| `/screening-ai:iso42001-check` | Lückenanalyse ISO/IEC 42001 |
| `/screening-ai:ki-review` | Review einer Änderung vor dem Merge |

Der Agent `ki-reviewer` prüft Änderungen eigenständig.

## Installation

```
/plugin marketplace add suhling-screening/claude-plugins
/plugin install screening-ai@suhling-screening
```

Der Scanner arbeitet lokal ohne Netzwerk.

**Wichtig:** Die Eule liefert eine technische Einschätzung, keine Rechtsberatung.

Lizenz: MIT · suhling tooling GmbH
