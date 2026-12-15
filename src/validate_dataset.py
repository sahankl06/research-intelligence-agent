import json
from validator import validate_paper

with open("datasets/all_papers.json", "r", encoding="utf-8") as file:
    papers = json.load(file)

valid_papers = []
invalid_papers = []

for paper in papers:
    errors = validate_paper(paper)

    if errors:
        invalid_papers.append({
            "paper": paper,
            "errors": errors
        })
    else:
        valid_papers.append(paper)

with open("datasets/valid_papers.json", "w", encoding="utf-8") as file:
    json.dump(valid_papers, file, indent=4, ensure_ascii=False)

with open("datasets/invalid_papers.json", "w", encoding="utf-8") as file:
    json.dump(invalid_papers, file, indent=4, ensure_ascii=False)

print("Total papers:", len(papers))
print("Valid papers:", len(valid_papers))
print("Invalid papers:", len(invalid_papers))