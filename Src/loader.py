from pathlib import Path
from typing import List
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from docx import Document as DocxDocument

def load_pdf(path: Path) -> List[Document]:
    loader = PyPDFLoader(str(path))
    pages = loader.load()

    for page in pages:
        page.metadata["source"] = path.name
        page.metadata["file_type"] = "pdf"
    return pages

def load_docx(path: Path) -> List[Document]:
    doc = DocxDocument(str(path))
    full_text = []
    for para in doc.paragraphs:
        if para.text.strip():
            full_text.append(para.text)
    text = "\n".join(full_text)
    return [
        Document(
            page_content=text,
            metadata={
                "source": path.name,
                "page": 1,
                "file_type": "docx"
            }
        )
    ]

def load_txt(path: Path) -> List[Document]:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    return [
        Document(
            page_content=text,
            metadata={
                "source": path.name,
                "page": 1,
                "file_type": "txt"
            }
        )
    ]

def load_documents(data_dir: Path) -> List[Document]:
    documents: List[Document] = []

    for file_path in data_dir.iterdir():
        suffix = file_path.suffix.lower()
        if suffix == ".pdf":
            documents.extend(load_pdf(file_path))
        elif suffix == ".docx":
            documents.extend(load_docx(file_path))
        elif suffix == ".txt":
            documents.extend(load_txt(file_path))

    return documents