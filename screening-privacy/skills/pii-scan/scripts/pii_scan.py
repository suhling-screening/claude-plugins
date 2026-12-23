#!/usr/bin/env python3
"""suhling screening privacy: lokaler Musterscan nach personenbezogenen Daten im Quellcode.

Nur Standardbibliothek, kein Netzwerkzugriff. Gibt JSON aus.
Aufruf: python3 pii_scan.py [PFAD] [--max-treffer N]

Der Scan findet Hinweise (Feldnamen, Muster, Bibliotheken), keine Gewissheit.
Jeder Treffer muss von Claude im Kontext bewertet werden.
"""
import argparse
import json
import os
import re
import sys

SKIP_DIRS = {
    ".git", "node_modules", "vendor", "dist", "build", ".next", ".nuxt", "target",
    "__pycache__", ".venv", "venv", ".idea", ".vscode", "coverage", ".gradle",
    ".terraform", "bower_components", ".cache",
}
TEXT_EXT = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".kt", ".kts", ".scala",
    ".go", ".rb", ".php", ".cs", ".swift", ".m", ".rs", ".c", ".cpp", ".h", ".hpp",
    ".sql", ".prisma", ".graphql", ".gql", ".proto", ".yaml", ".yml", ".json", ".toml",
    ".ini", ".env", ".properties", ".xml", ".html", ".vue", ".svelte", ".tf", ".dart",
    ".ex", ".exs", ".erb", ".twig", ".blade.php", ".md",
}
MAX_FILE_BYTES = 1_000_000

# (kategorie, art9, regex auf Bezeichner/Feldnamen)
FIELD_PATTERNS = [
    ("Name", False, r"\b(first_?name|last_?name|full_?name|surname|given_?name|vorname|nachname|familienname)\b"),
    ("Kontakt: E-Mail", False, r"\b(e_?mail(_?address)?|email_?adresse)\b"),
    ("Kontakt: Telefon", False, r"\b(phone(_?number)?|mobile|telefon(nummer)?|handy(nummer)?|tel_?nr)\b"),
    ("Anschrift", False, r"\b(street|address_?line|postal_?code|zip_?code|plz|strasse|straße|hausnummer|wohnort|anschrift)\b"),
    ("Geburtsdatum/Alter", False, r"\b(birth_?date|date_?of_?birth|dob|birthday|geburtsdatum|geburtstag)\b"),
    ("Identifikationsnummer", False, r"\b(ssn|social_?security|passport(_?number)?|id_?card|personalausweis|ausweisnummer|steuer_?id|tax_?id|sozialversicherungsnummer|svnr|sv_?nummer|ahv_?(nr|nummer|number)?|avs_?number|uid_?nr)\b"),
    ("Bankdaten", False, r"\b(iban|bic|account_?number|kontonummer|credit_?card|card_?number|cvv|kreditkarte)\b"),
    ("Online-Kennung", False, r"\b(ip_?addr(ess)?|remote_?addr|x_forwarded_for|user_?agent|device_?id|advertising_?id|idfa|gaid|fingerprint|session_?id|cookie_?id)\b"),
    ("Standortdaten", False, r"\b(latitude|longitude|geo_?location|gps|lat_?lng|standort)\b"),
    ("Zugangsdaten", False, r"\b(password|passwort|pwd|password_?hash|secret_?answer)\b"),
    ("Bild/Ton", False, r"\b(avatar|profile_?(image|photo|picture)|portrait|voice_?recording|video_?recording)\b"),
    ("Art. 9: Gesundheit", True, r"\b(diagnos(e|is)|health|gesundheit|medical|medizin|krankheit|illness|allerg(y|ie)|medication|medikament|disability|behinderung|pregnan(t|cy)|schwanger)\w*\b"),
    ("Art. 9: Biometrie", True, r"\b(biometric|biometrie|face_?(id|template|embedding)|fingerprint_?(template|hash)|iris)\b"),
    ("Art. 9: Genetik", True, r"\b(genetic|genetisch|dna|genom)\w*\b"),
    ("Art. 9: Religion/Weltanschauung", True, r"\b(religion|konfession|confession|belief|weltanschauung)\b"),
    ("Art. 9: Ethnische Herkunft", True, r"\b(ethnicity|ethnic_?origin|race|ethnische_?herkunft)\b"),
    ("Art. 9: Politische Meinung", True, r"\b(political_?(opinion|party|affiliation)|partei_?zugeh)\w*\b"),
    ("Art. 9: Gewerkschaft", True, r"\b(trade_?union|union_?member(ship)?|gewerkschaft)\w*\b"),
    ("Art. 9: Sexualleben/Orientierung", True, r"\b(sexual_?orientation|sexuelle_?orientierung|sex_?life)\b"),
    ("Art. 10: Strafrechtliche Daten", True, r"\b(criminal_?record|conviction|vorstrafe|führungszeugnis|fuehrungszeugnis)\w*\b"),
    ("Geschlecht", False, r"\b(gender|geschlecht|anrede|salutation)\b"),
]

# Konkrete Werte im Code (Testdaten, Logs, Hardcodes)
VALUE_PATTERNS = [
    ("Wert: E-Mail-Adresse", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    ("Wert: IBAN", r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}\b"),
    ("Wert: IPv4-Adresse", r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b"),
    ("Wert: Telefonnummer (DACH)", r"(?:\+4[139]\s?|004[139]\s?|\b0)[1-9][\d\s/-]{6,14}\d\b"),
    ("Wert: AHV-Nummer (CH)", r"\b756\.?\d{4}\.?\d{4}\.?\d{2}\b"),
]
IGNORE_EMAIL = re.compile(r"@(example\.(com|org|net|de)|test\.|localhost|users\.noreply\.github\.com)", re.I)
IGNORE_IP = {"0.0.0.0", "127.0.0.1", "255.255.255.255", "255.255.255.0"}

# Logging-Aufrufe, in denen personenbezogene Felder landen könnten
LOG_CALL = re.compile(r"\b(console\.(log|info|warn|error|debug)|logger?\.(info|warn|warning|error|debug|trace)|log\.(info|warn|error|debug|printf|println)|print(ln|f)?\s*\(|System\.out\.print|fmt\.Print|Log\.[dievw]\()", re.I)

# Drittanbieter-SDKs und Dienste mit möglichem Datenabfluss
THIRD_PARTY = [
    ("Google Analytics / Tag Manager", r"(googletagmanager|google-analytics|gtag\(|ga4|@google-analytics|react-ga)"),
    ("Google Fonts (extern geladen)", r"fonts\.(googleapis|gstatic)\.com"),
    ("Meta Pixel / Facebook SDK", r"(connect\.facebook\.net|fbq\(|facebook-sdk|react-facebook-pixel)"),
    ("Hotjar", r"(hotjar|hj\()"),
    ("Microsoft Clarity", r"clarity\.ms"),
    ("Mixpanel", r"mixpanel"),
    ("Segment", r"(segment\.(com|io)|analytics-next|@segment/)"),
    ("Amplitude", r"amplitude"),
    ("PostHog", r"posthog"),
    ("Sentry", r"(sentry\.io|@sentry/|sentry_sdk|sentry-sdk)"),
    ("Datadog", r"(datadog|dd-trace|ddtrace)"),
    ("New Relic", r"newrelic"),
    ("LogRocket / FullStory", r"(logrocket|fullstory)"),
    ("Intercom / Zendesk / HubSpot", r"(intercom|zendesk|hubspot|hs-scripts)"),
    ("Stripe / PayPal", r"(stripe|paypal|braintree)"),
    ("Firebase", r"(firebase|firestore|crashlytics)"),
    ("AWS", r"(aws-sdk|@aws-sdk/|boto3|amazonaws\.com)"),
    ("Google Cloud", r"(@google-cloud/|google\.cloud|(?<!fonts\.)(?<!maps\.)googleapis\.com)"),
    ("Azure", r"(@azure/|azure\.|windows\.net)"),
    ("OpenAI / Anthropic / LLM-APIs", r"(openai|api\.anthropic\.com|@anthropic-ai/|anthropic\b|cohere|mistralai)"),
    ("Twilio / SendGrid / Mailchimp / Brevo", r"(twilio|sendgrid|mailchimp|mandrill|sendinblue|brevo|mailgun|postmark)"),
    ("reCAPTCHA / hCaptcha", r"(recaptcha|hcaptcha)"),
    ("YouTube / Vimeo / Maps-Embeds", r"(youtube\.com/embed|player\.vimeo|maps\.googleapis|google\.com/maps)"),
    ("Cloudflare", r"(cloudflare|cdnjs\.cloudflare)"),
    ("Auth0 / Okta / Clerk", r"(auth0|okta|clerk\.)"),
]
COOKIE_STORAGE = re.compile(r"(document\.cookie|localStorage\.setItem|sessionStorage\.setItem|set_cookie|setCookie|res\.cookie\(|Set-Cookie|indexedDB)", re.I)


def iter_files(root):
    if os.path.isfile(root):
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".") or d in {".github"}]
        for fn in filenames:
            path = os.path.join(dirpath, fn)
            low = fn.lower()
            if low.endswith((".min.js", ".map", ".lock")) or low in {"package-lock.json", "yarn.lock", "pnpm-lock.yaml"}:
                continue
            ext = os.path.splitext(low)[1]
            if ext in TEXT_EXT or low.startswith(".env") or low in {"dockerfile", "makefile"}:
                try:
                    if os.path.getsize(path) <= MAX_FILE_BYTES:
                        yield path
                except OSError:
                    continue


def scan(root, max_hits):
    field_re = [(k, a9, re.compile(p, re.I)) for k, a9, p in FIELD_PATTERNS]
    value_re = [(k, re.compile(p)) for k, p in VALUE_PATTERNS]
    tp_re = [(k, re.compile(p, re.I)) for k, p in THIRD_PARTY]
    hits = []
    summary = {}
    third_party = {}
    log_risks = []
    storage = []
    files_scanned = 0

    def add(entry):
        summary[entry["kategorie"]] = summary.get(entry["kategorie"], 0) + 1
        if len(hits) < max_hits:
            hits.append(entry)

    for path in iter_files(root):
        files_scanned += 1
        rel = os.path.relpath(path, root) if os.path.isdir(root) else path
        is_test = bool(re.search(r"(test|spec|fixture|seed|mock|sample)", rel, re.I))
        try:
            with open(path, encoding="utf-8", errors="ignore") as fh:
                lines = fh.readlines()
        except OSError:
            continue
        for no, line in enumerate(lines, 1):
            if len(line) > 2000:
                continue
            snippet = line.strip()[:200]
            line_fields = []
            for kat, a9, rx in field_re:
                if rx.search(line):
                    line_fields.append(kat)
                    add({"datei": rel, "zeile": no, "kategorie": kat, "art9": a9, "typ": "feld", "testdatei": is_test, "auszug": snippet})
            iban_on_line = bool(value_re[1][1].search(line))
            for kat, rx in value_re:
                if iban_on_line and kat.startswith("Wert: Telefon"):
                    continue
                for m in rx.finditer(line):
                    val = m.group(0)
                    if kat.endswith("E-Mail-Adresse") and IGNORE_EMAIL.search(val):
                        continue
                    if kat.endswith("IPv4-Adresse") and (val in IGNORE_IP or val.startswith(("10.", "192.168.", "172."))):
                        continue
                    add({"datei": rel, "zeile": no, "kategorie": kat, "art9": False, "typ": "wert", "testdatei": is_test, "auszug": snippet})
            if line_fields and LOG_CALL.search(line):
                log_risks.append({"datei": rel, "zeile": no, "kategorien": line_fields, "auszug": snippet})
            for name, rx in tp_re:
                if rx.search(line):
                    third_party.setdefault(name, []).append(f"{rel}:{no}")
            if COOKIE_STORAGE.search(line):
                storage.append({"datei": rel, "zeile": no, "auszug": snippet})

    return {
        "pfad": os.path.abspath(root),
        "dateien_gescannt": files_scanned,
        "treffer_gesamt": sum(summary.values()),
        "treffer_ausgegeben": len(hits),
        "kategorien": dict(sorted(summary.items(), key=lambda kv: -kv[1])),
        "art9_kategorien": sorted({h["kategorie"] for h in hits if h["art9"]}),
        "logging_risiken": log_risks[:100],
        "drittanbieter": {k: {"anzahl": len(v), "fundstellen": v[:10]} for k, v in sorted(third_party.items())},
        "cookies_und_speicher": storage[:100],
        "treffer": hits,
        "hinweis": "Musterbasierter Scan. Treffer sind Hinweise und muessen im Kontext bewertet werden; nicht erkannte Verarbeitungen sind moeglich.",
    }


def main():
    ap = argparse.ArgumentParser(description="suhling screening privacy: Scan nach personenbezogenen Daten")
    ap.add_argument("pfad", nargs="?", default=".")
    ap.add_argument("--max-treffer", type=int, default=400)
    args = ap.parse_args()
    args.pfad = args.pfad or "."
    if not os.path.exists(args.pfad):
        print(json.dumps({"fehler": f"Pfad nicht gefunden: {args.pfad}"}), file=sys.stderr)
        sys.exit(2)
    json.dump(scan(args.pfad, args.max_treffer), sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
