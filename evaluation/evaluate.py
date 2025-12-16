import pandas as pd
from retrieval.search import recommend

df = pd.read_excel("data/Gen_AI Dataset.xlsx")

grouped = df.groupby("Query")["Assessment_url"].apply(list)

def recall_at_k(preds, actuals, k=10):
    return len(set(preds[:k]) & set(actuals)) / len(actuals)

scores = []

for query, true_urls in grouped.items():
    preds = recommend(query, k=10)
    pred_urls = [p["url"] for p in preds]
    scores.append(recall_at_k(pred_urls, true_urls))

print("Mean Recall@10:", sum(scores) / len(scores))
