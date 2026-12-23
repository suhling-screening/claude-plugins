# ISO/IEC 27001:2022 Anhang A, Kapitel 8 (technologische Maßnahmen) – Belege im Code

| Control | Titel (sinngemäß) | Typische Belege im Projekt |
| --- | --- | --- |
| 8.1 | Endgeräte | MDM-Hinweise, meist organisatorisch |
| 8.2 | Privilegierte Zugriffsrechte | Rollenmodell, Admin-Routen geschützt, IAM-Policies im IaC |
| 8.3 | Beschränkung des Informationszugangs | Autorisierungsprüfungen, Mandantentrennung |
| 8.4 | Zugriff auf Quellcode | Branch-Schutz, CODEOWNERS, Repo-Rechte |
| 8.5 | Sichere Authentifizierung | MFA, Passwort-Hashing, Session-Handling |
| 8.6 | Kapazitätsmanagement | Autoscaling, Limits, Monitoring |
| 8.7 | Schutz vor Schadsoftware | Upload-Scan, Container-Scan |
| 8.8 | Management technischer Schwachstellen | Dependabot/Renovate, Audit in CI, Patch-Prozess |
| 8.9 | Konfigurationsmanagement | IaC, gehärtete Basis-Images, keine Standardpasswörter |
| 8.10 | Löschung von Informationen | Löschroutinen, TTL, Aufbewahrungsregeln |
| 8.11 | Datenmaskierung | Pseudonymisierung, Maskierung in Logs und Testdaten |
| 8.12 | Verhinderung von Datenabfluss | DLP, Egress-Regeln, keine Secrets in Logs |
| 8.13 | Datensicherung | Backup-Jobs, Restore-Tests |
| 8.14 | Redundanz | Mehrere Zonen, Replikation |
| 8.15 | Protokollierung | Audit-Logs, zentrale Logs, Aufbewahrung |
| 8.16 | Überwachung | Alarme, Anomalieerkennung, SIEM-Anbindung |
| 8.17 | Uhrensynchronisation | NTP, UTC in Logs |
| 8.18 | Privilegierte Hilfsprogramme | Admin-Werkzeuge eingeschränkt |
| 8.19 | Software-Installation auf Systemen | Unveränderliche Images, gesperrte Paketquellen |
| 8.20 | Netzwerksicherheit | Netzwerkrichtlinien, Security Groups, keine offenen Admin-Ports |
| 8.21 | Sicherheit von Netzwerkdiensten | TLS-Konfiguration, API-Gateway |
| 8.22 | Netzwerktrennung | Getrennte Umgebungen und Subnetze |
| 8.23 | Webfilterung | meist organisatorisch |
| 8.24 | Kryptografie | Verschlüsselung at rest und in transit, Schlüsselverwaltung |
| 8.25 | Sicherer Entwicklungslebenszyklus | Richtlinie, Reviews, Security-Gates in CI |
| 8.26 | Anforderungen an Anwendungssicherheit | Sicherheitsanforderungen dokumentiert |
| 8.27 | Sichere Architektur und Technik | Bedrohungsmodell, Prinzipien dokumentiert |
| 8.28 | Sichere Programmierung | Linter, SAST, Review-Pflicht |
| 8.29 | Sicherheitstests | Security-Tests, DAST, Pentest-Berichte |
| 8.30 | Ausgelagerte Entwicklung | Verträge, Reviews externer Beiträge |
| 8.31 | Trennung von Umgebungen | dev/test/prod getrennt, keine Produktivdaten in Test |
| 8.32 | Änderungsmanagement | PR-Pflicht, Freigaben, Changelog |
| 8.33 | Testdaten | Synthetische oder anonymisierte Testdaten |
| 8.34 | Schutz bei Audits | Audit-Zugänge nur lesend |
