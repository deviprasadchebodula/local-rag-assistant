"""Local models only. No API keys, no cloud calls while answering."""
import os
from langchain_ollama import ChatOllama
from langchain_huggingface import HuggingFaceEmbeddings

LLM_MODEL = os.getenv("LLM_MODEL", "llama3.2:3b")   # about 3.2 billion parameters
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

llm = ChatOllama(model=LLM_MODEL, temperature=0, num_ctx=8192)
embedding = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
