# OWASP Top 10 (2021) – Prüfliste für Code-Reviews

| Nr. | Kategorie | Im Code prüfen |
| --- | --- | --- |
| A01 | Broken Access Control | Jeder Endpunkt prüft Rolle und Besitz der Ressource (IDOR), Deny by Default, keine Rechte aus Client-Daten, CORS eng, Verzeichnislisten aus |
| A02 | Cryptographic Failures | TLS überall, HSTS, keine eigenen Krypto-Algorithmen, Passwörter mit Argon2id/bcrypt/scrypt, keine MD5/SHA1 für Sicherheit, Schlüssel nicht im Code |
| A03 | Injection | Parametrisierte Abfragen/ORM, kein eval, Shell-Aufrufe ohne Benutzereingabe, Output-Encoding gegen XSS, Template-Autoescape an |
| A04 | Insecure Design | Rate Limits, Missbrauchsfälle bedacht, Geschäftslogik serverseitig, Bedrohungsmodell vorhanden |
| A05 | Security Misconfiguration | Debug aus, Standardpasswörter weg, Sicherheits-Header (CSP, X-Content-Type-Options, Referrer-Policy, frame-ancestors), Fehlerseiten ohne Stacktrace, Container nicht als root |
| A06 | Vulnerable Components | Lockdatei vorhanden, Abhängigkeiten aktuell, Audit in CI (siehe Skill `abhaengigkeiten`) |
| A07 | Identification and Authentication Failures | MFA möglich, Brute-Force-Schutz, sichere Session-Cookies (HttpOnly, Secure, SameSite), Session-Ablauf, Passwort-Reset sicher |
| A08 | Software and Data Integrity Failures | Keine unsichere Deserialisierung, signierte Updates, CI/CD-Pipeline geschützt, Subresource Integrity für CDN-Skripte |
| A09 | Logging and Monitoring Failures | Anmeldungen, Rechtefehler, Admin-Aktionen geloggt, keine Secrets oder Passwörter in Logs, Alarmierung |
| A10 | SSRF | Ausgehende Anfragen mit Benutzer-URLs nur gegen Allowlist, interne Adressen (169.254.169.254, localhost) blockiert |

Für Web-APIs zusätzlich OWASP API Security Top 10 (2023) beachten: BOLA, Broken Authentication, BOPLA, Unrestricted Resource Consumption, BFLA.
