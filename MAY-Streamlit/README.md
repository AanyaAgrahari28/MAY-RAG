# MAY — Enterprise Knowledge Assistant

## Local setup
1. Stop Streamlit. Back up the old project and knowledge_base outside Git. Extract this ZIP into MAY-Streamlit with app.py directly inside. Keep .streamlit/secrets.toml private. No dependency changes.
2. Open Ollama and check that nomic-embed-text and nemotron-mini:4b-instruct-q4_K_M are installed. Set OLLAMA_MODEL in Secrets if using another installed chat model. Omit OLLAMA_API_KEY for local use.
3. From RAG in PowerShell, using your existing Python 3.12 virtual environment, run

```powershell
Set-Location .\MAY-Streamlit
..\venv\Scripts\python.exe -m streamlit run app.py
```

For a fresh environment first run python -m pip install -r requirements.txt. Launch from inside MAY-Streamlit so Streamlit loads the theme and local Secrets.

## Add documents
Copy approved, public files into the matching folder inside demo. Keep your originals and local Chroma database backed up. The seven folder names match your screenshot. Replace the fictional TXT samples if they conflict with your policies. Restart the app after copying. Files must be directly inside each department folder. The copy in demo wins if a local file has the same department and name. Use Advanced settings → Rescan documents and inspect Indexed documents. A nonzero chunk count means the app extracted and indexed text. Scanned files may require OCR. The sample benchmark flags changes.

Admin is selected first. Enter 0000 for demo Admin or switch to a department for password-free access. Anyone who knows the displayed code can view all demo files and upload for that session. Department roles demonstrate filtering only. Use a different ADMIN_PASSWORD in Secrets for owner tools and local access to knowledge_base and extra/documents. Never put private data in demo. Browser uploads never change the shared library. Remove, sign out or switch roles to delete session collections. Automatic cleanup on disconnect can be delayed. Clear chat preserves uploads and counters.

## Deployment
Publish only clean ZIP contents and reviewed public files to GitHub. Include .streamlit/config.toml. Exclude secrets, databases, venv and private files. On share.streamlit.io choose app.py, Python 3.12 and enter OLLAMA_API_KEY in Advanced settings → Secrets. Optionally add a separate ADMIN_PASSWORD. Cloud mode sends questions and extracts to Ollama. Check pricing and limit spending at the provider. Each question typically calls the model twice. Ten attempts per session, including failures, are allowed for every role. Opening another session resets the allowance. Upload defaults are two files per session, 5 MB each, 150 chunks each. Use small trusted files. Public uploads can still consume server resources.

## Evaluation
Open Advanced settings for the saved test. Select Failed checks or All queries, then choose a question. Replacing files hides stale scores. Session uploads and owner-only documents are excluded.

To repeat the CPU retrieval test, run `python evaluate.py`. It measures the raw question against all demo files, using hybrid search, reranking and recency, with six chunks. The seven original samples are one chunk each. Each question has one labelled relevant passage. Precision is matching chunks divided by retrieved chunks, recall is the fraction of labelled passages covered, and hit rate counts queries with at least one match. A wrong first result is flagged separately even if a later chunk matches. This small test is not a general accuracy estimate.

For your documents make a file called my-tests.json next to app.py. Use a question you know the answer to and a short exact excerpt from the correct document. Replace the example and add more cases. Use forward slashes. Each quote must be within one extracted chunk.

```json
{"cases":[{"question":"When should I request leave?", "evidence":{"People_HR/Leave.txt":["five working days in advance"]}}]}
```

With your virtual environment activated and Ollama running, run:

```powershell
python evaluate.py --full --cases my-tests.json
```

For the original samples use `python evaluate.py --full`. To use another installed local model append `--model gemma4:e4b` or its exact tag. Full mode uses local Ollama for query rewriting, answering and judging, plus local Nomic embeddings. It tests the all-document search path, not per-file filters or comparisons. The same model checks its own answers. Faithfulness is the share of claims judged supported, and answer relevancy is a directness rating of 0, 0.5 or 1. These are estimates, not independent human grades. Invalid judgements are flagged and excluded. The test uses fixed settings, independent of sidebar controls.

Running a test replaces benchmark.json. Refresh MAY afterwards. Keep private test questions, answers and results out of GitHub. The report is visible to visitors. Review it before publishing. Topic suggestions use phrases from the first part of each document and may need editing.
