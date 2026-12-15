import json

with open("datasets/invalid_papers.json", "r", encoding="utf-8") as f:
    invalid = json.load(f)

for item in invalid:
    print("\nTitle:", item["paper"].get("title"))
    print("Errors:", item["errors"])