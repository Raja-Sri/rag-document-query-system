from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

def optimized_chunking(documents, scope="current"):
    """
    Content-aware + dynamic chunking
    Adjusts chunk size based on document length & density
    """
    total_chars = sum(len(doc.page_content) for doc in documents)

    # chunk size dynamically ---
    if total_chars < 20_000:
        chunk_size = 350
        chunk_overlap = 70
    elif total_chars < 100_000:
        chunk_size = 500
        chunk_overlap = 100
    else:
        chunk_size = 700
        chunk_overlap = 12
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""])

    chunks = splitter.split_documents(documents)

    for chunk in chunks:
        chunk.metadata["doc_scope"] = scope
        source = chunk.metadata.get("source", "")
        pdf_name = os.path.basename(source)
        chunk.metadata["source_pdf"] = pdf_name

    return chunks