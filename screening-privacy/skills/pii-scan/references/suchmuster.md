# Suchmuster für den PII-Scan

Diese Muster mit dem Werkzeug Grep durchsuchen (Groß-/Kleinschreibung ignorieren, außer bei Werten). Ordner wie `node_modules`, `vendor`, `dist`, `build`, `.git`, `.venv` sowie `*.min.js`, `*.map` und Lockdateien auslassen. Treffer in Pfaden mit test, spec, fixture, seed, mock oder sample gesondert ausweisen: dort sind echte Daten ein Risiko.

Jeder Treffer ist ein Hinweis, keine Gewissheit, und muss im Kontext gelesen werden.

## Feldnamen und Bezeichner

| Kategorie | Art. 9/10 | Muster (Regex) |
|---|---|---|
| Name |  | `\b(first_?name\|last_?name\|full_?name\|surname\|given_?name\|vorname\|nachname\|familienname)\b` |
| Kontakt: E-Mail |  | `\b(e_?mail(_?address)?\|email_?adresse)\b` |
| Kontakt: Telefon |  | `\b(phone(_?number)?\|mobile\|telefon(nummer)?\|handy(nummer)?\|tel_?nr)\b` |
| Anschrift |  | `\b(street\|address_?line\|postal_?code\|zip_?code\|plz\|strasse\|straße\|hausnummer\|wohnort\|anschrift)\b` |
| Geburtsdatum/Alter |  | `\b(birth_?date\|date_?of_?birth\|dob\|birthday\|geburtsdatum\|geburtstag)\b` |
| Identifikationsnummer |  | `\b(ssn\|social_?security\|passport(_?number)?\|id_?card\|personalausweis\|ausweisnummer\|steuer_?id\|tax_?id\|sozialversicherungsnummer\|svnr\|sv_?nummer\|ahv_?(nr\|nummer\|number)?\|avs_?number\|uid_?nr)\b` |
| Bankdaten |  | `\b(iban\|bic\|account_?number\|kontonummer\|credit_?card\|card_?number\|cvv\|kreditkarte)\b` |
| Online-Kennung |  | `\b(ip_?addr(ess)?\|remote_?addr\|x_forwarded_for\|user_?agent\|device_?id\|advertising_?id\|idfa\|gaid\|fingerprint\|session_?id\|cookie_?id)\b` |
| Standortdaten |  | `\b(latitude\|longitude\|geo_?location\|gps\|lat_?lng\|standort)\b` |
| Zugangsdaten |  | `\b(password\|passwort\|pwd\|password_?hash\|secret_?answer)\b` |
| Bild/Ton |  | `\b(avatar\|profile_?(image\|photo\|picture)\|portrait\|voice_?recording\|video_?recording)\b` |
| Art. 9: Gesundheit | ja | `\b(diagnos(e\|is)\|health\|gesundheit\|medical\|medizin\|krankheit\|illness\|allerg(y\|ie)\|medication\|medikament\|disability\|behinderung\|pregnan(t\|cy)\|schwanger)\w*\b` |
| Art. 9: Biometrie | ja | `\b(biometric\|biometrie\|face_?(id\|template\|embedding)\|fingerprint_?(template\|hash)\|iris)\b` |
| Art. 9: Genetik | ja | `\b(genetic\|genetisch\|dna\|genom)\w*\b` |
| Art. 9: Religion/Weltanschauung | ja | `\b(religion\|konfession\|confession\|belief\|weltanschauung)\b` |
| Art. 9: Ethnische Herkunft | ja | `\b(ethnicity\|ethnic_?origin\|race\|ethnische_?herkunft)\b` |
| Art. 9: Politische Meinung | ja | `\b(political_?(opinion\|party\|affiliation)\|partei_?zugeh)\w*\b` |
| Art. 9: Gewerkschaft | ja | `\b(trade_?union\|union_?member(ship)?\|gewerkschaft)\w*\b` |
| Art. 9: Sexualleben/Orientierung | ja | `\b(sexual_?orientation\|sexuelle_?orientierung\|sex_?life)\b` |
| Art. 10: Strafrechtliche Daten | ja | `\b(criminal_?record\|conviction\|vorstrafe\|führungszeugnis\|fuehrungszeugnis)\w*\b` |
| Geschlecht |  | `\b(gender\|geschlecht\|anrede\|salutation)\b` |

## Konkrete Werte im Code (Testdaten, Logs, Hardcodes)

Groß-/Kleinschreibung beachten. E-Mail-Adressen auf example.com/.org/.net/.de, test., localhost und users.noreply.github.com sowie die IPs 0.0.0.0, 127.0.0.1, 255.255.255.255 und 255.255.255.0 ignorieren. Gefundene Werte nie in den Bericht übernehmen, nur Datei und Zeile.

| Art | Muster (Regex) |
|---|---|
| Wert: E-Mail-Adresse | `[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}` |
| Wert: IBAN | `\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}\b` |
| Wert: IPv4-Adresse | `\b(?:(?:25[0-5]\|2[0-4]\d\|1?\d?\d)\.){3}(?:25[0-5]\|2[0-4]\d\|1?\d?\d)\b` |
| Wert: Telefonnummer (DACH) | `(?:\+4[139]\s?\|004[139]\s?\|\b0)[1-9][\d\s/-]{6,14}\d\b` |
| Wert: AHV-Nummer (CH) | `\b756\.?\d{4}\.?\d{4}\.?\d{2}\b` |

## Logging-Aufrufe

Zeilen mit diesen Aufrufen, in denen zugleich ein Feldname von oben vorkommt, sind ein Risiko (personenbezogene Daten im Log):

`\b(console\.(log\|info\|warn\|error\|debug)\|logger?\.(info\|warn\|warning\|error\|debug\|trace)\|log\.(info\|warn\|error\|debug\|printf\|println)\|print(ln\|f)?\s*\(\|System\.out\.print\|fmt\.Print\|Log\.[dievw]\()`

## Drittanbieter und Dienste

| Anbieter | Muster (Regex) |
|---|---|
| Google Analytics / Tag Manager | `(googletagmanager\|google-analytics\|gtag\(\|ga4\|@google-analytics\|react-ga)` |
| Google Fonts (extern geladen) | `fonts\.(googleapis\|gstatic)\.com` |
| Meta Pixel / Facebook SDK | `(connect\.facebook\.net\|fbq\(\|facebook-sdk\|react-facebook-pixel)` |
| Hotjar | `(hotjar\|hj\()` |
| Microsoft Clarity | `clarity\.ms` |
| Mixpanel | `mixpanel` |
| Segment | `(segment\.(com\|io)\|analytics-next\|@segment/)` |
| Amplitude | `amplitude` |
| PostHog | `posthog` |
| Sentry | `(sentry\.io\|@sentry/\|sentry_sdk\|sentry-sdk)` |
| Datadog | `(datadog\|dd-trace\|ddtrace)` |
| New Relic | `newrelic` |
| LogRocket / FullStory | `(logrocket\|fullstory)` |
| Intercom / Zendesk / HubSpot | `(intercom\|zendesk\|hubspot\|hs-scripts)` |
| Stripe / PayPal | `(stripe\|paypal\|braintree)` |
| Firebase | `(firebase\|firestore\|crashlytics)` |
| AWS | `(aws-sdk\|@aws-sdk/\|boto3\|amazonaws\.com)` |
| Google Cloud | `(@google-cloud/\|google\.cloud\|(?<!fonts\.)(?<!maps\.)googleapis\.com)` |
| Azure | `(@azure/\|azure\.\|windows\.net)` |
| OpenAI / Anthropic / LLM-APIs | `(openai\|api\.anthropic\.com\|@anthropic-ai/\|anthropic\b\|cohere\|mistralai)` |
| Twilio / SendGrid / Mailchimp / Brevo | `(twilio\|sendgrid\|mailchimp\|mandrill\|sendinblue\|brevo\|mailgun\|postmark)` |
| reCAPTCHA / hCaptcha | `(recaptcha\|hcaptcha)` |
| YouTube / Vimeo / Maps-Embeds | `(youtube\.com/embed\|player\.vimeo\|maps\.googleapis\|google\.com/maps)` |
| Cloudflare | `(cloudflare\|cdnjs\.cloudflare)` |
| Auth0 / Okta / Clerk | `(auth0\|okta\|clerk\.)` |

## Cookies und lokaler Speicher

`(document\.cookie\|localStorage\.setItem\|sessionStorage\.setItem\|set_cookie\|setCookie\|res\.cookie\(\|Set-Cookie\|indexedDB)`
