#!/usr/bin/env python3
"""suhling screening ai: findet KI-Komponenten im Quellcode (Inventar für die KI-Verordnung).

Nur Standardbibliothek, kein Netzwerkzugriff. Gibt JSON aus.
Aufruf: python3 ai_scan.py [PFAD] [--max-treffer N]
"""
import argparse, json, os, re, sys

SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", ".next", "target", "__pycache__",
             ".venv", "venv", ".idea", ".vscode", "coverage", ".gradle", ".terraform", ".cache"}
TEXT_EXT = {".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".kt", ".go", ".rb", ".php",
            ".cs", ".swift", ".rs", ".yaml", ".yml", ".json", ".toml", ".env", ".ipynb", ".tf", ".dart",
            ".vue", ".svelte", ".txt", ".cfg", ".ini", ".md", ".prompt", ".jinja", ".j2"}
MODEL_EXT = {".onnx": "ONNX-Modell", ".pt": "PyTorch-Modell", ".pth": "PyTorch-Modell", ".safetensors": "Safetensors-Modell",
             ".gguf": "GGUF-Modell (lokales LLM)", ".h5": "Keras-Modell", ".pkl": "Pickle (evtl. Modell)",
             ".joblib": "scikit-learn-Modell", ".tflite": "TensorFlow-Lite-Modell", ".mlmodel": "Core-ML-Modell",
             ".pb": "TensorFlow-Modell"}

# (anbieter/bibliothek, art, regex)
LIBS = [
    ("OpenAI", "GenAI-API (USA)", r"\bopenai\b|api\.openai\.com|OPENAI_API_KEY"),
    ("Azure OpenAI", "GenAI-API (Azure, Region prüfen)", r"AzureOpenAI|openai\.azure\.com|AZURE_OPENAI"),
    ("Anthropic Claude", "GenAI-API (USA/Cloud-Region prüfen)", r"\banthropic\b|api\.anthropic\.com|ANTHROPIC_API_KEY|claude-[a-z0-9-]+"),
    ("Google Gemini / Vertex AI", "GenAI-API", r"google\.generativeai|@google/genai|vertexai|generativelanguage\.googleapis|GEMINI_API_KEY"),
    ("AWS Bedrock", "GenAI-API (Region prüfen)", r"bedrock-runtime|BedrockRuntime|@aws-sdk/client-bedrock"),
    ("Mistral", "GenAI-API (EU)", r"\bmistralai\b|api\.mistral\.ai"),
    ("Aleph Alpha", "GenAI-API (DE)", r"aleph_alpha|aleph-alpha"),
    ("Cohere", "GenAI-API", r"\bcohere\b"),
    ("Hugging Face", "Modelle/Inference", r"\btransformers\b|huggingface_hub|api-inference\.huggingface|from_pretrained\("),
    ("Ollama / lokales LLM", "lokales LLM", r"\bollama\b|llama_cpp|llama-cpp|vllm|localhost:11434"),
    ("LangChain / LlamaIndex", "LLM-Framework", r"\blangchain\b|llama_index|llamaindex|@langchain/"),
    ("Vektordatenbank", "RAG-Speicher", r"\bpinecone\b|weaviate|qdrant|chromadb|pgvector|milvus|faiss"),
    ("PyTorch / TensorFlow / Keras", "eigenes ML-Modell", r"\bimport torch\b|\btensorflow\b|\bkeras\b|\bjax\b"),
    ("scikit-learn / XGBoost", "klassisches ML", r"\bsklearn\b|scikit-learn|\bxgboost\b|\blightgbm\b"),
    ("Gesichts-/Biometrieerkennung", "Biometrie – Art. 5/Anhang III prüfen", r"face_recognition|deepface|insightface|rekognition|FaceDetector|face-api"),
    ("Emotionserkennung", "Art. 5 Abs. 1 lit. f prüfen", r"(?i)emotion_?(recognition|detection|analysis)|fer\b|affectiva"),
    ("Spracherkennung / TTS", "Audio-KI", r"\bwhisper\b|speech_to_text|SpeechRecognizer|elevenlabs|text_to_speech"),
    ("Bild-/Videogenerierung", "GenAI Bild/Video – Kennzeichnung Art. 50", r"dall-e|dalle|stable[_-]?diffusion|diffusers|midjourney|images\.generate|replicate"),
    ("Chatbot-UI", "Interaktion mit Menschen – Art. 50 Abs. 1", r"(?i)chatbot|chat_?widget|assistant_?message|useChat\(|role\s*:\s*['\"]assistant"),
    ("Chat-Schnittstelle", "Menschen chatten vermutlich mit KI – Art. 50 Abs. 1 prüfen", r"(?i)(app|router|server)\.(post|get|route)\(\s*['\"`][^'\"`]*(chat|ask|assistant|support|bot|frage)|chat\.completions\.create|messages\.create\(|responses\.create\("),
]
USE_HINTS = [
    ("Bewerber/Personal (Anhang III Nr. 4)", r"(?i)\b(applicant|bewerb|candidate|recruit|hiring|cv_?pars|lebenslauf|employee_?score|performance_?review)\w*"),
    ("Kreditwürdigkeit/Versicherung (Anhang III Nr. 5)", r"(?i)\b(credit_?score|bonit|scoring|kreditw|underwriting|insurance_?risk|risk_?premium)\w*"),
    ("Bildung/Prüfungen (Anhang III Nr. 3)", r"(?i)\b(exam_?grad|student_?assess|proctor|prüfungsbewert|zulassung)\w*"),
    ("Biometrie (Anhang III Nr. 1)", r"(?i)\b(biometric|face_?match|gesichtserkenn)\w*"),
    ("Kritische Infrastruktur (Anhang III Nr. 2)", r"(?i)\b(grid_?control|scada|wasserversorg|stromnetz|traffic_?control)\w*"),
    ("Zugang zu öffentlichen Leistungen (Anhang III Nr. 5)", r"(?i)\b(sozialleist|benefit_?eligib|anspruchspr)\w*"),
    ("Profiling von Personen", r"(?i)\b(profil(e|ing)_?score|user_?segment|propensity|churn_?predict)\w*"),
    ("Personenbezogene Daten im Prompt", r"(?i)(prompt|messages?)[^\n]{0,80}(email|name|user\.|customer|kunde|patient)"),
    ("Prompt-Injection-Risiko: Eingabe direkt im Prompt", r"(?i)(prompt|system|content)\s*[:=]\s*f?[\"'`][^\n]*(\{|\$\{)(req|request|user_?input|body|query|message)"),
    ("Modellausgabe ungeprüft ausgeführt", r"(?i)(eval|exec|innerHTML|dangerouslySetInnerHTML|subprocess|execute)\s*\(?[^\n]{0,40}(completion|response|output|choices|content)"),
]


def iter_files(root):
    for dp, dn, fns in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for fn in fns:
            yield os.path.join(dp, fn), fn


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pfad", nargs="?", default=".")
    ap.add_argument("--max-treffer", type=int, default=400)
    a = ap.parse_args()
    root = os.path.abspath(a.pfad or ".")
    komponenten, hinweise, modelle, prompts = {}, [], [], []
    for p, fn in iter_files(root):
        r = os.path.relpath(p, root)
        ext = os.path.splitext(fn)[1].lower()
        if ext in MODEL_EXT:
            try:
                modelle.append({"datei": r, "typ": MODEL_EXT[ext], "groesse_mb": round(os.path.getsize(p) / 1e6, 1)})
            except OSError:
                pass
            continue
        if re.search(r"(?i)prompt", fn) or "/prompts/" in r.replace(os.sep, "/"):
            prompts.append(r)
        if ext not in TEXT_EXT and not fn.startswith(".env"):
            continue
        try:
            if os.path.getsize(p) > 1_000_000:
                continue
            lines = open(p, encoding="utf-8", errors="ignore").read().splitlines()
        except OSError:
            continue
        for i, line in enumerate(lines, 1):
            if len(line) > 800:
                continue
            for name, art, pat in LIBS:
                if re.search(pat, line):
                    k = komponenten.setdefault(name, {"art": art, "fundstellen": []})
                    if len(k["fundstellen"]) < 8:
                        k["fundstellen"].append(f"{r}:{i}")
            for name, pat in USE_HINTS:
                if re.search(pat, line):
                    hinweise.append({"hinweis": name, "datei": r, "zeile": i, "auszug": line.strip()[:140]})
    out = {"werkzeug": "suhling screening ai", "pfad": root,
           "ki_komponenten": komponenten, "modelldateien": modelle[:100], "prompt_dateien": prompts[:100],
           "hinweise_gesamt": len(hinweise), "hinweise": hinweise[: a.max_treffer]}
    out["zusammenfassung"] = {}
    for h in hinweise:
        out["zusammenfassung"][h["hinweis"]] = out["zusammenfassung"].get(h["hinweis"], 0) + 1
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
