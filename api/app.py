from fastapi import FastAPI
from retrieval.search import recommend

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/recommend")
def recommend_api(payload: dict):
    query = payload.get("query", "")
    results = recommend(query, k=10)
    return {
        "results": [
            {"name": r["name"], "url": r["url"]}
            for r in results
        ]
    }
