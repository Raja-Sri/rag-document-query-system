from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import os

PDF_PATH = "Data/Documents/Embedded system Notes.pdf"
VECTOR_DIR = "Vector_Store_SANITY"

print("Loading PDF...")
docs = PyPDFLoader(PDF_PATH).load()

print("Splitting...")
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
chunks = splitter.split_documents(docs)

print("Embedding...")
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db = Chroma.from_documents(chunks, embeddings, persist_directory=VECTOR_DIR)

print("Querying...")
results = db.similarity_search("what is an embedded system", k=1)

print("\n--- RESULT ---")
print(results[0].page_content[:500])