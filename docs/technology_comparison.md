
# Technology Comparison

## 1. Academic Paper Sources

| Feature | OpenAlex | arXiv |
|---|---|---|
| Type | Academic research database | Research preprint repository |
| API format | JSON | XML |
| Coverage | Multiple academic disciplines | Primarily scientific and technical research |
| Metadata | Authors, DOI, citations, publication details | Authors, abstract, arXiv ID, PDF link |
| Authentication | Not required for basic access | Not required |
| Project usage | General academic paper collection | Additional research paper collection |

**Decision:** Use both sources to improve research coverage.

## 2. Vector Databases

| Feature | Qdrant | pgvector |
|---|---|---|
| Type | Vector database | PostgreSQL extension |
| Main purpose | Similarity search | Vector search inside PostgreSQL |
| Advantages | Dedicated vector search, filtering | Combines relational and vector data |
| Consideration | Separate database service | Requires PostgreSQL |

**Proposed choice:** Qdrant for dedicated vector storage and semantic retrieval.

## 3. Embedding Models

| Model | Description |
|---|---|
| Sentence Transformers | Framework for generating sentence embeddings |
| all-MiniLM-L6-v2 | Lightweight model suitable for semantic similarity |
| all-mpnet-base-v2 | Larger model that can provide stronger semantic representations |

**Proposed choice:** Start with all-MiniLM-L6-v2 because it is lightweight and suitable for initial experimentation.

## 4. Knowledge Graph Database

| Technology | Description |
|---|---|
| Neo4j | Graph database that stores entities and their relationships |

**Proposed choice:** Neo4j for representing relationships between research papers, authors, topics, and citations.

## 5. Workflow Orchestration

| Technology | Description |
|---|---|
| LangGraph | Framework for building stateful, multi-step LLM workflows |

**Proposed choice:** LangGraph for coordinating retrieval, graph queries, and LLM-based responses.


## 6. LLM Options

| Option | Description | Consideration |
|---|---|---|
| OpenAI API | Hosted large language models | Requires API access and may incur costs |
| Ollama | Runs supported models locally | Requires sufficient system resources |
| Hugging Face models | Access to open-source language models | Model selection and deployment require evaluation |

**Proposed approach:** Evaluate a hosted LLM and a locally running model before selecting the final option.

## 7. Technology Selection Rationale

The initial technology choices prioritize:

- Ease of integration with Python.
- Suitability for academic paper retrieval.
- Availability of documentation and community support.
- Computational and infrastructure requirements.
- Scalability for future extensions.

The final choices will be validated during implementation and evaluation.

## 8. Current Implementation Status

- OpenAlex collector: Implemented
- arXiv collector: Implemented
- Pydantic metadata schema: Implemented
- Validation and deduplication: Implemented
- Collection pipeline: Implemented
- Corpus analysis: Implemented
- Qdrant, embeddings, Neo4j and LangGraph: Planned

