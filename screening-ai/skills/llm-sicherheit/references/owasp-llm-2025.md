# OWASP Top 10 for LLM Applications 2025 – Prüfpunkte im Code

| Nr. | Risiko | Im Code prüfen |
| --- | --- | --- |
| LLM01 | Prompt Injection (direkt und indirekt über Dokumente, Webseiten, Mails) | Nutzereingaben und fremde Inhalte getrennt vom System-Prompt, als Daten gekennzeichnet; keine Aktion allein auf Grund fremder Inhalte |
| LLM02 | Offenlegung sensibler Informationen | Personenbezogene Daten oder Secrets in Prompts, Logs, Trainingsdaten; Ausgabefilter |
| LLM03 | Lieferkette | Herkunft von Modellen und Adaptern (Hugging Face), Pickle-Dateien, Versionen gepinnt |
| LLM04 | Daten- und Modellvergiftung | Herkunft von Trainings- und RAG-Daten, Schreibrechte auf Vektordatenbank |
| LLM05 | Unsichere Ausgabeverarbeitung | Ausgabe nie ungeprüft in eval, Shell, SQL, innerHTML; Escaping, Schema-Validierung |
| LLM06 | Übermäßige Handlungsfähigkeit (Excessive Agency) | Werkzeuge mit minimalen Rechten, keine unnötigen Schreib- oder Löschfunktionen, Bestätigung durch Menschen |
| LLM07 | Leck des System-Prompts | Keine Secrets, Zugangsdaten oder Berechtigungslogik im System-Prompt |
| LLM08 | Schwächen bei Vektoren und Embeddings | Mandantentrennung im Vektorspeicher, Berechtigungsfilter beim Abruf |
| LLM09 | Fehlinformation | Quellenangaben, Hinweis auf Unsicherheit, menschliche Prüfung bei wichtigen Entscheidungen |
| LLM10 | Unbegrenzter Verbrauch | Rate Limits, max_tokens, Budgets je Nutzer, Timeouts |
