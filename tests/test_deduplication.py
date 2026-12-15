
from src.deduplication import deduplicate_papers


def test_duplicate_doi():
    papers = [
        {"title": "Paper A", "doi": "10.1234/test", "source": "OpenAlex"},
        {"title": "Paper A", "doi": "https://doi.org/10.1234/test", "source": "arXiv"}
    ]

    result = deduplicate_papers(papers)

    assert len(result) == 1


def test_duplicate_title():
    papers = [
        {"title": "Deep Learning for NLP", "source": "OpenAlex"},
        {"title": "Deep Learning for NLP", "source": "arXiv"}
    ]

    result = deduplicate_papers(papers)

    assert len(result) == 1


def test_different_papers():
    papers = [
        {"title": "Paper A", "doi": "10.1234/a"},
        {"title": "Paper B", "doi": "10.1234/b"}
    ]

    result = deduplicate_papers(papers)

    assert len(result) == 2

