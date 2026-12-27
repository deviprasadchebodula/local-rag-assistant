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
