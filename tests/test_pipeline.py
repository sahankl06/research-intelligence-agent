
import requests
from unittest.mock import Mock, patch

from src.collection_pipeline import collect_with_retries


def test_retry_then_success():
    collector = Mock(
        side_effect=[
            requests.exceptions.Timeout(),
            [{"title": "AI Research"}]
        ]
    )

    with patch("src.collection_pipeline.time.sleep"):
        papers, error = collect_with_retries(
            "OpenAlex", collector, "AI", 10, None, None
        )

    assert len(papers) == 1
    assert error is None
    assert collector.call_count == 2


def test_all_retries_fail():
    collector = Mock(
        side_effect=requests.exceptions.Timeout()
    )

    with patch("src.collection_pipeline.time.sleep"):
        papers, error = collect_with_retries(
            "OpenAlex", collector, "AI", 10, None, None
        )

    assert papers == []
    assert error is not None
    assert collector.call_count == 3


import json
from src.collection_pipeline import run_pipeline


def test_arxiv_continues_when_openalex_fails(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with patch(
        "src.collection_pipeline.collect_openalex",
        side_effect=requests.exceptions.Timeout()
    ), patch(
        "src.collection_pipeline.collect_arxiv",
        return_value=[
            {
                "paper_id": "arxiv-123",
                "title": "AI Research",
                "authors": ["John Smith"],
                "abstract": "Research on AI",
                "source": "arXiv",
                "year": 2024
            }
        ]
    ), patch("src.collection_pipeline.time.sleep"):

        run_pipeline("AI", 1)

    with open("datasets/all_papers.json", "r", encoding="utf-8") as f:
        papers = json.load(f)

    assert len(papers) == 1
    assert papers[0]["source"] == "arXiv"
