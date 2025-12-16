from retrieval.search import recommend

results = recommend("Need a Java developer with teamwork skills")

for r in results:
    print(r["name"], r["test_type"])
