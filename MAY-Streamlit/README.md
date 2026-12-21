# MAY — Enterprise Knowledge Assistant

MAY answers questions about department documents. It combines BM25 keyword search with Nomic embeddings and ChromaDB, then uses a cross-encoder to rank passages before Ollama generates an answer.

## Try MAY

Choose a department to start asking questions. For access to all public departments and temporary uploads, choose Admin and enter the public password `MAY-Explore26`. Anyone can use this password. Department selection demonstrates filtering only.

Each session allows 10 questions. By default, Admin can upload two files up to 5 MB each. Clearing chat leaves the allowance unchanged. Sign out to remove temporary uploads.

Open **Sources and retrieval details** below an answer to see timings, the number of chunks used, filenames, available page numbers, chunk IDs and ranking scores. Retrieval time includes reranking. Total time also includes query rewriting.

## Run locally

Use Python 3.12 and open a terminal in MAY-Streamlit. Install dependencies once and start the app.

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

For local inference, start Ollama with nomic-embed-text and the chat model configured in rag_utils.py. Set OLLAMA_MODEL in .streamlit/secrets.toml to use another installed chat model. Leave OLLAMA_API_KEY unset for local inference.

Keep public PDF, DOCX, TXT, MD and XML files under demo in their department folders. Run `python check_may.py` to check text extraction. Scanned PDFs may need OCR. MAY checks for changed documents on the next app rerun.

## Deployment

Use the main branch and MAY-Streamlit/app.py as the entry point. Use the repository root .streamlit/config.toml for the deployed theme. Set OLLAMA_API_KEY in Streamlit Secrets for cloud inference. Cloud requests include questions and selected passages. Only use public material.

A separate private ADMIN_PASSWORD in Secrets is optional for owner access to local documents. Keep it different from the public password. Leave INCLUDE_LOCAL disabled on public deployments. Keep secrets, databases and private files out of Git.
