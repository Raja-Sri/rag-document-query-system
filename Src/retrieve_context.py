import os
from statistics import mean
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VECTOR_DIR = os.path.join(BASE_DIR, "Vector_Store")

MIN_THRESHOLD = 0.12
THRESHOLD_FACTOR = 0.75

SEED_ACRONYM_MAP = {
    "nlp": "natural language processing",
    "rag": "retrieval augmented generation",
    "llm": "large language model",
    "ai": "artificial intelligence"
}

def seed_expand_query(query: str) -> str:
    q = query.lower()
    for short, full in SEED_ACRONYM_MAP.items():
        if short in q:
            q = q.replace(short, full)
    return q

def retrieve_relevant_context(query: str, k: int = 3):
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        persist_directory=VECTOR_DIR,
        embedding_function=embedding_model,
        collection_name="rag_docs"
    )
    expanded_query = seed_expand_query(query)
    results = vector_store.similarity_search_with_relevance_scores(
        expanded_query, k=10
    )

    if not results:
        return []

    scores = [score for _, score in results]
    avg_score = mean(scores)
    threshold = max(MIN_THRESHOLD, avg_score * THRESHOLD_FACTOR)
    filtered = [
        (doc, score)
        for doc, score in results
        if score >= threshold
    ]

    return filtered[:k]