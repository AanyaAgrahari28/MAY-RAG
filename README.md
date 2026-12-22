# MAY — Enterprise Hybrid RAG System

MAY is a document-based knowledge assistant that helps users find and understand information across organisational departments. It combines semantic and keyword search, reranks the retrieved passages, and generates answers grounded in the available documents, with source citations.

Built as a final-year GenAI engineering project to demonstrate a complete retrieval-augmented generation (RAG) pipeline, from document ingestion to an interactive Streamlit application.

## Key features

- Hybrid retrieval using BM25 and ChromaDB vector search.
- Nomic embeddings for semantic search and Cross-Encoder reranking for relevance.
- Query rewriting, document-specific questions and multi-document comparison.
- Department-based document filtering and a public Admin demonstration.
- Repository-backed knowledge base and session-isolated temporary uploads.
- Support for PDF, DOCX, TXT, Markdown and XML.
- Source citations, retrieval and generation timings, chunk references and relevance scores.
- GPT-OSS 20B via Groq, with optional Gemini fallback and local Ollama support.

## Architecture

```mermaid
flowchart TD
    A[Department documents] --> B[Text extraction and chunking]
    B --> C[BM25 index]
    B --> D[Nomic embeddings and ChromaDB]
    Q[User question] --> R[Query rewriting]
    R --> F[Department and document filtering]
    C --> H[Hybrid retrieval]
    D --> H
    F --> H
    H --> I[Cross-Encoder reranking]
    I --> J[Grounded answer generation]
    J --> K[Answer and source citations]
```

Document metadata scopes retrieval to the selected department and document. The retrieved passages are reranked before generation, and the prompt instructs the LLM to answer using the supplied context and acknowledge missing information. Reranking scores indicate relevance rather than calibrated confidence.

## Technology stack

| Component | Technology |
| --- | --- |
| Application | Python, Streamlit |
| RAG framework | LangChain |
| Retrieval | BM25, ChromaDB |
| Embeddings | Nomic Embed Text; CPU ONNX in cloud mode |
| Reranking | Cross-Encoder, ONNX Runtime |
| Generation | Groq — OpenAI GPT-OSS 20B |
| Optional inference | Google Gemini 3.1 Flash-Lite, local Ollama |

## Try the application

- Select a department to ask questions about its documents.
- Select Admin and use the public demonstration password shown in the sidebar to explore all public departments or upload documents.
- Choose a suggested question or enter your own.
- Expand **Sources and retrieval details** to view the evidence and performance timings.

The demo permits six questions per session and, by default, two temporary uploads of up to 5 MB each. Temporary uploads are isolated from other sessions; they do not become permanent knowledge base documents.

## Run locally

Use Python 3.12. Clone the repository and enter the app directory.

```bash
git clone https://github.com/AanyaAgrahari28/MAY-RAG.git
cd MAY-RAG/MAY-Streamlit
python -m venv .venv
```

Activate the environment. On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Create `.streamlit/secrets.toml` inside the app directory and configure Groq:

```toml
LLM_PROVIDER = "groq"
GROQ_API_KEY = "your-groq-api-key"
ENABLE_GOOGLE_FALLBACK = false
INCLUDE_LOCAL = false
```

Start MAY:

```bash
python -m streamlit run app.py
```

To use Gemini as the optional fallback, set `GOOGLE_API_KEY` and enable `ENABLE_GOOGLE_FALLBACK`. For local inference, set `LLM_PROVIDER = "local"`, start Ollama, and install `nomic-embed-text` and the chat model specified by `OLLAMA_MODEL` (or the default in `rag_utils.py`). No cloud API key is needed for local mode.

Permanent sample documents are organised by department under `MAY-Streamlit/demo/`. Use only material that may be shared publicly. Existing compatible embeddings are reused when available; the first indexing run may take longer.

## Deploy on Streamlit Community Cloud

Use Python 3.12 and the following repository settings:

- Repository: `AanyaAgrahari28/MAY-RAG`
- Branch: `main`
- Entry point: `MAY-Streamlit/app.py`

Copy the cloud configuration above into the application's Streamlit Secrets settings. The repository-root `.streamlit/config.toml` controls the deployed theme, and the application requirements are in `MAY-Streamlit/requirements.txt`.

Keep API keys, private documents, virtual environments and ChromaDB data out of Git.

## Limitations

This is a portfolio demonstration of enterprise RAG concepts. Selectable department roles and the public Admin password demonstrate document access filtering; they are not production-grade identity management. Session limits are not global usage limits, and API quotas or cloud resource constraints may affect availability. Cloud inference sends questions and selected passages to the configured provider, so sensitive documents should not be uploaded. Scanned PDFs may require OCR before their text can be retrieved.

## Author

Aanya Agrahari — final-year engineering student interested in Generative AI and RAG engineering.
