import json
import os

def save_papers(new_papers, filename):

    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            existing_papers = json.load(file)
    else:
        existing_papers = []

    combined = existing_papers + new_papers

    unique_papers = []
    seen = set()

    for paper in combined:
        doi = paper.get("doi")

        if doi:
            identifier = doi.lower().replace("https://doi.org/", "").replace("http://doi.org/", "")
        else:
            identifier = paper["title"].strip().lower()

        if identifier not in seen:
            seen.add(identifier)
            unique_papers.append(paper)

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(unique_papers, file, indent=4, ensure_ascii=False)

    print("Total unique papers:", len(unique_papers))