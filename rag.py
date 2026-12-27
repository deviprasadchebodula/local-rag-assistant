import os

from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter

from data_loader import DATA_LOADER
from models import llm, embedding
from prompt import prompt, NOT_FOUND

DB_DIR = "chroma_db"   # vectors are saved on your own disk

# Baseline is 4000 (your old default). For the "after" run: CHUNK_SIZE=1000
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "4000"))
TOP_K = int(os.getenv("TOP_K", "3"))


def get_store(doc_id):
    return Chroma(collection_name=doc_id, embedding_function=embedding,
                  persist_directory=DB_DIR)


def ingest_pdf(pdf_path, doc_id):
    """load -> split -> embed -> store (one collection per PDF)"""
    pages = DATA_LOADER(pdf_path).pdf_load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE,
                                              chunk_overlap=CHUNK_SIZE // 10)
    chunks = splitter.split_documents(pages)
    get_store(doc_id).add_documents(chunks)
    return len(chunks)


def answer_with_sources(question, doc_id):
    docs = get_store(doc_id).similarity_search(question, k=TOP_K)
    # "page" starts at 0, so add 1 to match the PDF viewer
    context = "\n\n".join(
        f"[Source {i}] (PDF page {d.metadata['page'] + 1})\n{d.page_content}"
        for i, d in enumerate(docs, 1))
    answer = (prompt | llm | StrOutputParser()).invoke(
        {"context": context, "question": question}).split("Answer:")[-1].strip()
    return answer, docs


def ask(question, doc_id):
    answer, docs = answer_with_sources(question, doc_id)
    if NOT_FOUND.lower().rstrip(".") in answer.lower():
        return answer
    sources = "\n\n".join(
        f"Source {i}, PDF page {d.metadata['page'] + 1}: "
        f"\"{' '.join(d.page_content.split())}...\""
        for i, d in enumerate(docs, 1))
    return f"{answer}\n\n{sources}"
