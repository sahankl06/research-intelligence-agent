from pydantic import BaseModel

class Papermetadata(BaseModel):
    title: str
    authors: list[str]
    year: int | None=None
    doi : str | None=None
    abstract: str | None = None
    source: str
