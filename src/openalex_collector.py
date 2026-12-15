
import requests
from src.models import Papermetadata


def reconstruct_abstract(index):
    if not index:
        return None

    words = []
    for word, positions in index.items():
        for position in positions:
            words.append((position, word))

    words.sort()
    return " ".join(word for position, word in words)


def collect_openalex(topic, limit=10, start_year=None, end_year=None):
    url = "https://api.openalex.org/works"

    papers = []
    page = 1
    page_size = 100

    while len(papers) < limit:

        remaining = limit - len(papers)

        filters = ["type:article"]

        if start_year:
            filters.append(f"from_publication_date:{start_year}-01-01")

        if end_year:
            filters.append(f"to_publication_date:{end_year}-12-31")

        params = {
            "search": topic,
            "filter": ",".join(filters),
            "per_page": min(remaining, page_size),
            "page": page
        }

        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        results = response.json()["results"]

        if not results:
            break

        for paper in results:
            authors = [
                a["author"]["display_name"]
                for a in paper.get("authorships", [])
            ]

            location = paper.get("primary_location") or {}
            venue = location.get("source") or {}

            metadata = Papermetadata(
                paper_id=paper.get("id"),
                title=paper.get("display_name") or paper.get("title"),
                authors=authors,
                abstract=reconstruct_abstract(
                    paper.get("abstract_inverted_index")
                ),
                doi=paper.get("doi"),
                publication_date=paper.get("publication_date"),
                year=paper.get("publication_year"),
                journal_or_conference=venue.get("display_name"),
                source="OpenAlex",
                paper_url=location.get("landing_page_url") or paper.get("id"),
                pdf_url=location.get("pdf_url"),
                keywords=[
                    k["display_name"]
                    for k in paper.get("keywords", [])
                    if k.get("display_name")
                ],
                citation_count=paper.get("cited_by_count")
            )

            papers.append(metadata.model_dump())

        print(f"OpenAlex collected: {len(papers)}/{limit}")

        page += 1

    return papers
