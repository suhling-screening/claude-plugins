---
description: Leitet aus Code, Konfiguration und Infrastruktur einen Entwurf der technischen und organisatorischen Maßnahmen (TOMs) nach Art. 32 DSGVO ab und zeigt Lücken mit konkreten Fixes. Nutzen bei "TOMs", "technische und organisatorische Maßnahmen", "Art. 32", Sicherheitsnachweis für Kunden oder als Anlage zum AV-Vertrag.
argument-hint: "[Pfad]"
allowed-tools: Read, Grep, Glob, Write
---

**Einstellungen:** Ist ein Wert oben leer oder steht dort noch der unersetzte Platzhalter mit „user_config“, nimm die Standardwerte (rechtsraum = DE, verantwortlicher = [Verantwortlichen eintragen], dsb_kontakt = [Datenschutzbeauftragten eintragen oder 'nicht benannt'], ausgabe_ordner = docs/datenschutz) und nenne das im Bericht unter „Annahmen“. Den Rechtsraum fragst du in diesem Fall einmal kurz nach, bevor du loslegst; ohne Antwort gilt DE.

# Entwurf TOMs nach Art. 32 DSGVO

**Rechtsraum:** ${user_config.rechtsraum}. Lies zuerst `${CLAUDE_PLUGIN_ROOT}/vorlagen/rechtsraeume.md` und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

Verantwortlicher: ${user_config.verantwortlicher}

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

Schreibe `${user_config.ausgabe_ordner}/tom-entwurf.md`:

1. Kurzfazit mit Anzahl umgesetzt / teilweise / fehlend.
2. Je Schutzziel eine Tabelle: Maßnahme | Status | Beleg (Datei:Zeile oder Konfiguration) | Empfehlung.
3. **Top-5-Lücken** priorisiert nach Risiko für Betroffene, jeweils mit konkretem Umsetzungsvorschlag im Stack des Projekts.
4. Liste organisatorischer Fragen an den Verantwortlichen.
5. Hinweisblock aus `${CLAUDE_PLUGIN_ROOT}/vorlagen/hinweis.md`.

Die Datei ist als Anlage für AV-Verträge gedacht: neutrale, sachliche Sprache, keine internen Hostnamen oder Secrets übernehmen.
