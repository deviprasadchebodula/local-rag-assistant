# On-device PDF question answering

llama3.2:3b (Ollama) + all-MiniLM-L6-v2 + Chroma + FastAPI. No API keys.
Internet is needed only for the first download.

## Run
1. Install Ollama from https://ollama.com, then: `ollama pull llama3.2:3b`
2. `python3 -m venv .venv && source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. `uvicorn app:app`
5. Open http://127.0.0.1:8000, upload a PDF, ask.

## Test
Fill `questions.csv`, then:

    python evaluate.py yourfile.pdf
    CHUNK_SIZE=1000 python evaluate.py yourfile.pdf

## Results (25 questions)
| Measure | Chunk 4000 | Chunk 1000 |
|---|---|---|
| Correct | 23/25 | 17/25 |
| Made-up answers | 0/25 | 5/25 |
| Average seconds | 4.22 | 2.66 |
| Model memory (GB) | 3.02 | 3.02 |

## Worst failures and next fixes
1. Physics-I course code was wrong (1000): add keyword search.
2. Counted credits as courses (1000): keep tables with their headings.
3. EEC 202 answered with EEC 402 (4000): match course codes exactly.
