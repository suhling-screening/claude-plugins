# Rechtsrahmen Informationssicherheit DACH (Stand 23.12.2026, vor Nutzung prüfen)

| Thema | DE | AT | CH |
| --- | --- | --- | --- |
| NIS-2-Umsetzung | NIS2UmsuCG, neues BSIG, in Kraft seit 6.12.2025 | NISG 2026 (vom Bundesrat am 18.12.2025 beschlossen, Inkrafttreten laut Gesetz am Monatsersten nach Kundmachung) | Keine NIS-2-Pflicht. Informationssicherheitsgesetz (ISG): Meldepflicht für Cyberangriffe bei kritischen Infrastrukturen seit 1.4.2025 |
| Behörde | BSI | Bundesamt für Cybersicherheit (BMI) | Bundesamt für Cybersicherheit (BACS) |
| Registrierung | Beim BSI über das BSI-Portal (Frist für Bestandsunternehmen lief bis Frühjahr/Sommer 2026, Stand prüfen) | Innerhalb von 3 Monaten ab Inkrafttreten bei der Cybersicherheitsbehörde | entfällt |
| Meldefristen erhebliche Vorfälle | 24 h Erstmeldung, 72 h Meldung, 1 Monat Abschluss | 24 h / 72 h / 1 Monat | 24 h nach Entdeckung (ISG) |
| Haftung Leitung | Geschäftsleitung billigt und überwacht Maßnahmen, Schulungspflicht (§ 38 BSIG) | Leitungsorgane verantwortlich, Schulungspflicht | – |
| Cyber Resilience Act (EU 2024/2847) | gilt unmittelbar | gilt unmittelbar | gilt nicht direkt, aber für Produkte auf dem EU-Markt |
| CRA-Meldepflichten | ab 11.9.2026 | ab 11.9.2026 | bei Vertrieb in die EU |
| CRA voll anwendbar | ab 11.12.2027 | ab 11.12.2027 | bei Vertrieb in die EU |
| Standards | ISO/IEC 27001:2022, BSI IT-Grundschutz, BSI TR-03183 (CRA-Anforderungen) | ISO/IEC 27001:2022 | ISO/IEC 27001:2022, IKT-Minimalstandard des Bundes |

## NIS-2 Risikomanagement (Art. 21 Abs. 2 NIS-2-RL, in DE § 30 BSIG)
a) Risikoanalyse und Sicherheitskonzepte · b) Bewältigung von Sicherheitsvorfällen · c) Betriebskontinuität, Backup, Krisenmanagement · d) Sicherheit der Lieferkette · e) Sicherheit bei Erwerb, Entwicklung und Wartung, Schwachstellenmanagement · f) Bewertung der Wirksamkeit · g) Cyberhygiene und Schulungen · h) Kryptografie und Verschlüsselung · i) Personal, Zugriffskontrolle, Asset-Management · j) MFA, gesicherte Kommunikation, Notfallkommunikation.

## CRA-Kernpflichten für Hersteller (Anhang I)
Keine bekannten ausnutzbaren Schwachstellen bei Inverkehrbringen · sichere Standardkonfiguration · Sicherheitsupdates für den Supportzeitraum (in der Regel mindestens 5 Jahre) · Schutz vor unbefugtem Zugriff · Vertraulichkeit und Integrität · Datenminimierung · Protokollierung · SBOM · Schwachstellenmanagement mit Meldestelle (CVD-Policy) · Meldung aktiv ausgenutzter Schwachstellen und schwerer Vorfälle an ENISA/CSIRT: 24 h Frühwarnung, 72 h Meldung, Abschlussbericht 14 Tage nach Abhilfe (Schwachstelle) bzw. 1 Monat (Vorfall).
Ausnahmen: reine SaaS ohne Produktbezug fällt grundsätzlich nicht unter den CRA (aber ggf. NIS-2); nicht kommerzielle Open Source ist ausgenommen; für Open-Source-Verwalter (Steward) gelten leichtere Pflichten.

Quellen: usd.de (NIS2UmsuCG in Kraft 6.12.2025), KPMG Österreich (NISG 2026), CMS (CRA-Meldepflichten ab 11.9.2026). Fristen vor Verwendung tagesaktuell prüfen.
