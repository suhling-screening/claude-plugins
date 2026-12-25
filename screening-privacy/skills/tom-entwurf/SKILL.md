---
description: Leitet aus Code, Konfiguration und Infrastruktur einen Entwurf der technischen und organisatorischen Maßnahmen (TOMs) nach Art. 32 DSGVO ab und zeigt Lücken mit konkreten Fixes. Nutzen bei "TOMs", "technische und organisatorische Maßnahmen", "Art. 32", Sicherheitsnachweis für Kunden oder als Anlage zum AV-Vertrag.
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, LS
---

**Einstellungen:** Frage zu Beginn einmal kurz nach dem Rechtsraum (DE, AT, CH oder DACH), falls er nicht schon genannt ist; ohne Antwort gilt DE. Den Verantwortlichen und den Datenschutzbeauftragten übernimmst du aus dem Gespräch; sonst setzt du die Platzhalter [Verantwortlichen eintragen] und [Datenschutzbeauftragten eintragen oder nicht benannt]. Berichte schreibst du in den Ordner docs/datenschutz im Projekt. Nenne getroffene Annahmen im Bericht.

# Entwurf TOMs nach Art. 32 DSGVO

**Rechtsraum:** der gewählte Rechtsraum. Lies zuerst `../../vorlagen/rechtsraeume.md` (vom Ordner dieses Skills aus) und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Verantwortlicher: der Verantwortliche (siehe Einstellungen)

## Ablauf

1. Gliederung aus `references/tom-katalog.md` verwenden (Schutzziele nach Art. 32 Abs. 1 lit. b, ergänzt um das Standard-Datenschutzmodell).
2. Für jede Maßnahme im Code und in der Infrastruktur **Belege suchen**, zum Beispiel:
   - Verschlüsselung: TLS-Konfiguration, HSTS, Verschlüsselung at rest (DB, Buckets, Volumes), Feldverschlüsselung.
   - Zugriffskontrolle: Authentifizierung, MFA, Rollen und Rechte, Middleware für Autorisierung, Least Privilege in IAM-Policies.
   - Passwörter: Hash-Verfahren (bcrypt, scrypt, Argon2 = gut; MD5, SHA-1, ungesalzen = Lücke).
   - Protokollierung: Audit-Logs für Zugriffe auf personenbezogene Daten, Log-Aufbewahrung, keine PII in Logs.
   - Verfügbarkeit: Backups, Restore-Tests, Redundanz, Rate Limiting.
   - Pseudonymisierung und Datenminimierung: IDs statt Klardaten, IP-Kürzung, Löschjobs.
   - Trennung: Mandantentrennung, getrennte Umgebungen, keine Produktivdaten in Test.
   - Secrets: keine Secrets im Repo, Secret-Manager, Rotation.
   - Belastbarkeit und Überprüfung: Abhängigkeits-Scans, Tests, CI-Prüfungen, Pentests (organisatorisch erfragen).
3. Jede Maßnahme einstufen: **umgesetzt (Beleg)**, **teilweise**, **nicht gefunden**, **organisatorisch, beim Verantwortlichen erfragen**. Nichts als umgesetzt markieren, wofür es keinen Beleg gibt.

## Ergebnis

Schreibe `docs/datenschutz/tom-entwurf.md`:

1. Kurzfazit mit Anzahl umgesetzt / teilweise / fehlend.
2. Je Schutzziel eine Tabelle: Maßnahme | Status | Beleg (Datei:Zeile oder Konfiguration) | Empfehlung.
3. **Top-5-Lücken** priorisiert nach Risiko für Betroffene, jeweils mit konkretem Umsetzungsvorschlag im Stack des Projekts.
4. Liste organisatorischer Fragen an den Verantwortlichen.
5. Hinweisblock aus `../../vorlagen/hinweis.md` (vom Ordner dieses Skills aus).

Die Datei ist als Anlage für AV-Verträge gedacht: neutrale, sachliche Sprache, keine internen Hostnamen oder Secrets übernehmen.
