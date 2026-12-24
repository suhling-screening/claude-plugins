#!/usr/bin/env python3
"""suhling screening compliance: lokaler Scan für Barrierefreiheit, Open-Source-Lizenzen und Online-Handel.

Nur Standardbibliothek, kein Netzwerkzugriff. Gibt JSON aus.
Aufruf: python3 compliance_scan.py [PFAD] --modus a11y|lizenzen|handel|alle [--max-treffer N]
Die Barrierefreiheitsprüfung ist statisch und ersetzt keinen Test mit Screenreader oder axe/Lighthouse.
"""
import argparse, json, os, re, sys

SKIP_DIRS = {".git", "vendor", "dist", "build", ".next", ".nuxt", "target", "__pycache__", ".venv", "venv",
             ".idea", ".vscode", "coverage", ".gradle", ".terraform", ".cache"}
MARKUP_EXT = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".php", ".erb", ".twig", ".hbs", ".njk", ".liquid", ".astro", ".cshtml", ".blade.php"}
STYLE_EXT = {".css", ".scss", ".sass", ".less"}

A11Y = [
    ("Bild ohne Alternativtext", "1.1.1", "hoch", r"<img\b(?![^>]*\balt\s*=)[^>]*>"),
    ("Seite ohne Sprachangabe", "3.1.1", "mittel", r"<html\b(?![^>]*\blang\s*=)[^>]*>"),
    ("Klick-Handler auf nicht fokussierbarem Element", "2.1.1", "hoch", r"<(div|span|li|td|img)\b[^>]*\bon[Cc]lick\s*=(?![^>]*\b(role|tabIndex|tabindex)\s*=)"),
    ("Positiver tabindex stört Reihenfolge", "2.4.3", "mittel", r"tab[Ii]ndex\s*=\s*[\"'{]?\s*[1-9]"),
    ("Autoplay von Medien", "1.4.2", "mittel", r"<(video|audio)\b[^>]*\bautoplay"),
    ("Fokus-Rahmen entfernt", "2.4.7", "hoch", r"outline\s*:\s*(none|0)\b"),
    ("Zoom gesperrt", "1.4.4", "hoch", r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1(\.0)?\b"),
    ("Link ohne sprechenden Text", "2.4.4", "niedrig", r"<a\b[^>]*>\s*(hier|mehr|klicken Sie hier|click here|here|more|weiter)\s*</a>"),
    ("Leerer Button oder Link (nur Icon?)", "4.1.2", "mittel", r"<(button|a)\b(?![^>]*\baria-label)[^>]*>\s*(<(i|svg|span)\b[^>]*>\s*(</\w+>)?\s*)?</(button|a)>"),
    ("iframe ohne title", "4.1.2", "niedrig", r"<iframe\b(?![^>]*\btitle\s*=)[^>]*>"),
    ("Eingabefeld möglicherweise ohne Label", "1.3.1", "mittel", r"<input\b(?![^>]*\b(aria-label|aria-labelledby|id)\s*=)(?![^>]*type\s*=\s*[\"'](hidden|submit|button|image)[\"'])[^>]*>"),
    ("Platzhalter als einziges Label", "3.3.2", "niedrig", r"<input\b(?![^>]*\baria-label)[^>]*\bplaceholder\s*=[^>]*>"),
]

LICENSE_RISK = [
    ("stark copyleft", r"\b(AGPL|GPL-[23]|GPLv[23]|GNU General Public|SSPL|EUPL|OSL-3)", "hoch"),
    ("schwach copyleft", r"\b(LGPL|MPL-2|EPL-[12]|CDDL|CPL)", "mittel"),
    ("nicht kommerziell / eingeschränkt", r"\b(CC-BY-NC|BUSL|Commons Clause|Elastic License|PolyForm)", "hoch"),
    ("permissiv", r"\b(MIT|Apache-2|BSD|ISC|0BSD|Unlicense|CC0|Zlib|Python-2|PSF)", "niedrig"),
]

HANDEL = [
    ("Impressum/Anbieterkennzeichnung", r"(?i)\b(impressum|imprint|legal[-_ ]?notice|anbieterkennzeichnung)\b"),
    ("Datenschutzerklärung", r"(?i)\b(datenschutzerkl|privacy[-_ ]?policy|datenschutz)\b"),
    ("AGB", r"(?i)\b(agb|allgemeine geschäftsbedingungen|terms[-_ ]?(of[-_ ]?service|and[-_ ]?conditions))\b"),
    ("Widerrufsbelehrung", r"(?i)\b(widerrufsbelehrung|widerrufsrecht|right of withdrawal|cancellation policy)\b"),
    ("Widerrufsbutton (RL 2023/2673)", r"(?i)(vertrag widerrufen|widerruf\w* (hier|button|funktion)|withdraw from (the )?contract)"),
    ("Kündigungsbutton (§ 312k BGB) mit Pflichttext", r"(?i)(verträge hier kündigen|jetzt kündigen)"),
    ("Grundpreis/Preisangaben", r"(?i)(grundpreis|pro (kg|liter|l|100 ?g|100 ?ml|m²)|inkl\.? (mwst|ust)|zzgl\.? versand)"),
    ("Veraltete OS-Plattform-Verlinkung (abgeschaltet 20.7.2025)", r"(?i)ec\.europa\.eu/consumers/odr|online-streitbeilegung"),
    ("Checkout/Bestellung vorhanden", r"(?i)\b(checkout|cart|warenkorb|kasse|subscription|abo(nnement)?|stripe|paypal|klarna|mollie)\b"),
]


def walk(root):
    for dp, dn, fns in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS and d != "node_modules"]
        for fn in fns:
            yield os.path.join(dp, fn), fn


def read(p):
    try:
        if os.path.getsize(p) > 1_000_000:
            return ""
        return open(p, encoding="utf-8", errors="ignore").read()
    except OSError:
        return ""


def a11y(root, rel, out):
    for p, fn in walk(root):
        ext = os.path.splitext(fn)[1].lower()
        if ext not in MARKUP_EXT and ext not in STYLE_EXT:
            continue
        text = read(p)
        for name, wcag, sev, pat in A11Y:
            if ext in STYLE_EXT and wcag != "2.4.7":
                continue
            if ext not in STYLE_EXT and wcag == "2.4.7" and "style" not in text:
                continue
            for m in re.finditer(pat, text, re.S):
                line = text.count("\n", 0, m.start()) + 1
                out.append({"art": "a11y", "befund": name, "wcag": wcag, "schwere": sev, "datei": rel(p), "zeile": line,
                            "auszug": re.sub(r"\s+", " ", m.group(0))[:140]})


def lizenzen(root, rel):
    pakete, eigene = [], []
    nm = os.path.join(root, "node_modules")
    if os.path.isdir(nm):
        for dp, dn, fns in os.walk(nm):
            if "package.json" in fns and os.path.basename(os.path.dirname(dp)) in ("node_modules",) or (
                    "package.json" in fns and os.path.basename(os.path.dirname(os.path.dirname(dp))) == "node_modules"
                    and os.path.basename(os.path.dirname(dp)).startswith("@")):
                try:
                    d = json.load(open(os.path.join(dp, "package.json"), encoding="utf-8"))
                    lic = d.get("license") or d.get("licenses") or ""
                    if isinstance(lic, dict):
                        lic = lic.get("type", "")
                    if isinstance(lic, list):
                        lic = " OR ".join(x.get("type", "") if isinstance(x, dict) else str(x) for x in lic)
                    pakete.append({"oekosystem": "npm", "paket": d.get("name"), "version": d.get("version"), "lizenz": str(lic) or "unbekannt"})
                except Exception:
                    pass
            if os.path.relpath(dp, nm).count(os.sep) >= 2:
                dn[:] = []
    for sp in ("site-packages",):
        for dp, dn, fns in os.walk(root):
            if os.path.basename(dp) == sp:
                for d in os.listdir(dp):
                    if d.endswith(".dist-info"):
                        meta = read(os.path.join(dp, d, "METADATA"))
                        name = re.search(r"^Name: (.+)$", meta, re.M)
                        ver = re.search(r"^Version: (.+)$", meta, re.M)
                        lic = re.search(r"^License-Expression: (.+)$", meta, re.M) or re.search(r"^License: (.{1,80})$", meta, re.M)
                        cls = re.findall(r"^Classifier: License :: (.+)$", meta, re.M)
                        pakete.append({"oekosystem": "pypi", "paket": name.group(1) if name else d, "version": ver.group(1) if ver else "",
                                       "lizenz": (lic.group(1) if lic else "") or "; ".join(cls) or "unbekannt"})
                dn[:] = []
    for p, fn in walk(root):
        if re.match(r"(?i)^(license|licence|copying)(\.|$)", fn) and "node_modules" not in p:
            eigene.append({"datei": rel(p), "erkannt": klass(read(p)[:3000])[0]})
    for x in pakete:
        x["einstufung"], x["risiko"] = klass(x["lizenz"])
    return pakete, eigene


def klass(text):
    if not text or text == "unbekannt" or re.search(r"(?i)UNLICENSED|SEE LICENSE", text):
        return "unbekannt", "mittel"
    for name, pat, risk in LICENSE_RISK:
        if re.search(pat, text):
            return name, risk
    return "sonstige", "mittel"


def handel(root, rel):
    res = {}
    for p, fn in walk(root):
        ext = os.path.splitext(fn)[1].lower()
        if ext not in MARKUP_EXT | {".js", ".ts", ".json", ".md", ".yml", ".yaml", ".py", ".rb"}:
            continue
        text = read(p)
        for name, pat in HANDEL:
            m = re.search(pat, text)
            if m:
                e = res.setdefault(name, [])
                if len(e) < 5:
                    e.append(f"{rel(p)}:{text.count(chr(10), 0, m.start()) + 1}")
    # Beschriftungen von Schaltflächen getrennt auswerten (nicht Funktionsnamen wie kaufen())
    pflicht = re.compile(r"(?i)^\s*(zahlungspflichtig bestellen|kaufen|jetzt kaufen|kostenpflichtig (bestellen|abonnieren)|order with obligation to pay|buy now)\s*$")
    label_re = re.compile(r"(?is)<(button|a|div|span)\b[^>]*>(.*?)</\1>|<input\b[^>]*type=[\"'](?:submit|button)[\"'][^>]*value=[\"']([^\"']*)")
    klick = re.compile(r"(?i)(onclick|type=[\"']submit|role=[\"']button|<button)")
    bestell, kuendig = [], []
    for p, fn in walk(root):
        if os.path.splitext(fn)[1].lower() not in MARKUP_EXT:
            continue
        text = read(p)
        for m in label_re.finditer(text):
            raw = m.group(0)
            label = re.sub(r"<[^>]+>", "", m.group(2) or m.group(3) or "").strip()
            if not label or len(label) > 60 or not klick.search(raw):
                continue
            ort = f"{rel(p)}:{text.count(chr(10), 0, m.start()) + 1}"
            if re.search(r"(?i)(kauf|bestell|order|checkout|zahl|pay|weiter|abschlie)", raw):
                bestell.append({"ort": ort, "beschriftung": label, "pflichttext_ok": bool(pflicht.match(label))})
            if re.search(r"(?i)(kündig|kuendig|cancel)", raw):
                kuendig.append({"ort": ort, "beschriftung": label,
                                "pflichttext_ok": bool(re.match(r"(?i)^\s*(verträge hier kündigen|jetzt kündigen)\s*$", label)),
                                "echte_schaltflaeche": bool(re.match(r"(?i)<(button|input|a)\b", raw))})
    out = {name: res.get(name, []) for name, _ in HANDEL}
    out["Bestell-Schaltflächen (Beschriftung)"] = bestell[:10]
    out["Kündigungs-Elemente (Beschriftung)"] = kuendig[:10]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pfad", nargs="?", default=".")
    ap.add_argument("--modus", default="alle", choices=["a11y", "lizenzen", "handel", "alle"])
    ap.add_argument("--max-treffer", type=int, default=400)
    a = ap.parse_args()
    root = os.path.abspath(a.pfad or ".")
    rel = lambda p: os.path.relpath(p, root)
    out = {"werkzeug": "suhling screening compliance", "pfad": root, "modus": a.modus}
    if a.modus in ("a11y", "alle"):
        f = []
        a11y(root, rel, f)
        order = {"hoch": 0, "mittel": 1, "niedrig": 2}
        f.sort(key=lambda x: order[x["schwere"]])
        out["a11y_gesamt"] = len(f)
        z = {}
        for x in f:
            k = f"{x['wcag']} {x['befund']}"
            z[k] = z.get(k, 0) + 1
        out["a11y_zusammenfassung"] = z
        out["a11y_treffer"] = f[: a.max_treffer]
    if a.modus in ("lizenzen", "alle"):
        pk, eig = lizenzen(root, rel)
        out["eigene_lizenzdateien"] = eig
        out["pakete_anzahl"] = len(pk)
        out["lizenz_zusammenfassung"] = {}
        for x in pk:
            out["lizenz_zusammenfassung"][x["einstufung"]] = out["lizenz_zusammenfassung"].get(x["einstufung"], 0) + 1
        out["pakete_mit_risiko"] = [x for x in pk if x["risiko"] != "niedrig"][: a.max_treffer]
        if not pk:
            out["lizenz_hinweis"] = "Keine installierten Pakete gefunden (node_modules oder site-packages). Abhängigkeiten installieren oder Lizenzen aus Manifesten bzw. SBOM bestimmen."
    if a.modus in ("handel", "alle"):
        out["online_handel_fundstellen"] = handel(root, rel)
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
