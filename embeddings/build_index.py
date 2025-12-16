import pandas as pd
import faiss
import numpy as np
import pickle
import os
from sentence_transformers import SentenceTransformer

os.makedirs("embeddings", exist_ok=True)

df = pd.read_csv("data/shl_assessments.csv")

df["text"] = (
    df["name"] + ". " +
    df["description"] +
    ". Test Type: " + df["test_type"]
)

texts = df["text"].tolist()

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(
    texts,
    normalize_embeddings=True,
    show_progress_bar=True
)

embeddings = np.array(embeddings).astype("float32")

index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)

faiss.write_index(index, "embeddings/faiss.index")

with open("embeddings/metadata.pkl", "wb") as f:
    pickle.dump(df[["name", "url", "test_type"]].to_dict("records"), f)

print(f"Index built with {index.ntotal} assessments")
