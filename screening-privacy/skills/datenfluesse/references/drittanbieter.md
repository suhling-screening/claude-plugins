# Einordnung von Drittanbietern und Drittlandtransfers

Stand der Vorlage: Dezember 2026. Angemessenheitsbeschlüsse und DPF-Zertifizierungen vor Verwendung prüfen:
- Liste der Angemessenheitsbeschlüsse der EU-Kommission
- DPF-Liste: dataprivacyframework.gov (Zertifizierung des konkreten Unternehmens prüfen)

## Prüfreihenfolge für jeden Empfänger

1. Verarbeitet der Empfänger Daten im Auftrag (Art. 28) oder für eigene Zwecke? Analyse-, Werbe- und Social-Plugins nutzen Daten oft auch selbst: gemeinsame Verantwortlichkeit (Art. 26) prüfen.
2. Wo wird verarbeitet? Region in Konfiguration, Vertrag und Unterauftragsverarbeiterliste.
3. Drittland? Dann Rechtsgrundlage für den Transfer (Art. 45 Angemessenheit, Art. 46 Garantien, Art. 49 Ausnahmen) als Prüfpunkt.
4. Zugriff auf Endgeräte? Dann § 25 TDDDG: Einwilligung, außer unbedingt erforderlich für den ausdrücklich gewünschten Dienst.

## Typische Befunde

| Befund | Empfehlung |
| --- | --- |
| Google Fonts per CDN | Lokal hosten (LG München I, 3 O 17493/20) |
| Analytics ohne Consent-Steuerung | Erst nach Einwilligung laden oder cookielose, selbst gehostete Lösung |
| Error-Tracking mit vollen Request-Daten | PII-Scrubbing aktivieren, IP nicht senden, EU-Region |
| LLM-API mit Nutzereingaben | AVV/DPA, Zero-Data-Retention prüfen, Eingaben minimieren oder pseudonymisieren |
| E-Mail-Versanddienst in den USA | AVV, DPF-Zertifizierung oder SCC prüfen |
| YouTube/Maps-Einbettung | Zwei-Klick-Lösung oder datenschutzfreundlicher Modus |
