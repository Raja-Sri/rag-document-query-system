from pathlib import Path
from Src.loader import load_documents as unified_load_documents

def load_documents():
    """
    Load PDF, DOCX, and TXT documents from Data/Documents
    Returns a list of LangChain Document objects
    """
    data_dir = Path("Data/Documents")

    if not data_dir.exists():
        raise FileNotFoundError(f"Documents folder not found: {data_dir}")
     
    documents = unified_load_documents(data_dir)
    return documents