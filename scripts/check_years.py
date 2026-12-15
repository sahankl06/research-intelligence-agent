import json

with open("datasets/all_papers.json", "r", encoding="utf-8") as f:
    papers = json.load(f)

years = [p["year"] for p in papers if p.get("year") is not None]

print("Minimum year:", min(years))
print("Maximum year:", max(years))
print("Papers outside range:", sum(y < 2020 or y > 2026 for y in years))