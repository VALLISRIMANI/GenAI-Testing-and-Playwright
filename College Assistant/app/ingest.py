from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

BASE_DIR = Path(__file__).resolve().parents[1]

DOCUMENTS_DIR = BASE_DIR / "documents"
VECTORSTORE_DIR = BASE_DIR / "vectorstore"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
COLLECTION_NAME = "college_documents"

def ingest_documents():
    documents = []

    if not DOCUMENTS_DIR.exists():
        raise FileNotFoundError("Data not found!")

    print("Documents directory:", DOCUMENTS_DIR)
    print("Vectorstore directory:", VECTORSTORE_DIR)

    for file_path in DOCUMENTS_DIR.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")

        if text.strip():
            print("Loading:", file_path.name)
            
            doc = Document(
                page_content=text,
                metadata={
                    "source": file_path.name,
                    "file_type": "txt",
                    "author": "VSM",
                    "created_at": "2026-12-30"
                }
            )

            documents.append(doc)

    if not documents:
        raise ValueError("No valid documents found!")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(VECTORSTORE_DIR)
    )

    vectorstore.reset_collection()
    vectorstore.add_documents(chunks)

    print("Documents loaded:", len(documents))
    print("Chunks created:", len(chunks))
    print("Vectorstore created successfully!")

if __name__ == "__main__":
    ingest_documents()