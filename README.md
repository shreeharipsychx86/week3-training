# AI Invoice RAG Q&A System

A modular Retrieval-Augmented Generation (RAG) API and pipeline for querying invoice documents using **FastAPI**, **LangChain**, **Google Gemini** and **Pinecone**, with strict `[source]` citations and Pydantic structured outputs (`LLMInvoiceAnswer` and `GroundedCitation`).

---

# 1. Project Structure

```text
week3-training/
├── src/
│   ├── client/
│   │   ├── __init__.py
│   │   ├── embedding.py
│   │   ├── llm.py
│   │   ├── retriever.py
│   │   └── vector_store.py
│   ├── generation/
│   │   └── generate.py
│   ├── helper/
│   │   ├── document.py
│   │   └── file.py
│   ├── ingestion/
│   │   ├── __init__.py
│   │   ├── chunker.py
│   │   ├── indexer.py
│   │   ├── ingest.py
│   │   └── loader.py
│   ├── prompts/
│   │   └── prompt.py
│   ├── retrieval/
│   │   └── retrieve.py
│   ├── router/
│   │   ├── __init__.py
│   │   ├── generate.py
│   │   ├── health.py
│   │   ├── ingestion.py
│   │   └── retriever.py
│   ├── schema/
│   │   └── models.py
│   ├── config.py
│   ├── logger.py
│   ├── main.py
│   └── retrieval.py
├── uploads/
├── .env
├── .gitignore
├── .python-version
├── openapi.yaml
├── pyproject.toml
├── README.md
└── uv.lock

```

---

# 2. Setup & Installation

> **Note**
> Running this project requires Python (`3.12+`), `uv`, a **Google Gemini API Key**, and a **Pinecone API Key for Index and Embeddings** configured in your environment.

## 1. Clone the repository and enter the project directory

```bash
git clone git@github.com:shreeharipsychx86/week3-training.git
cd week3-training

```

## 2. Synchronize dependencies with `uv`

Install the project dependencies into the `uv` virtual environment (`.venv`):

```bash
uv sync

```

## 3. Configure environment variables

Create a `.env` file in the project root directory and add your API keys and configuration settings:

```env
GEMINI_API_KEY=your_gemini_api_key_here
PINECONE_API_KEY=your_pinecone_api_key_here
PINECONE_INDEX_NAME=your_pinecone_index_name

```

---

# 3. Running the RAG API & Evaluation Pipeline

## Step 1: Start the FastAPI Service

Run the application entry point using `uvicorn`:

### For Linux / macOS

```bash
uvicorn --app-dir src main:app --reload

```

### For Windows

```bash
uvicorn --app-dir src main:app --reload

```

### API Endpoints (`src/router/`)

1. **Health Check (`/health`)**
Verifies service availability (`src/router/health.py`).
2. **Document Ingestion (`/ingestion`)**
Handles invoice file uploads, unique `source` assignment (`original_filename + random_string`), chunking, and Pinecone indexing (`src/router/ingestion.py`, `src/ingestion/`).
3. **Retrieval & Generation (`/retrieve`, `/generate`)**
Runs vector search and grounded answer generation (`src/router/retriever.py`, `src/router/generate.py`, `src/retrieval/`, `src/generation/`).

Once Uvicorn starts, open the interactive Swagger UI in your browser to test endpoints and inspect request/response examples directly:

* **Swagger UI:** `http://127.0.0.1:8000/docs`
* **ReDoc (Alternative):** `http://127.0.0.1:8000/redoc`

In Swagger UI (`http://127.0.0.1:8000/docs`), expand an endpoint, click **Try it out**, fill in or use the pre-populated example payload, and click **Execute** to test ingestion, retrieval, and Q&A generation interactively.


---

# 4. Why This Architecture and Schema Were Selected

## Architecture Selection: Modular RAG + Strict Citation Grounding

### Separation of clients, ingestion, retrieval, and generation

Isolating external clients (`src/client/embedding.py`, `src/client/llm.py`, `src/client/retriever.py`, `src/client/vector_store.py`), ingestion (`src/ingestion/`), retrieval (`src/retrieval/`), generation (`src/generation/`), and HTTP routers (`src/router/`) keeps each stage testable and easy to evolve.

Invoices contain dense line-item tables, tax columns, and totals where naive chunking or overly narrow retrieval can miss relevant context. Retrieval uses single-stage vector similarity search against Pinecone while preserving exact `source` metadata (`original_filename + random_string`) for every chunk so responses stay grounded in the retrieved invoice context.

### Strict schema enforcement via Pydantic (`LLMInvoiceAnswer` & `GroundedCitation`)

Validating LLM outputs against `LLMInvoiceAnswer` guarantees:

* Explicit `abstained` boolean flag when context is insufficient (returning `ABSTAIN: The provided invoice context does not contain enough information to answer this question.` with empty `citations`)
* Mandatory inline `[source]` tags in non-abstained answers matching chunk metadata (`original_filename + random_string`)
* Concise supporting `quote` snippets (`max_length=1000`) inside `GroundedCitation`

---

# 5. Assumptions & Known Limitations

## Assumptions

1. Every ingested invoice chunk carries a unique `source` metadata identifier (`original_filename + random_string`) so citations map unambiguously to uploaded files.
2. Valid Gemini and Pinecone credentials and network access are available when running live ingestion, retrieval, or generation requests.
3. Questions requiring facts not present in retrieved invoice chunks should abstain rather than guess or use external knowledge.

---

## Limitations

1. **Table & layout sensitivity on complex/scanned PDFs**
Lightweight PDF/text parsers (`unstructured`) can lose table alignment on scanned or heavily styled invoices compared to layout-vision models (`docling` + `torch`), which add heavier dependencies.
2. **Quote length & inline citation adherence**
Even with prompt instructions and `max_length=1000` on `GroundedCitation.quote`, LLMs may occasionally produce overly long quotes or omit `[source]` tags without post-validation/clamping.
3. **Dependency footprint trade-offs**
Keeping the environment lightweight avoids heavy `torch` vision models at the cost of reduced layout recovery on complex or scanned invoice layouts.
