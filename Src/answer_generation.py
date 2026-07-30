import os
import re

def _split_sentences(text):
    return re.split(r'(?<=[.!?])\s+', text)

def _is_definition_sentence(sentence):
    s = sentence.lower().strip()
    if s.startswith((
        "to overcome",
        "in order to",
        "this paper",
        "we propose",
        "in this work",
        "recent years",
        "has emerged"
    )):
        return False
    definition_patterns = [
        " is a ",
        " is an ",
        " is the ",
        " refers to ",
        " can be defined as "
    ]
    return any(p in s for p in definition_patterns)

def _clean_sentences(sentences):
    blacklist_phrases = [
        "to overcome these limitations",
        "has emerged as",
        "this paper",
        "we propose",
        "in this work",
        "motivation",
        "recent years have seen"
    ]
    clean = []
    for s in sentences:
        s = s.strip()
        if len(s) < 40:
            continue
        if any(b in s.lower() for b in blacklist_phrases):
            continue
        clean.append(s)
    return clean

def generate_answer(query, retrieved_chunks):
    if not retrieved_chunks:
        return (
            "The document does not contain enough information to answer this question clearly.",
            [],
            []
        )
    combined_text = " ".join(
        doc.page_content.strip()
        for doc, _ in retrieved_chunks
        if doc.page_content.strip()
    )
    sentences = _split_sentences(combined_text)
    sentences = _clean_sentences(sentences)
    if not sentences:
        return (
            "Relevant information was found, but it could not be summarized clearly.",
            _build_sources(retrieved_chunks),
            []
        )
    q = query.lower()
    is_definition_query = q.startswith(("what is", "define", "meaning of"))

    if is_definition_query:
        definition_sentences = [
            s for s in sentences if _is_definition_sentence(s)
        ]

        if definition_sentences:
            definition = definition_sentences[0]
            explanation = " ".join(sentences[1:3])
            answer = f"{definition} {explanation}".strip()
        else:
            answer = " ".join(sentences[:2])
    else:
        answer = " ".join(sentences[:2])

    if answer.lower().startswith("to overcome"):
        answer = " ".join(sentences[1:3])

    return (
        answer,
        _build_sources(retrieved_chunks),
        []
    )

def _build_sources(retrieved_chunks):
    unique = {}
    for doc, score in retrieved_chunks:
        pdf = os.path.basename(doc.metadata.get("source"))
        page = doc.metadata.get("page")
        key = f"{pdf}_{page}"
        if key not in unique:
            unique[key] = {
                "pdf": pdf,
                "page": page,
                "score": round(score, 3)
            }

    return list(unique.values())