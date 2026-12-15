
# Research Intelligence Agent - Architecture

## Current Data Collection Pipeline

```mermaid
flowchart TD
    A[User enters research topic and filters]
    A --> B[Collection Pipeline]

    B --> C[OpenAlex Collector]
    B --> D[arXiv Collector]

    C --> E[Retry Mechanism]
    D --> F[Retry Mechanism]

    E --> G[Collected Papers]
    F --> G

    G --> H[Metadata Schema]
    H --> I[Load Existing Corpus]
    I --> J[Combine Existing and New Papers]
    J --> K[Validation and Deduplication]

    K --> L[Valid Papers]
    K --> M[Invalid Papers]

    L --> N[JSON and CSV Storage]
    M --> O[Invalid Records Storage]

    N --> P[Corpus Analysis]
    P --> Q[Corpus Report]
```

## Architecture Components

1. **Collection Pipeline:** Coordinates paper collection from multiple sources.
2. **OpenAlex Collector:** Retrieves academic paper metadata through the OpenAlex API.
3. **arXiv Collector:** Retrieves research paper metadata through the arXiv API.
4. **Retry Mechanism:** Retries failed API requests.
5. **Metadata Schema:** Standardizes paper information using Pydantic.
6. **Validation:** Checks metadata completeness and validity.
7. **Deduplication:** Identifies duplicate papers using DOI, arXiv ID, and normalized titles.
8. **Storage:** Saves valid and invalid records separately.
9. **Corpus Analysis:** Generates statistics about the collected research corpus.

## Planned Architecture Extensions

- Sentence Transformers for embedding generation.
- Qdrant for vector storage and semantic retrieval.
- Neo4j for research knowledge graph construction.
- LangGraph for workflow orchestration.
- LLM integration for research question answering.
