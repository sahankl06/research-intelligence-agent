
import re
from collections import defaultdict


def normalize_doi(doi):
    if not doi:
        return None

    doi = doi.strip().lower()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
    doi = doi.removeprefix("doi:")
    return doi.strip()


def normalize_arxiv_id(arxiv_id):
    if not arxiv_id:
        return None

    arxiv_id = arxiv_id.strip().lower()
    arxiv_id = re.sub(r"^https?://arxiv\.org/(abs|pdf)/", "", arxiv_id)
    arxiv_id = arxiv_id.removesuffix(".pdf")
    arxiv_id = re.sub(r"v\d+$", "", arxiv_id)
    return arxiv_id


def normalize_title(title):
    if not title:
        return None

    title = title.lower()
    title = re.sub(r"[^a-z0-9]", "", title)
    return title or None


def get_identifiers(paper):
    identifiers = set()

    doi = normalize_doi(paper.get("doi"))
    arxiv_id = normalize_arxiv_id(paper.get("arxiv_id"))
    title = normalize_title(paper.get("title"))

    if doi:
        identifiers.add(("doi", doi))

    if arxiv_id:
        identifiers.add(("arxiv", arxiv_id))

    if title:
        identifiers.add(("title", title))

    return identifiers


def merge_papers(first, second):
    merged = first.copy()

    for key, value in second.items():
        if value is None or value == "":
            continue

        if isinstance(value, list):
            merged[key] = list(dict.fromkeys(
                (merged.get(key) or []) + value
            ))
        elif not merged.get(key):
            merged[key] = value

    return merged


def deduplicate_papers(papers):
    parents = list(range(len(papers)))

    def find(x):
        if parents[x] != x:
            parents[x] = find(parents[x])
        return parents[x]

    def union(a, b):
        root_a = find(a)
        root_b = find(b)

        if root_a != root_b:
            parents[root_b] = root_a

    identifier_map = {}

    # Identify records belonging to the same paper.
    for index, paper in enumerate(papers):
        for identifier in get_identifiers(paper):
            if identifier in identifier_map:
                union(index, identifier_map[identifier])
            else:
                identifier_map[identifier] = index

    # Group records by their final root.
    groups = defaultdict(list)

    for index, paper in enumerate(papers):
        groups[find(index)].append(paper)

    # Merge metadata from duplicate records.
    unique_papers = []

    for group in groups.values():
        merged = group[0]

        for paper in group[1:]:
            merged = merge_papers(merged, paper)

        unique_papers.append(merged)

    return unique_papers
