
# Research Intelligence Agent

An intelligent research assistant designed to collect, organize, and analyze academic research papers from multiple sources. The project aims to support semantic search, knowledge graph exploration, and research question answering.

## Current Features

- Collect academic papers from OpenAlex and arXiv.
- Standardize paper metadata using Pydantic.
- Validate metadata and identify invalid records.
- Remove duplicate papers using DOI, arXiv ID, and normalized titles.
- Store the research corpus in JSON and CSV formats.
- Generate corpus analysis reports.
- Retry failed API requests.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Metadata validation | Pydantic |
| Data collection | OpenAlex API, arXiv API |
| HTTP requests | Requests |
| Data storage | JSON, CSV |
| Testing | Pytest |
| Vector database | Qdrant (planned) |
| Knowledge graph | Neo4j (planned) |
| Workflow orchestration | LangGraph (planned) |

## Project Structure

```text
research-intelligence-agent/
├── src/
│   ├── models.py
│   ├── openalex_collector.py
│   ├── arxiv_collector.py
│   ├── validator.py
│   ├── deduplication.py
│   ├── collection_pipeline.py
│   └── corpus_analysis.py
├── datasets/
├── tests/
├── docs/
├── config/
├── scripts/
├── requirements.txt
└── README.md
```

## Setup

Clone the repository:

```bash
git clone https://github.com/sahankl06/research-intelligence-agent.git
cd research-intelligence-agent
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Run the paper collection pipeline:

```bash
python -m src.collection_pipeline
```

Enter a research topic, maximum papers per source, and optional year filters when prompted.

Generate corpus analysis:

```bash
python -m src.corpus_analysis
```

## Running Tests

```bash
python -m pytest tests/ -v
```

## Output Files

- `datasets/all_papers.json` — validated research papers.
- `datasets/all_papers.csv` — CSV export.
- `datasets/invalid_papers.json` — records that failed validation.
- `datasets/corpus_report.json` — corpus statistics and analysis.

## Future Work

- Generate embeddings for academic papers.
- Implement semantic search using Qdrant.
- Build a research knowledge graph using Neo4j.
- Integrate hybrid retrieval.
- Use LangGraph to orchestrate multi-step workflows.
- Integrate an LLM for research question answering.

## Documentation

See the `docs/` directory for architecture and technology comparison documents.
