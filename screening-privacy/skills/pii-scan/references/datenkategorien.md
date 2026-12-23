# Datenkategorien für die Einordnung

| Kategorie | Beispiele | Rechtsrahmen | Hinweis |
| --- | --- | --- | --- |
| Stammdaten | Name, Anrede, Geburtsdatum | Art. 6 DSGVO | Standard |
| Kontaktdaten | E-Mail, Telefon, Anschrift | Art. 6 DSGVO | Werbung: § 7 UWG beachten |
| Vertrags- und Zahlungsdaten | Bestellungen, IBAN, Kartendaten | Art. 6 Abs. 1 lit. b DSGVO | PCI DSS bei Kartendaten |
| Online-Kennungen | IP-Adresse, Cookie-ID, Geräte-ID, User-Agent | Art. 4 Nr. 1 DSGVO, § 25 TDDDG | EuGH C-582/14 (Breyer): IP-Adressen sind personenbezogen |
| Standortdaten | GPS, Geolocation | Art. 6 DSGVO | Bewegungsprofile: DSFA prüfen |
| Zugangsdaten | Passwort, Token, Sicherheitsfragen | Art. 32 DSGVO | Nur gehasht (bcrypt, scrypt, Argon2) |
| Beschäftigtendaten | Personalnummer, Arbeitszeit, Leistung | § 26 BDSG, Art. 88 DSGVO | Betriebsrat (§ 87 Abs. 1 Nr. 6 BetrVG) bei Überwachung |
| Bild- und Tondaten | Fotos, Video, Sprachaufnahmen | Art. 6 DSGVO, KUG | Biometrische Auswertung = Art. 9 |
| Besondere Kategorien | Gesundheit, Biometrie zur Identifizierung, Genetik, Religion, ethnische Herkunft, politische Meinung, Gewerkschaft, Sexualleben | Art. 9 DSGVO | Verarbeitungsverbot mit Ausnahmen; fast immer DSFA prüfen |
| Strafrechtliche Daten | Vorstrafen, Führungszeugnis | Art. 10 DSGVO | Nur unter behördlicher Aufsicht oder gesetzlicher Erlaubnis |
| Daten von Kindern | Altersangaben unter 16 | Art. 8 DSGVO | Einwilligung der Eltern bei Diensten der Informationsgesellschaft |
