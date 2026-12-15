
import json
import csv
import os
import re
import time
import requests

from src.openalex_collector import collect_openalex
from src.arxiv_collector import collect_arxiv
from src.validator import validate_paper
from src.deduplication import deduplicate_papers

def collect_with_retries(source_name, collector, topic, limit,
                         start_year, end_year, max_attempts=3):

    for attempt in range(1, max_attempts + 1):
        try:
            print(f"\nCollecting from {source_name} (attempt {attempt})...")

            papers = collector(topic, limit, start_year, end_year)

            print(f"{source_name} successfully collected {len(papers)} papers.")
            return papers, None

        except requests.exceptions.RequestException as error:
            print(f"{source_name} failed: {error}")

            if attempt < max_attempts:
                delay = 2 ** attempt
                print(f"Retrying in {delay} seconds...")
                time.sleep(delay)

    print(f"{source_name} failed after {max_attempts} attempts.")
    return [], f"Failed after {max_attempts} attempts"

def run_pipeline(topic, limit=10, start_year=None, end_year=None):
    os.makedirs("datasets", exist_ok=True)

    print("Collecting from OpenAlex...")
    openalex, openalex_error = collect_with_retries(
        "OpenAlex",
        collect_openalex,
        topic,
        limit,
        start_year,
        end_year
    )

    print("Collecting from arXiv...")
    arxiv, arxiv_error = collect_with_retries(
        "arXiv",
        collect_arxiv,
        topic,
        limit,
        start_year,
        end_year
    )

    new_papers = openalex + arxiv

    existing_file = "datasets/all_papers.json"

    if os.path.exists(existing_file):
        with open(existing_file, "r", encoding="utf-8") as f:
            existing = json.load(f)
    else:
        existing = []

    combined = existing + new_papers

    unique_papers = deduplicate_papers(combined)

    valid = []
    invalid = []

    for paper in unique_papers:
        errors = validate_paper(paper)

        if errors:
            invalid.append({
            "paper": paper,
            "errors": errors
        })
        else:
            valid.append(paper)

    with open(existing_file, "w", encoding="utf-8") as f:
        json.dump(valid, f, indent=4, ensure_ascii=False)

    with open("datasets/invalid_papers.json", "w", encoding="utf-8") as f:
        json.dump(invalid, f, indent=4, ensure_ascii=False)

    fieldnames = list(dict.fromkeys(
        key
        for paper in valid
        for key in paper.keys()
    ))

    with open("datasets/all_papers.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(valid)

    print("\nCollection complete!")
    print("OpenAlex results:", len(openalex))
    print("arXiv results:", len(arxiv))
    print("Total valid unique papers:", len(valid))
    print("Invalid records:", len(invalid))

    print("\nSource failure summary:")

    if openalex_error:
        print("OpenAlex:", openalex_error)

    if arxiv_error:
        print("arXiv:", arxiv_error)

    if not openalex_error and not arxiv_error:
        print("Both sources completed successfully.")


if __name__ == "__main__":
    topic = input("Enter research topic: ")
    limit = int(input("Maximum papers per source: "))

    start = input("Start year (leave blank for none): ").strip()
    end = input("End year (leave blank for none): ").strip()

    start_year = int(start) if start else None
    end_year = int(end) if end else None

    if start_year and end_year and start_year > end_year:
        raise ValueError("Start year cannot be greater than end year")

    run_pipeline(topic, limit, start_year, end_year)
