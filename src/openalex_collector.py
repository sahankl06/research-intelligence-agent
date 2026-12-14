import json
from models import Papermetadata
import requests

def reconstruct_abstract(index):

    if not index:
        return None

    words = []

    for word, positions in index.items():
        for position in positions:
            words.append((position, word))

    words.sort()

    abstract = " ".join(word for position, word in words)

    return abstract

url = "https://api.openalex.org/works"

params = {
    "search": "machine learning",
    "filter": "type:article",
    "per_page": 5
}

response = requests.get(url, params=params)

response.raise_for_status()

data = response.json()

# for  paper in data["results"]:
#     print (paper["title"])
#     print (paper["publication_year"])
#     print(paper["abstract_inverted_index"])
#     print("----------")
papers = []

for paper in data["results"]:

    authors = []

    for authorship in paper["authorships"]:
        authors.append(authorship["author"]["display_name"])

    metadata = Papermetadata(
        title=paper.get("display_name") or paper.get("title"),
        authors=authors,
        year=paper.get("publication_year"),
        doi=paper.get("doi"),
        abstract=reconstruct_abstract(paper.get("abstract_inverted_index")),
        source="OpenAlex"
    )

    papers.append(metadata)

#print(papers[0].model_dump())
papers_data = []

for paper in papers:
    
    papers_data.append(paper.model_dump())

with open("datasets/openalex_papers.json", "w", encoding="utf-8") as file:
    json.dump(papers_data, file, indent=4)

