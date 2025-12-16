import faiss
import pickle
from sentence_transformers import SentenceTransformer

index = faiss.read_index("embeddings/faiss.index")

with open("embeddings/metadata.pkl", "rb") as f:
    metadata = pickle.load(f)

model = SentenceTransformer("all-MiniLM-L6-v2")

def recommend(query, k=10):
    q_emb = model.encode([query], normalize_embeddings=True)
    scores, idxs = index.search(q_emb, k * 3)

    results = []
    seen_urls = set()
    seen_types = {"Knowledge": 0, "Personality": 0}

    for idx in idxs[0]:
        item = metadata[idx]
        url = item["url"]
        t = item["test_type"]

        if url in seen_urls:
            continue

        if seen_types.get(t, 0) >= k // 2:
            continue

        results.append(item)
        seen_urls.add(url)
        seen_types[t] = seen_types.get(t, 0) + 1

        if len(results) == k:
            break

    return results

