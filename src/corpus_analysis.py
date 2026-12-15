
import json
import os
from collections import Counter

DATASET = "datasets/all_papers.json"
INVALID_DATASET = "datasets/invalid_papers.json"
REPORT = "datasets/corpus_report.json"


def analyze_corpus():
    with open(DATASET, "r", encoding="utf-8") as file:
        papers = json.load(file)

    total = len(papers)

    sources = Counter(
        paper.get("source", "Unknown") for paper in papers
    )

    years = Counter(
        str(paper["year"])
        for paper in papers
        if paper.get("year") is not None
    )

    keyword_counts = Counter(
        keyword
        for paper in papers
        for keyword in (paper.get("keywords") or [])
    )

    coverage = {
        "abstract": sum(bool(p.get("abstract")) for p in papers),
        "doi": sum(bool(p.get("doi")) for p in papers),
        "pdf_url": sum(bool(p.get("pdf_url")) for p in papers),
        "authors": sum(bool(p.get("authors")) for p in papers),
    }

    invalid_count = 0
    if os.path.exists(INVALID_DATASET):
        with open(INVALID_DATASET, "r", encoding="utf-8") as file:
            invalid_count = len(json.load(file))

    report = {
        "total_unique_papers": total,
        "invalid_records": invalid_count,
        "source_distribution": dict(sources),
        "year_distribution": dict(sorted(years.items())),
        "metadata_coverage": {
            field: {
                "count": count,
                "percentage": round(count / total * 100, 2) if total else 0
            }
            for field, count in coverage.items()
        },
        "top_keywords": dict(keyword_counts.most_common(10))
    }

    with open(REPORT, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print(json.dumps(report, indent=4))
    print(f"\nReport saved to {REPORT}")


if __name__ == "__main__":
    analyze_corpus()
