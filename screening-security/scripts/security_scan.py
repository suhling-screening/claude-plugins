#!/usr/bin/env python3
"""suhling screening security: lokaler Sicherheits-Musterscan.

Nur Standardbibliothek, kein Netzwerkzugriff. Gibt JSON aus.
Aufruf: python3 security_scan.py [PFAD] --modus secrets|code|deps|alle [--git-historie] [--max-treffer N]

Treffer sind Hinweise, keine Gewissheit. Claude bewertet jeden Treffer im Kontext.
Gefundene Secrets werden nur maskiert ausgegeben.
"""
import argparse, json, os, re, subprocess, sys

SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", ".next", ".nuxt", "target",
             "__pycache__", ".venv", "venv", ".idea", ".vscode", "coverage", ".gradle",
             ".terraform", "bower_components", ".cache", "Pods"}
TEXT_EXT = {".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".kt", ".scala", ".go",
            ".rb", ".php", ".cs", ".swift", ".rs", ".c", ".cpp", ".h", ".sql", ".yaml", ".yml",
            ".json", ".toml", ".ini", ".env", ".properties", ".xml", ".html", ".vue", ".svelte",
            ".tf", ".tfvars", ".dart", ".sh", ".bash", ".ps1", ".conf", ".cfg", ".pem", ".key",
            ".dockerfile", ".gradle", ".npmrc", ".pypirc"}
SPECIAL_NAMES = {"Dockerfile", ".env", ".npmrc", ".pypirc", "docker-compose.yml", "docker-compose.yaml",
                 "id_rsa", "id_ed25519", ".htpasswd", "credentials", "Jenkinsfile", ".gitlab-ci.yml"}
MAX_FILE_BYTES = 1_000_000

SECRET_PATTERNS = [
    ("AWS Access Key", "hoch", r"\b(AKIA|ASIA)[0-9A-Z]{16}\b"),
    ("GitHub Token", "hoch", r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}\b|\bgithub_pat_[A-Za-z0-9_]{60,}\b"),
    ("GitLab Token", "hoch", r"\bglpat-[A-Za-z0-9_-]{20,}\b"),
    ("Slack Token", "hoch", r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    ("Stripe Live Key", "hoch", r"\b(sk|rk)_live_[A-Za-z0-9]{20,}\b"),
    ("Google API Key", "mittel", r"\bAIza[0-9A-Za-z_-]{35}\b"),
    ("OpenAI API Key", "hoch", r"\bsk-(proj-|svcacct-)?[A-Za-z0-9_-]{20,}"),
    ("Anthropic API Key", "hoch", r"\bsk-ant-[A-Za-z0-9_-]{20,}"),
    ("Azure Storage Key / Connection String", "hoch", r"AccountKey=[A-Za-z0-9+/=]{40,}"),
    ("Private Key", "hoch", r"-----BEGIN (RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----"),
    ("JWT", "mittel", r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"),
    ("Datenbank-URL mit Passwort", "hoch", r"\b(postgres(ql)?|mysql|mongodb(\+srv)?|redis|amqp)://[^\s:/@]+:[^\s@/]{3,}@"),
    ("Generisches Secret im Code", "mittel",
     r"""(?i)\b(api[_-]?key|secret|token|passw(or)?d|pwd|client[_-]?secret|access[_-]?key)\b\s*[:=]\s*["'][^"'\s$<>{}]{8,}["']"""),
]
PLACEHOLDER = re.compile(r"(?i)(example|beispiel|changeme|xxx+|your[_-]|dummy|placeholder|<|\$\{|process\.env|os\.environ|getenv)")

CODE_PATTERNS = [
    ("Injection: eval/exec", "hoch", "A03", r"\b(eval|exec)\s*\("),
    ("Injection: Shell mit Benutzereingabe möglich", "hoch", "A03", r"shell\s*=\s*True|child_process\.exec\(|os\.system\(|Runtime\.getRuntime\(\)\.exec|`[^`]*\$\{[^}]*req\."),
    ("Injection: SQL per String-Verkettung", "hoch", "A03",
     r"""(?i)\b(execute|query|raw|prepare)\s*\(\s*(f["'`]|[`"'].*?\b(select|insert|update|delete)\b.*?(["']\s*\+|\+\s*["'\w]|\$\{|["']\s*%\s|\.format\())"""),
    ("XSS: ungefiltertes HTML", "mittel", "A03", r"dangerouslySetInnerHTML|\.innerHTML\s*=|v-html=|\|\s*safe\b|mark_safe\(|html_safe|\{\{\{"),
    ("Schwache Kryptografie (MD5/SHA1/DES/ECB)", "mittel", "A02", r"(?i)\b(md5|sha1)\s*\(|hashlib\.(md5|sha1)|createHash\(['\"](md5|sha1)|\bDES\b|/ECB/|MODE_ECB"),
    ("Unsicherer Zufall für Sicherheitszwecke", "niedrig", "A02", r"Math\.random\(\)|\brandom\.(random|randint)\("),
    ("TLS-Prüfung abgeschaltet", "hoch", "A02", r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false|InsecureSkipVerify\s*:\s*true|NODE_TLS_REJECT_UNAUTHORIZED|CURLOPT_SSL_VERIFYPEER\s*,\s*(0|false)"),
    ("Debug-Modus aktiv", "mittel", "A05", r"(?i)\bdebug\s*[:=]\s*true\b|DEBUG\s*=\s*True|app\.run\([^)]*debug\s*=\s*True"),
    ("CORS für alle Ursprünge", "mittel", "A05", r"Access-Control-Allow-Origin['\"]?\s*[:,]\s*['\"]\*|origin\s*:\s*['\"]\*['\"]|CORS_ORIGIN_ALLOW_ALL\s*=\s*True|allow_origins\s*=\s*\[\s*['\"]\*"),
    ("Unsichere Deserialisierung", "hoch", "A08", r"pickle\.loads?\(|yaml\.load\((?![^)]*SafeLoader)|ObjectInputStream|unserialize\(|Marshal\.load"),
    ("Pfadmanipulation möglich", "mittel", "A01", r"(open|readFile|sendFile|send_file)\s*\([^)]*(req\.|request\.|params|query)"),
    ("SSRF möglich: URL aus Anfrage", "mittel", "A10", r"(requests\.(get|post)|fetch|axios\.(get|post)|urlopen|http\.get)\s*\(\s*(req\.|request\.|params|query)"),
    ("Passwort im Klartext verglichen oder gespeichert", "hoch", "A07", r"(?i)password\s*==\s*|\.password\s*=\s*req\.|password\s*:\s*req\.body"),
    ("Sicherheitsrelevanter TODO/FIXME", "niedrig", "A04", r"(?i)(TODO|FIXME|HACK)[^\n]{0,40}(auth|security|sicher|passw|token|csrf|xss|sql)"),
    ("Container läuft als root / latest-Tag", "niedrig", "A05", r"^\s*USER\s+root\b|^\s*FROM\s+\S+:latest\b"),
]

MANIFESTS = {
    "package.json": "npm", "package-lock.json": "npm-lock", "yarn.lock": "yarn-lock", "pnpm-lock.yaml": "pnpm-lock",
    "requirements.txt": "pip", "pyproject.toml": "python", "Pipfile": "pipenv", "poetry.lock": "poetry-lock",
    "uv.lock": "uv-lock", "go.mod": "go", "go.sum": "go-lock", "Cargo.toml": "cargo", "Cargo.lock": "cargo-lock",
    "pom.xml": "maven", "build.gradle": "gradle", "build.gradle.kts": "gradle", "composer.json": "composer",
    "composer.lock": "composer-lock", "Gemfile": "bundler", "Gemfile.lock": "bundler-lock",
    "packages.config": "nuget", "Package.swift": "swift", "pubspec.yaml": "dart",
}


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            p = os.path.join(dirpath, fn)
            ext = os.path.splitext(fn)[1].lower()
            if ext in TEXT_EXT or fn in SPECIAL_NAMES or fn.startswith(".env") or fn.endswith(".csproj"):
                try:
                    if os.path.getsize(p) <= MAX_FILE_BYTES:
                        yield p
                except OSError:
                    pass


def read_lines(p):
    try:
        with open(p, encoding="utf-8", errors="ignore") as f:
            return f.read().splitlines()
    except OSError:
        return []


def mask(s):
    s = s.strip()
    return s[:4] + "…" + s[-2:] if len(s) > 8 else "…"


def scan_secrets(root, rel, out):
    for p in iter_files(root):
        r = rel(p)
        fn = os.path.basename(p)
        if fn.startswith(".env") and not fn.endswith((".example", ".sample", ".template")):
            out.append({"art": "secret", "befund": ".env-Datei im Projekt", "schwere": "mittel", "datei": r, "zeile": 0,
                        "hinweis": "Prüfen, ob die Datei in .gitignore steht und nie committet wurde."})
        for i, line in enumerate(read_lines(p), 1):
            for name, sev, pat in SECRET_PATTERNS:
                m = re.search(pat, line)
                if not m:
                    continue
                if name == "Generisches Secret im Code" and PLACEHOLDER.search(m.group(0)):
                    continue
                out.append({"art": "secret", "befund": name, "schwere": sev, "datei": r, "zeile": i, "wert_maskiert": mask(m.group(0))})


def scan_git_history(root, out, limit=400):
    try:
        log = subprocess.run(["git", "-C", root, "log", "-p", "--all", f"-n{limit}", "--no-color", "--unified=0"],
                             capture_output=True, text=True, timeout=120, errors="ignore").stdout
    except Exception as e:  # noqa
        out.append({"art": "hinweis", "befund": f"Git-Historie nicht lesbar: {e}"})
        return
    commit, fname = "", ""
    for line in log.splitlines():
        if line.startswith("commit "):
            commit = line.split()[1][:10]
        elif line.startswith("+++ b/"):
            fname = line[6:]
        elif line.startswith("+") and not line.startswith("+++"):
            for name, sev, pat in SECRET_PATTERNS:
                if name == "Generisches Secret im Code":
                    continue
                m = re.search(pat, line)
                if m:
                    out.append({"art": "secret-historie", "befund": name, "schwere": "hoch", "commit": commit, "datei": fname,
                                "wert_maskiert": mask(m.group(0)), "hinweis": "Secret steht in der Git-Historie: rotieren, nicht nur löschen."})


def scan_code(root, rel, out):
    for p in iter_files(root):
        r = rel(p)
        if r.endswith((".json", ".lock", ".md")):
            continue
        for i, line in enumerate(read_lines(p), 1):
            if len(line) > 500:
                continue
            for name, sev, owasp, pat in CODE_PATTERNS:
                if re.search(pat, line):
                    out.append({"art": "code", "befund": name, "schwere": sev, "owasp": owasp, "datei": r, "zeile": i,
                                "auszug": line.strip()[:160]})


def scan_deps(root, rel):
    manifests, deps = [], []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn in MANIFESTS or fn.endswith(".csproj"):
                manifests.append({"datei": rel(os.path.join(dirpath, fn)), "typ": MANIFESTS.get(fn, "nuget")})
                p = os.path.join(dirpath, fn)
                if fn == "package.json":
                    try:
                        d = json.load(open(p, encoding="utf-8"))
                        for sect in ("dependencies", "devDependencies"):
                            for k, v in (d.get(sect) or {}).items():
                                deps.append({"oekosystem": "npm", "paket": k, "version": v, "dev": sect != "dependencies",
                                             "ungepinnt": bool(re.match(r"^[\^~*>]|latest|x", str(v)))})
                    except Exception:
                        pass
                elif fn == "requirements.txt":
                    for line in read_lines(p):
                        line = line.split("#")[0].strip()
                        if not line or line.startswith("-"):
                            continue
                        m = re.match(r"([A-Za-z0-9_.\-\[\]]+)\s*(.*)", line)
                        if m:
                            deps.append({"oekosystem": "pypi", "paket": m.group(1), "version": m.group(2) or "",
                                         "dev": False, "ungepinnt": "==" not in line})
                elif fn == "go.mod":
                    for line in read_lines(p):
                        m = re.match(r"\s*([\w./-]+\.[\w./-]+)\s+(v[\w.+-]+)", line)
                        if m:
                            deps.append({"oekosystem": "go", "paket": m.group(1), "version": m.group(2), "dev": False, "ungepinnt": False})
    lockfiles = {m["typ"] for m in manifests if m["typ"].endswith("-lock")}
    return manifests, deps, sorted(lockfiles)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pfad", nargs="?", default=".")
    ap.add_argument("--modus", default="alle", choices=["secrets", "code", "deps", "alle"])
    ap.add_argument("--git-historie", action="store_true")
    ap.add_argument("--max-treffer", type=int, default=400)
    a = ap.parse_args()
    root = os.path.abspath(a.pfad or ".")
    rel = lambda p: os.path.relpath(p, root)
    res = {"werkzeug": "suhling screening security", "pfad": root, "modus": a.modus}
    funde = []
    if a.modus in ("secrets", "alle"):
        scan_secrets(root, rel, funde)
        if a.git_historie:
            scan_git_history(root, funde)
    if a.modus in ("code", "alle"):
        scan_code(root, rel, funde)
    if a.modus in ("deps", "alle"):
        m, d, l = scan_deps(root, rel)
        res["manifeste"] = m
        res["lockdateien"] = l
        res["abhaengigkeiten_anzahl"] = len(d)
        res["abhaengigkeiten"] = d[:500]
        res["ungepinnt"] = sum(1 for x in d if x["ungepinnt"])
    order = {"hoch": 0, "mittel": 1, "niedrig": 2}
    funde.sort(key=lambda x: order.get(x.get("schwere"), 3))
    res["treffer_gesamt"] = len(funde)
    res["zusammenfassung"] = {}
    for f in funde:
        k = f"{f.get('art')}: {f.get('befund')}"
        res["zusammenfassung"][k] = res["zusammenfassung"].get(k, 0) + 1
    res["treffer"] = funde[: a.max_treffer]
    res["treffer_ausgegeben"] = len(res["treffer"])
    json.dump(res, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
