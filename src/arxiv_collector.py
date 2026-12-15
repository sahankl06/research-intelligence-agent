import requests
import xml.etree.ElementTree as ET
from models import Papermetadata
import json

url = "https://export.arxiv.org/api/query"

params = {
    "search_query": "all:machine learning",
    "start": 0,
    "max_results": 5
}

response = requests.get(url, params=params)
response.raise_for_status()

#print(response.text)

root = ET.fromstring(response.text)

ns = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom"
}

entries = root.findall("atom:entry", ns)

#print("Number of papers:", len(entries))

first_paper = entries[0]

title = first_paper.find("atom:title", ns).text

#print("Title:", title)

papers = []

for entry in entries:
    title = entry.find("atom:title", ns).text.strip()

    abstract = entry.find("atom:summary", ns).text.strip()

    published = entry.find("atom:published", ns).text
    year = int(published[:4])

    authors = []
    for author in entry.findall("atom:author", ns):
        name = author.find("atom:name", ns).text
        authors.append(name)
    
    doi_element = entry.find("arxiv:doi", ns)
    doi = doi_element.text if doi_element is not None else None

    metadata = Papermetadata(
    title=title,
    authors=authors,
    year=year,
    doi=doi,
    abstract=abstract,
    source="arXiv"
    )

    papers.append(metadata)

#     print(title)
#     print(year)
#     print(authors)
#     print(doi)
#     print("----------")

# print(papers[0].model_dump())
papers_data = [paper.model_dump() for paper in papers]

with open("datasets/arxiv_papers.json", "w", encoding="utf-8") as file:
    json.dump(papers_data, file, indent=4)

print(f"Collected and saved {len(papers)} papers.")