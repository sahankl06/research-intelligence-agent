
import requests
import time
import xml.etree.ElementTree as ET
from src.models import Papermetadata


def collect_arxiv(topic, limit=10, start_year=None, end_year=None):
    url = "https://export.arxiv.org/api/query"

    batch_size = 100
    start = 0
    papers = []

    ns = {
        "atom": "http://www.w3.org/2005/Atom",
        "arxiv": "http://arxiv.org/schemas/atom"
    }

    while len(papers) < limit:

        remaining = limit - len(papers)

        search_query = f'all:"{topic}"'

        if start_year and end_year:
            search_query += (
                f' AND submittedDate:[{start_year}01010000 '
                f'TO {end_year}12312359]'
            )
        elif start_year:
            search_query += (
                f' AND submittedDate:[{start_year}01010000 TO 999912312359]'
            )
        elif end_year:
            search_query += (
                f' AND submittedDate:[000101010000 TO {end_year}12312359]'
            )

        params = {
            "search_query": search_query,
            "start": start,
            "max_results": min(remaining, batch_size)
        }

        # Respect arXiv API request interval
        time.sleep(3)

        response = requests.get(url, params=params, timeout=60)
        response.raise_for_status()

        root = ET.fromstring(response.text)
        entries = root.findall("atom:entry", ns)

        if not entries:
            break

        for entry in entries:
            paper_url = entry.find("atom:id", ns).text.strip()
            published = entry.find("atom:published", ns).text

            authors = [
                a.find("atom:name", ns).text
                for a in entry.findall("atom:author", ns)
            ]

            doi_element = entry.find("arxiv:doi", ns)
            doi = doi_element.text if doi_element is not None else None

            pdf_url = next(
                (
                    link.attrib["href"]
                    for link in entry.findall("atom:link", ns)
                    if link.attrib.get("title") == "pdf"
                ),
                None
            )

            metadata = Papermetadata(
                paper_id=paper_url,
                title=entry.find("atom:title", ns).text.strip(),
                authors=authors,
                abstract=entry.find("atom:summary", ns).text.strip(),
                doi=doi,
                arxiv_id=paper_url.split("/")[-1],
                publication_date=published[:10],
                year=int(published[:4]),
                source="arXiv",
                paper_url=paper_url,
                pdf_url=pdf_url
            )

            papers.append(metadata.model_dump())

        print(f"arXiv collected: {len(papers)}/{limit}")

        start += len(entries)

    return papers
