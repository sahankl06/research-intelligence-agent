from pydantic import BaseModel

class Papermetadata(BaseModel):
    title: str
    authors: list[str]
    year: int | None=None
    doi : str | None=None
    abstract: str | None = None
    source: str

from pydantic import BaseModel, Field
from typing import Optional

class Papermetadata(BaseModel):
    paper_id: Optional[str] = None
    title: str
    authors: list[str] = Field(default_factory=list)
    abstract: Optional[str] = None

    doi: Optional[str] = None
    arxiv_id: Optional[str] = None

    publication_date: Optional[str] = None
    year: Optional[int] = None
    journal_or_conference: Optional[str] = None

    source: str
    paper_url: Optional[str] = None
    pdf_url: Optional[str] = None

    keywords: list[str] = Field(default_factory=list)
    citation_count: Optional[int] = None
