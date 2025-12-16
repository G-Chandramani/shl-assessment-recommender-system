import pandas as pd
from retrieval.search import recommend

df = pd.read_excel("data/Gen_AI Dataset.xlsx")

rows = []
for query in df["Query"].unique():
    results = recommend(query, k=10)
    for r in results:
        rows.append({
            "Query": query,
            "Assessment_url": r["url"]
        })

out = pd.DataFrame(rows)
out.to_csv("submission/predictions.csv", index=False)
print("Saved submission/predictions.csv")
