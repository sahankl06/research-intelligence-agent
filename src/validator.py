
import re
from pydantic import ValidationError
from src.models import Papermetadata


def validate_paper(paper):
    errors = []

    # 1. Check title
    if not paper.get("title") or not paper["title"].strip():
        errors.append("Missing title")

    # 2. Check publication year
    year = paper.get("year")
    if year is not None and not (1900 <= year <= 2026):
        errors.append("Invalid publication year")

    # 3. Check authors
    if not paper.get("authors"):
        errors.append("Missing authors")

    # 4. Check DOI format
    doi = paper.get("doi")
    if doi:
        doi_pattern = r"^10\.\d{4,9}/\S+$"
        normalized_doi = re.sub(
            r"^https?://(dx\.)?doi\.org/",
            "",
            doi.strip(),
            flags=re.IGNORECASE
        )
        if not re.match(doi_pattern, normalized_doi):
            errors.append("Malformed DOI")

    # 5. Validate against Pydantic model
    try:
        Papermetadata(**paper)
    except ValidationError as e:
        errors.append(str(e))

    return errors
