"""Run: python evaluate.py yourfile.pdf
Reads questions.csv, writes results_<chunk size>.csv. You fill the last two columns."""
import csv, sys, time, uuid

import ollama
from rag import ingest_pdf, answer_with_sources, CHUNK_SIZE

doc_id = uuid.uuid4().hex
print("Chunks:", ingest_pdf(sys.argv[1], doc_id))
answer_with_sources("warm up", doc_id)   # so model loading is not timed

rows = []
with open("questions.csv", newline="", encoding="utf-8") as f:
    for q in csv.DictReader(f):
        start = time.time()
        answer, docs = answer_with_sources(q["question"], doc_id)
        rows.append({**q, "answer": answer,
                     "pages": " ".join(str(d.metadata["page"] + 1) for d in docs),
                     "seconds": round(time.time() - start, 2),
                     "correct (1/0)": "", "made_up (1/0)": ""})
        print(len(rows), q["question"])

out = f"results_{CHUNK_SIZE}.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)

print("Saved", out)
print("Average seconds:", round(sum(r["seconds"] for r in rows) / len(rows), 2))
for m in ollama.ps().models:
    print("Model memory (GB):", m.model, round(m.size / 1e9, 2))
