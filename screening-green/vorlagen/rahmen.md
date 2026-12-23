# Rahmen Green Software DACH (Stand 23.12.2026, vor Nutzung prüfen)

## Methoden und Normen
- **SCI – Software Carbon Intensity, ISO/IEC 21031:2024** (Green Software Foundation): SCI = ((E × I) + M) je R. E = Energie in kWh, I = CO2-Intensität des Stroms in gCO2e/kWh (ortsbezogen, Region und Zeit), M = anteilige graue Emissionen der Hardware, R = funktionale Einheit (z. B. je Nutzer, je API-Aufruf, je Seitenaufruf). Ökostromzertifikate dürfen E × I nicht senken.
- **W3C Web Sustainability Guidelines (WSG)**: Leitlinien für UX, Webentwicklung, Hosting, Geschäftsstrategie (Entwurf, Stand prüfen).
- **Sustainable Web Design Model** (Green Web Foundation / Wholegrain): Schätzung CO2 je Seitenaufruf aus übertragenen Daten. Werkzeug: CO2.js.
- **Blauer Engel für Software (DE-UZ 215)**: Kriterien für ressourcen- und energieeffiziente Softwareprodukte (Messung im Referenzszenario, Abwärtskompatibilität, Nutzerautonomie, Offenheit der Datenformate).
- **Green Software Patterns** der Green Software Foundation.
- **GHG Protocol**: Scope 2 (eingekaufter Strom), Scope 3 Kategorie 1 (Cloud-Dienste) und 11 (Nutzung verkaufter Produkte).

## Recht
| | DE | AT | CH |
| --- | --- | --- | --- |
| Umweltaussagen gegenüber Verbrauchern | Richtlinie (EU) 2024/825 (Empowering Consumers): ab 27.9.2026 verboten sind u. a. allgemeine Umweltaussagen ohne anerkannte hervorragende Umweltleistung ("klimaneutral", "grün", "umweltfreundlich"), Klimaneutralität durch Kompensation, eigene Nachhaltigkeitssiegel ohne Zertifizierungssystem. Umsetzung im UWG (Stand prüfen) | Umsetzung im UWG (Stand prüfen) | gilt nicht; Art. 3 Abs. 1 lit. b UWG (irreführende Angaben), Swiss-Fair-Trade-Grundsätze |
| Green-Claims-Richtlinie | Verfahren ausgesetzt (Kommission kündigte im Juni 2025 Rücknahme an), Stand prüfen | wie DE | – |
| Nachhaltigkeitsberichte | CSRD und ESRS E1 (Klima), Anwendungsbereich durch den Omnibus I stark eingeschränkt, Stand prüfen | wie DE | Art. 964a ff. OR (große Unternehmen) |
| Rechenzentren | Energieeffizienzgesetz (EnEfG): Pflichten für Rechenzentren ab 300 kW (PUE, Abwärme, Ökostrom) | EU-Delegierte VO 2024/1364 (Berichtspflicht Rechenzentren ab 500 kW) | – |

## Faustregeln (grob, nur zur Priorisierung)
- Der Strommix einer Cloud-Region schwankt je nach Land um ein Vielfaches (z. B. Nordeuropa, Frankreich, Schweiz niedrig; Polen, Teile der USA hoch). Aktuelle Werte: Electricity Maps, Ember, Cloud Carbon Footprint, Angaben des Anbieters (Azure Emissions Impact Dashboard, AWS Customer Carbon Footprint Tool, Google Carbon Footprint).
- Datenübertragung, Bilder und Videos dominieren das Web-Gewicht; Bilder in WebP/AVIF sparen meist 25–50 %.
- Nicht genutzte Umgebungen (Test, Staging nachts und am Wochenende) sind oft die größte und einfachste Einsparung.
- Ein Aufruf eines großen Sprachmodells braucht ein Vielfaches einer klassischen Datenbankabfrage; Caching, kleinere Modelle und Batch-Verarbeitung sparen Energie und Kosten.
