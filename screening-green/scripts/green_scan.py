#!/usr/bin/env python3
"""suhling screening green: lokaler Scan nach Energie- und Ressourcenfressern in Code, Assets und Infrastruktur.

Nur Standardbibliothek, kein Netzwerkzugriff. Gibt JSON aus.
Aufruf: python3 green_scan.py [PFAD] [--max-treffer N]
Treffer sind Hinweise; Claude bewertet jeden im Kontext. Keine Messung, nur Schätzung.
"""
import argparse, json, os, re, sys

SKIP_DIRS = {".git", "node_modules", "vendor", ".next", ".nuxt", "target", "__pycache__", ".venv", "venv",
             ".idea", ".vscode", "coverage", ".gradle", ".terraform", ".cache"}
CODE_EXT = {".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".java", ".kt", ".go", ".rb", ".php", ".cs", ".swift",
            ".rs", ".vue", ".svelte", ".html", ".sql", ".dart"}
INFRA_EXT = {".tf", ".tfvars", ".yaml", ".yml", ".json", ".bicep", ".toml"}
IMG_EXT = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff"}
MODERN_IMG = {".webp", ".avif", ".svg"}
MEDIA_EXT = {".mp4", ".mov", ".webm", ".mp3", ".wav"}
FONT_EXT = {".ttf", ".otf", ".woff", ".woff2", ".eot"}

CODE = [
    ("Polling in kurzem Intervall", "mittel", r"set(Interval|Timeout)\s*\([^,]+,\s*([1-9]\d{0,3})\s*\)|time\.sleep\(\s*0?\.\d+\s*\)|ticker\s*:?=\s*time\.NewTicker\(\s*\d+\s*\*\s*time\.Millisecond"),
    ("Endlosschleife mit Warten (Busy Wait)", "mittel", r"while\s*\(?\s*(true|True|1)\s*\)?\s*:?\s*\{?\s*$"),
    ("SELECT * lädt alle Spalten", "niedrig", r"(?i)select\s+\*\s+from"),
    ("Abfrage in Schleife (N+1 möglich)", "mittel", r"(?i)for\s*\(?.*\b(in|of)\b.*\)?\s*[:{]?\s*$"),
    ("Kein Limit/Pagination bei Abfrage", "niedrig", r"(?i)\.(find|findAll|all|objects\.all)\(\s*\)(?!\s*\.(limit|take|paginate))"),
    ("Autoplay-Video", "mittel", r"<video\b[^>]*\bautoplay"),
    ("Externe Schriften per CDN", "niedrig", r"fonts\.googleapis\.com|use\.typekit\.net|fonts\.bunny\.net"),
    ("Große JS-Bibliothek komplett importiert", "niedrig", r"import\s+\w+\s+from\s+['\"](lodash|moment|rxjs|antd|@mui/icons-material)['\"]|require\(['\"](lodash|moment)['\"]\)"),
    ("KI-Aufruf (Energie, Kosten): Caching/kleineres Modell prüfen", "mittel", r"chat\.completions\.create|messages\.create\(|generateContent\(|images\.generate|embeddings\.create"),
    ("Großes Modell fest eingestellt", "niedrig", r"(?i)model\s*[:=]\s*['\"](gpt-4o?|gpt-4\.1|gpt-5|o1|o3|claude-[a-z]*-?opus|gemini-[\d.]+-pro)[\w.-]*['\"]"),
    ("Logging auf Debug-Niveau", "niedrig", r"(?i)(log_?level|logging\.basicConfig\(level)\s*[:=]?\s*['\"]?(logging\.)?debug"),
    ("Kein Caching-Header gesetzt / no-store", "niedrig", r"(?i)cache-control['\"]?\s*[:,]\s*['\"]no-(store|cache)"),
]
INFRA = [
    ("Cloud-Region", r"(?i)\b(region|location)\b\s*[:=]\s*['\"]?([a-z]{2,}[-_ ]?[a-z]+[-_ ]?\d?|[A-Za-z ]+ Europe|westeurope|northeurope|germanywestcentral|switzerlandnorth|eastus2?|westus\d?|us-east-\d|us-west-\d|eu-central-\d|eu-west-\d|eu-north-\d|europe-west\d)['\"]?"),
    ("Große Instanz/VM", r"(?i)\b(instance_type|vm_size|machine_type|size)\b\s*[:=]\s*['\"]?([\w.-]*(xlarge|\d{2,}x|metal|Standard_[DEFM]\d{2,}|n2-highmem|c2-standard-\d{2}))"),
    ("GPU-Ressourcen", r"(?i)nvidia\.com/gpu|gpu_?count|accelerator|Standard_N[CDV]|p[345]\.|g[456]\."),
    ("Mindestanzahl Replikas > 1", r"(?i)(min_?replicas|minReplicas|min_?capacity|min_size|replicas)\s*[:=]\s*['\"]?([2-9]|\d{2,})"),
    ("Autoscaling vorhanden", r"(?i)HorizontalPodAutoscaler|autoscal|scale_?to_?zero|minReplicas\s*:\s*0"),
    ("Zeitgesteuertes Abschalten vorhanden", r"(?i)(shutdown|stop|scale[-_ ]?down)[-_ ]?(schedule|cron)|auto_?shutdown|schedule.*(0 1[89]|0 2[0-3]) \*"),
    ("Speicher ohne Lebenszyklusregel", r"(?i)aws_s3_bucket\b|azurerm_storage_account\b|google_storage_bucket\b"),
    ("Lebenszyklusregel vorhanden", r"(?i)lifecycle_rule|lifecycle_configuration|management_policy|lifecycle\s*\{"),
    ("Log-Aufbewahrung", r"(?i)retention_in_days|retentionInDays|retention_days|log_retention"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pfad", nargs="?", default=".")
    ap.add_argument("--max-treffer", type=int, default=400)
    a = ap.parse_args()
    root = os.path.abspath(a.pfad or ".")
    code, infra, assets = [], {}, {"bilder_gross": [], "bilder_altformat": 0, "bilder_modern": 0, "medien": [],
                                   "schriften": 0, "bundles": [], "bilder_gesamt_mb": 0.0}
    for dp, dn, fns in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for fn in fns:
            p = os.path.join(dp, fn)
            r = os.path.relpath(p, root)
            ext = os.path.splitext(fn)[1].lower()
            try:
                size = os.path.getsize(p)
            except OSError:
                continue
            if ext in IMG_EXT or ext in MODERN_IMG:
                assets["bilder_gesamt_mb"] += size / 1e6
                if ext in IMG_EXT:
                    assets["bilder_altformat"] += 1
                else:
                    assets["bilder_modern"] += 1
                if size > 300_000:
                    assets["bilder_gross"].append({"datei": r, "kb": round(size / 1000)})
                continue
            if ext in MEDIA_EXT:
                assets["medien"].append({"datei": r, "mb": round(size / 1e6, 1)})
                continue
            if ext in FONT_EXT:
                assets["schriften"] += 1
                continue
            if ext in (".js", ".css") and re.search(r"(^|/)(dist|build|out|public|static)/", r.replace(os.sep, "/")) and size > 250_000:
                assets["bundles"].append({"datei": r, "kb": round(size / 1000)})
            if size > 1_000_000:
                continue
            if ext in CODE_EXT:
                try:
                    lines = open(p, encoding="utf-8", errors="ignore").read().splitlines()
                except OSError:
                    continue
                for i, line in enumerate(lines, 1):
                    if len(line) > 400:
                        continue
                    for name, sev, pat in CODE:
                        if name.startswith("Abfrage in Schleife"):
                            if re.search(pat, line) and i < len(lines) and re.search(
                                    r"(?i)(\.find|\.query|\.get\(|select |fetch\(|await .*\.(findOne|findUnique|get))", " ".join(lines[i:i + 4])):
                                code.append({"befund": name, "schwere": sev, "datei": r, "zeile": i, "auszug": line.strip()[:120]})
                            continue
                        if re.search(pat, line):
                            code.append({"befund": name, "schwere": sev, "datei": r, "zeile": i, "auszug": line.strip()[:120]})
            if ext in INFRA_EXT or fn in ("Dockerfile",) or fn.endswith((".tf",)):
                try:
                    text = open(p, encoding="utf-8", errors="ignore").read()
                except OSError:
                    continue
                for name, pat in INFRA:
                    for m in re.finditer(pat, text):
                        e = infra.setdefault(name, [])
                        if len(e) < 10:
                            e.append({"datei": r, "zeile": text.count("\n", 0, m.start()) + 1, "wert": m.group(0)[:80]})
    assets["bilder_gesamt_mb"] = round(assets["bilder_gesamt_mb"], 1)
    assets["bilder_gross"] = sorted(assets["bilder_gross"], key=lambda x: -x["kb"])[:50]
    z = {}
    for c in code:
        z[c["befund"]] = z.get(c["befund"], 0) + 1
    json.dump({"werkzeug": "suhling screening green", "pfad": root, "code_zusammenfassung": z,
               "code_treffer": code[: a.max_treffer], "infrastruktur": infra, "assets": assets},
              sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
