
import pytest
import requests
from unittest.mock import patch, Mock

from src.openalex_collector import collect_openalex


@patch("src.openalex_collector.requests.get")
def test_openalex_success(mock_get):
    response = Mock()
    response.json.return_value = {
        "results": [
            {
                "id": "https://openalex.org/W123",
                "display_name": "AI Research",
                "authorships": [],
                "abstract_inverted_index": {
                    "Artificial": [0],
                    "Intelligence": [1]
                },
                "publication_date": "2024-01-01",
                "publication_year": 2024,
                "primary_location": {
                    "landing_page_url": "https://example.com/paper",
                    "pdf_url": "https://example.com/paper.pdf",
                    "source": {"display_name": "Test Journal"}
                },
                "keywords": [],
                "cited_by_count": 10
            }
        ]
    }
    response.raise_for_status.return_value = None
    mock_get.return_value = response

    papers = collect_openalex("AI", limit=1)

    assert len(papers) == 1
    assert papers[0]["title"] == "AI Research"
    assert papers[0]["year"] == 2024
    assert papers[0]["source"] == "OpenAlex"


@patch("src.openalex_collector.requests.get")
def test_openalex_empty_response(mock_get):
    response = Mock()
    response.json.return_value = {"results": []}
    response.raise_for_status.return_value = None
    mock_get.return_value = response

    papers = collect_openalex("AI", limit=10)

    assert papers == []


@patch("src.openalex_collector.requests.get")
def test_openalex_timeout(mock_get):
    mock_get.side_effect = requests.exceptions.Timeout

    with pytest.raises(requests.exceptions.Timeout):
        collect_openalex("AI", limit=10)


from src.arxiv_collector import collect_arxiv


ARXIV_XML = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom"
      xmlns:arxiv="http://arxiv.org/schemas/atom">

    <entry>
        <id>https://arxiv.org/abs/2401.12345</id>
        <title>AI Research Paper</title>
        <summary>This paper explores artificial intelligence.</summary>
        <published>2024-01-15T12:00:00Z</published>

        <author>
            <name>John Smith</name>
        </author>

        <arxiv:doi>10.1234/test</arxiv:doi>

        <link title="pdf"
              href="https://arxiv.org/pdf/2401.12345"/>
    </entry>
</feed>
"""


@patch("src.arxiv_collector.requests.get")
@patch("src.arxiv_collector.time.sleep")
def test_arxiv_success(mock_sleep, mock_get):
    response = Mock()
    response.text = ARXIV_XML
    response.raise_for_status.return_value = None
    mock_get.return_value = response

    papers = collect_arxiv("AI", limit=1)

    assert len(papers) == 1
    assert papers[0]["title"] == "AI Research Paper"
    assert papers[0]["year"] == 2024
    assert papers[0]["authors"] == ["John Smith"]
    assert papers[0]["source"] == "arXiv"
    assert papers[0]["doi"] == "10.1234/test"


@patch("src.arxiv_collector.requests.get")
@patch("src.arxiv_collector.time.sleep")
def test_arxiv_empty_response(mock_sleep, mock_get):
    response = Mock()
    response.text = """<?xml version="1.0"?>
    <feed xmlns="http://www.w3.org/2005/Atom"></feed>"""

    response.raise_for_status.return_value = None
    mock_get.return_value = response

    papers = collect_arxiv("AI", limit=10)

    assert papers == []


@patch("src.arxiv_collector.requests.get")
@patch("src.arxiv_collector.time.sleep")
def test_arxiv_timeout(mock_sleep, mock_get):
    mock_get.side_effect = requests.exceptions.Timeout

    with pytest.raises(requests.exceptions.Timeout):
        collect_arxiv("AI", limit=10)
