import os
import sys
import json
from flask import Flask, render_template, request

USE_LLM = True
MAX_CONTEXT_CHARS = 1500
MIN_SOURCE_SCORE = 0.45

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from Src.pipeline import ingest_documents
from Src.retrieve_context import retrieve_relevant_context
from Src.llm_groq import generate_answer as groq_generate

app = Flask(__name__)

DATA_DIR = os.path.join(BASE_DIR, "Data")
DOCS_DIR = os.path.join(DATA_DIR, "Documents")
QUERY_DIR = os.path.join(DATA_DIR, "Queries")
QUERY_FILE = os.path.join(QUERY_DIR, "queries.json")

os.makedirs(DOCS_DIR, exist_ok=True)
os.makedirs(QUERY_DIR, exist_ok=True)

def normalize_text(text: str) -> str:
    if not text:
        return ""
    return " ".join(line.strip() for line in text.splitlines() if line.strip())

def clean_answer_prefix(text: str) -> str:
    if not text:
        return text

    bad_prefixes = [
        "to overcome these limitations,",
        "to overcome this limitation,",
        "to address these limitations,",
        "in order to overcome these limitations,",
        "recent years have seen,"
    ]

    lower = text.lower()
    for p in bad_prefixes:
        if lower.startswith(p):
            text = text[len(p):].strip()
            return text[0].upper() + text[1:]
    return text

def deduplicate_sources(retrieved):
    """
    Remove duplicate (source, page) entries.
    """
    seen = set()
    unique = []

    for doc, score in retrieved:
        metadata = doc.metadata or {}
        source = metadata.get("source", "Unknown document")
        page = metadata.get("page", "N/A")
        key = (source, page)
        if key not in seen:
            seen.add(key)
            unique.append({
                "pdf": source,
                "page": page,
                "score": round(score, 3)
            })
    return unique

@app.route("/", methods=["GET", "POST"])
def index():
    answer = None
    sources = []
    history = []
    current_query = ""
    current_pdf = ""

    if os.path.exists(QUERY_FILE):
        try:
            with open(QUERY_FILE, "r") as f:
                history = json.load(f)[-5:][::-1]
        except json.JSONDecodeError:
            history = []

    if request.method == "POST":
        pdf = request.files.get("pdf")
        if pdf and pdf.filename:
            pdf.save(os.path.join(DOCS_DIR, pdf.filename))
            ingest_documents()
        query = request.form.get("query")
        current_query = query
        current_pdf = pdf.filename if pdf else ""

        if query:
            retrieved = retrieve_relevant_context(query, k=3)
            context = " ".join(
                doc.page_content.strip()
                for doc, _ in retrieved
                if doc.page_content.strip()
            )
            context = normalize_text(context)[:MAX_CONTEXT_CHARS]
            if USE_LLM and context:
                answer = groq_generate(query, context)
                answer = normalize_text(answer)
                answer = clean_answer_prefix(answer)
            else:
                answer = "No relevant context found in the documents."
            if retrieved:
                sources = deduplicate_sources(retrieved)
            else:
                sources = []

    return render_template(
        "index.html",
        answer=answer,
        sources=sources,
        history=history,
        current_query=current_query,
        current_pdf=current_pdf
    )

if __name__ == "__main__":
    app.run(debug=True)