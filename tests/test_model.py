from src.models import Papermetadata

paper = Papermetadata(
    title="Deep Learning for Remote Sensing",
    authors=["Alex", "Sam"],
    year=2024,
    source="OpenAlex"
)

print(paper)
print(paper.model_dump())