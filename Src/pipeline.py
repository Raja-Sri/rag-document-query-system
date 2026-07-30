from Src.load_docs import load_documents
from Src.chunk_docs import optimized_chunking
from Src.embed_store import create_vector_index

def ingest_documents():
    """
    Baseline ingestion pipeline.
    Mirrors sanity-check.py behavior exactly.
    """

    # Load all documents
    documents = load_documents()

    if not documents:
        return

    chunks = optimized_chunking(documents)
    create_vector_index(chunks)