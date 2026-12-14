from src.models import Papermetadata

def test_paper_metadata():
    paper = Papermetadata(
        title="Deep Learning for Remote Sensing",
        authors=["Alex", "Sam"],
        year=2024,
        source="OpenAlex"
    )

    assert paper.title == "Deep Learning for Remote Sensing"
    assert paper.year == 2024
    assert len(paper.authors) == 2

def test_model_dump():
    paper = Papermetadata(
        title="Test Paper",
        authors=["Alex"],
        source="OpenAlex"
    )

    data = paper.model_dump()

    assert isinstance(data, dict)
    assert data["title"] == "Test Paper"