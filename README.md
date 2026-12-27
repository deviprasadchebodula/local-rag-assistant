# On-device PDF Question Answering Assistant

Ask questions about a PDF and get an answer with the page and passage behind it. The language model, the embedding model and the database all run on your own laptop. No API keys.

**Test document:** AICTE Model Curriculum, B.Tech CSE (Artificial Intelligence and Data Science)

## Why on device

A university's records, exam material and internal documents can stay on its own computers. Internet is needed only for the first download.

## Architecture

```mermaid
flowchart TD
    subgraph Laptop
        A[PDF upload] --> B[PyPDFLoader reads pages]
        B --> C[Split into chunks]
        C --> D[MiniLM embeddings]
        D --> E[(Chroma database)]
        Q[Question] --> F[MiniLM embeddings]
        F --> G[Find 3 closest chunks]
        E --> G
        G --> H[Prompt: answer only from these chunks]
        H --> I[llama3.2:3b on Ollama]
        I --> J[Answer with page and passage]
    end
```

**How it works**

1. **Read.** The PDF is loaded page by page, so every chunk remembers its page number.
2. **Split.** Pages are cut into chunks (default 4000 characters, 10% overlap).
3. **Index.** Each chunk becomes a list of numbers (an embedding) and is saved in Chroma.
4. **Search.** The question is embedded the same way, and the 3 closest chunks are picked.
5. **Answer.** The model is told to use only those chunks, or reply "Not found in the document."
6. **Show proof.** The app lists the page number and passage for each retrieved chunk.

## Components

| Part | Choice | Reason |
|---|---|---|
| Language model | llama3.2:3b (about 3.2 billion parameters) | Under the 4 billion limit and runs on a laptop |
| Embeddings | all-MiniLM-L6-v2 | Small and runs locally |
| Database | Chroma | Stored on local disk |
| Backend | FastAPI | Simple upload and ask endpoints |
| Frontend | HTML page | No build step |

## Run it

Needs Python 3.12 and [Ollama](https://ollama.com).

```bash
git clone https://github.com/deviprasadchebodula/local-rag-assistant.git
cd local-rag-assistant
ollama pull llama3.2:3b
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app:app
```

Open http://127.0.0.1:8000, upload a PDF and ask a full question. Each question is answered on its own.

To run offline after the first successful run:

```bash
HF_HUB_OFFLINE=1 python -m uvicorn app:app
```

## Evaluation

25 questions: 10 easy, 10 hard, 5 whose answer is not in the document. One change was tested: chunk size.

```bash
python evaluate.py yourfile.pdf                   # 4000
CHUNK_SIZE=1000 python evaluate.py yourfile.pdf   # 1000
```

| Measure | Chunk 4000 (used) | Chunk 1000 |
|---|---|---|
| Correct | 23/25 | 17/25 |
| Easy | 9/10 | 8/10 |
| Hard | 9/10 | 4/10 |
| Not in document, refused | 5/5 | 5/5 |
| Made-up answers | 0/25 | 5/25 |
| Average response time | 4.22 s | 2.66 s |
| Model memory | 3.02 GB | 3.02 GB |

I expected smaller chunks to do better, because MiniLM reads only the first 256 tokens of a chunk. They were faster but less accurate. A likely reason is that tables were separated from their headings.

## Worst failures and next fixes

| Failure | Next fix |
|---|---|
| Physics-I course code answered wrongly (1000) | Add keyword search alongside embeddings |
| Said 45 courses instead of 11, mixing up credits and courses (1000) | Keep each table with its headings |
| Asked about EEC 202, described EEC 402 (4000) | Match course codes exactly |

## Limitations

- The test questions cover only a few sections of the document.
- Scanned PDFs without a text layer are not supported.
- Follow-up questions are not remembered.
- The sources shown are the retrieved chunks, so not all of them support the answer.
