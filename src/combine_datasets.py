import json
import os

def load_papers(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    return []

openalex_papers = load_papers("datasets/openalex_papers.json")
arxiv_papers = load_papers("datasets/arxiv_papers.json")

all_papers = openalex_papers + arxiv_papers

unique_papers = []
seen = set()

for paper in all_papers:
    identifier = paper["doi"] or paper["title"].strip().lower()

    if identifier not in seen:
        seen.add(identifier)
        unique_papers.append(paper)

with open("datasets/all_papers.json", "w", encoding="utf-8") as file:
    json.dump(unique_papers, file, indent=4)

print("OpenAlex:", len(openalex_papers))
print("arXiv:", len(arxiv_papers))
print("Unique papers:", len(unique_papers))