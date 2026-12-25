---
description: Privacy-by-Design-Review einer Code-Änderung (Diff, Branch, Pull Request) nach Art. 25 DSGVO - neue personenbezogene Felder, Logs, Drittanbieter, Löschung, Zugriffsrechte. Nutzen bei "Datenschutz-Review", "Privacy Review", vor einem Merge oder wenn Änderungen personenbezogene Daten berühren.
argument-hint: "[Basis-Branch oder Commit-Bereich, Standard: Änderungen gegenüber main]"
allowed-tools: Read, Grep, Glob, LS
---

**Einstellungen:** Frage zu Beginn einmal kurz nach dem Rechtsraum (DE, AT, CH oder DACH), falls er nicht schon genannt ist; ohne Antwort gilt DE. Den Verantwortlichen und den Datenschutzbeauftragten übernimmst du aus dem Gespräch; sonst setzt du die Platzhalter [Verantwortlichen eintragen] und [Datenschutzbeauftragten eintragen oder nicht benannt]. Berichte schreibst du in den Ordner docs/datenschutz im Projekt. Nenne getroffene Annahmen im Bericht.

# Privacy-by-Design-Review einer Änderung

**Rechtsraum:** der gewählte Rechtsraum. Lies zuerst `../../vorlagen/rechtsraeume.md` (vom Ordner dieses Skills aus) und wende Begriffe, Normen und Pflichten dieses Rechtsraums an. Die DSGVO-Verweise in diesen Anweisungen gelten für DE und AT; für CH die Entsprechung aus der Tabelle nehmen. Bei DACH Unterschiede je Land ausweisen.

## Ablauf

1. Änderung bestimmen: Nimm die Dateien oder den Ausschnitt, den die Nutzerin oder der Nutzer nennt oder in den Chat einfügt. Ist nichts genannt, frage einmal kurz, welche Dateien oder welche Änderung geprüft werden sollen.
2. Jede geänderte Datei auf diese Fragen prüfen:
   - **Neue Daten:** Werden neue personenbezogene Felder erhoben oder gespeichert? Ist jedes davon für den Zweck nötig (Datenminimierung, Art. 5 Abs. 1 lit. c)?
   - **Besondere Kategorien:** Kommen Art.-9-Daten hinzu?
   - **Logs und Fehler:** Landen personenbezogene Daten in Logs, Fehlermeldungen, Analytics-Events oder Exceptions?
   - **Neue Empfänger:** Neue Abhängigkeit, API, SDK, Skript oder Einbettung, die Daten nach außen sendet?
   - **Endgeräte:** Neue Cookies, Local Storage, Tracking ohne Einwilligung (§ 25 TDDDG)?
   - **Zugriff:** Sind neue Endpunkte authentifiziert und autorisiert? Kann ein Nutzer Daten anderer sehen (IDOR)?
   - **Speicherbegrenzung:** Gibt es für neue Daten eine Löschung oder TTL?
   - **Betroffenenrechte:** Sind neue Daten in Auskunft (Art. 15), Export (Art. 20) und Löschung (Art. 17) enthalten?
   - **Voreinstellungen:** Sind neue Optionen datenschutzfreundlich voreingestellt (Art. 25 Abs. 2)?
3. Nur echte Befunde melden, jeweils mit Datei:Zeile und einem konkreten Fix im Code-Stil des Projekts.

## Ergebnis

Antworte im Chat (keine Datei, außer der Nutzer will eine):

- Ein Satz Urteil: **ohne Datenschutzbefund**, **mit Hinweisen** oder **mit blockierenden Befunden**.
- Befunde sortiert nach Schwere: Schwere | Datei:Zeile | Befund | Fix.
- Prüfpunkte für den Datenschutzbeauftragten, falls sich etwas an VVT, Datenschutzerklärung oder AVV ändern muss.
- Eine Zeile: "Technischer Review, keine Rechtsberatung."

**Genauigkeit:** Jede Aussage im Bericht muss sich auf eine eigene Fundstelle (Datei:Zeile) stützen. Übernimm keine Befunde aus anderen Berichten, ohne sie selbst nachzuprüfen. Zähle alle Zahlen der Zusammenfassung (z. B. hoch/mittel/niedrig) aus der Befundtabelle aus und prüfe vor dem Speichern, dass sie übereinstimmen. **Schweregrade** (immer genau diese drei): hoch = ausnutzbar oder klarer Rechtsverstoß mit Außenwirkung (z. B. Zugangsdaten im Code, SQL-Injection, Art.-9-Daten ungeschützt, Tracking ohne Einwilligung); mittel = Pflicht verletzt oder Risiko, aber begrenzt oder intern (z. B. personenbezogene Daten im Log, fehlender Hinweis, unpräzise Version); niedrig = Verbesserung oder guter Brauch ohne akutes Risiko. Kein „kritisch“ verwenden.
