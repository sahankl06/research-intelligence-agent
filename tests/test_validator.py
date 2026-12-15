from src.validator import validate_paper

def test_invalid_paper():
    paper = {
        "title": "",
        "authors": [],
        "year": 1800,
        "doi": "invalid-doi",
        "source": "OpenAlex"
    }

    errors = validate_paper(paper)

    assert "Missing title" in errors
    assert "Invalid publication year" in errors
    assert "Missing authors" in errors
    assert "Malformed DOI" in errors