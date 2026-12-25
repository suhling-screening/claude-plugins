---
description: Erstellt aus dem Code einen Entwurf der technischen Dokumentation nach Anhang IV KI-Verordnung bzw. eine Systemkarte für ein KI-System – Zweck, Architektur, Modelle, Daten, Tests, menschliche Aufsicht, Risiken, Protokollierung. Nutzen bei "technische Dokumentation", "Anhang IV", "Model Card", "Systemkarte", "KI-Dokumentation".
argument-hint: "[KI-System oder Pfad]"
allowed-tools: Read, Grep, Glob, Write, Bash(python3 *), Bash(git log *)
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, organisation = [Organisation eintragen], ausgabe_ordner = docs/ai) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Technische Dokumentation (Anhang IV) – Entwurf

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsrahmen.md` und verwende Normen, Fristen und Behörden dieses Rechtsraums. Bei DACH Unterschiede je Land ausweisen.

Für Hochrisiko-Systeme ist Anhang IV Pflicht, für alle anderen ist dieselbe Gliederung als Systemkarte empfehlenswert (Nachweis für Kunden, ISO 42001).

Gliederung (mit Inhalten aus Code, Konfiguration, README, Tests, Git-Historie füllen; Lücken als **[offen]** markieren):
1. Allgemeine Beschreibung: Zweck, Anbieter, Version, Zusammenspiel mit Hard- und Software, Einsatzumgebung, Gebrauchsanweisung.
2. Entwicklung: Methoden, verwendete Modelle und Drittkomponenten (mit Version), Architektur (Mermaid-Diagramm), Rechenressourcen.
3. Daten: Trainings-, Validierungs- und Testdaten (Herkunft, Umfang, Bereinigung, Kennzeichnung), bei API-Modellen Verweis auf den Modellanbieter.
4. Menschliche Aufsicht: Maßnahmen nach Art. 14, Eingriffs- und Abbruchmöglichkeiten im Code.
5. Leistung: Metriken, Tests, bekannte Grenzen, Verzerrungen (Bias), Robustheit, Cybersicherheit.
6. Risikomanagement nach Art. 9: wesentliche Risiken und Maßnahmen.
7. Änderungen über den Lebenszyklus (aus Git-Historie), Protokollierung (Art. 12), Marktbeobachtung.

## Ergebnis
`${user_config.ausgabe_ordner}/technische-dokumentation.md` und eine Liste der offenen Punkte. Hinweisblock anhängen.
