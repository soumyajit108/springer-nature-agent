from pathlib import Path

import chromadb
import fitz
import requests
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
from langchain_text_splitters import RecursiveCharacterTextSplitter

from services.config import PDF_DIR, TOP_CHUNKS, TOP_PAPERS, VECTOR_DB_DIR


def get_collection(name: str):
    client = chromadb.PersistentClient(path=str(VECTOR_DB_DIR))
    embedding_function = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
    return client.get_or_create_collection(name=name, embedding_function=embedding_function)


def upsert_records(collection, records: list[dict]):
    if not records:
        return

    collection.upsert(
        ids=[record["id"] for record in records],
        documents=[record["document"] for record in records],
        metadatas=[record["metadata"] for record in records],
    )


def find_relevant_papers(collection, query: str) -> tuple[list[str], list[dict]]:
    results = collection.query(
        query_texts=[query],
        n_results=TOP_PAPERS,
        include=["metadatas"],
    )

    ids = results.get("ids", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    return ids, metadatas


def download_pdf(doi: str) -> Path | None:
    pdf_url = f"https://link.springer.com/content/pdf/{doi}.pdf"
    pdf_path = PDF_DIR / f"{doi.replace('/', '_')}.pdf"

    if pdf_path.exists():
        return pdf_path

    response = requests.get(pdf_url, timeout=20)
    content_type = response.headers.get("content-type", "")
    if response.status_code != 200 or "pdf" not in content_type.lower():
        return None

    pdf_path.write_bytes(response.content)
    return pdf_path


def extract_pdf_text(pdf_path: Path) -> str:
    text_parts = []
    with fitz.open(pdf_path) as doc:
        for page in doc:
            text_parts.append(page.get_text())
    return "\n".join(text_parts)


def collect_full_text(dois: list[str]) -> str:
    text_parts = []
    for doi in dois:
        pdf_path = download_pdf(doi)
        if not pdf_path:
            continue
        text_parts.append(extract_pdf_text(pdf_path))
    return "\n".join(text_parts)


def chunk_text(text: str) -> list[str]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    return splitter.split_text(text)


def store_chunks(collection, chunks: list[str]):
    if not chunks:
        return

    collection.upsert(
        ids=[f"text_chunk_{index}" for index in range(len(chunks))],
        documents=chunks,
        metadatas=[{"source": "downloaded_pdf"} for _ in chunks],
    )


def retrieve_context(collection, question: str) -> str:
    results = collection.query(query_texts=[question], n_results=TOP_CHUNKS)
    chunks = results.get("documents", [[]])[0]
    return "\n\n".join(chunks)
