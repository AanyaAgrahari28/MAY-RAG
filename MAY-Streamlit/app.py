from collections import Counter
from rag_utils import fingerprint, source_for
import streamlit as st
import hmac
import re
from pathlib import Path
import time
import tempfile
from collections import defaultdict

from rag_utils import (
    APP_DIR,
    DocumentReadError,
    CloudModelError,
    load_document,
    rerank_documents,
    balanced_multi_document_retrieval,
    prioritize_recent_documents,
    rewrite_query,
    load_existing_rag,
    get_knowledge_base_documents,
)


def topic_questions(name, text):
    # Pick short phrases from the actual document without spending an API call.
    stop = set(
        "the and for are with from this that into before after their have will must what when which shall should your these document page about where how has not all can who you may".split()
    )
    phrases = Counter()
    for line in text[:16000].splitlines():
        words = re.findall(r"[a-zA-Z][a-zA-Z-]{2,}", line)
        for a, b in zip(words, words[1:]):
            if a.lower() not in stop and b.lower() not in stop:
                phrases[(a + " " + b).lower()] += 1
    topics = [item for item, _ in phrases.most_common(5)]
    return [f"What does {name} say about {topic}?" for topic in topics]


def is_multi_document_question(question, uploaded_names):
    """
    Detect questions that explicitly require information
    from multiple uploaded documents.
    """

    question_lower = question.lower()

    # Explicit multi-document intent
    multi_document_phrases = [
        "compare",
        "comparison",
        "compare the",
        "difference between",
        "differences between",
        "versus",
        " vs ",
        "both documents",
        "both pdfs",
        "both files",
        "each document",
        "each pdf",
        "each file",
        "all documents",
        "all pdfs",
        "all files",
        "uploaded documents",
        "uploaded pdfs",
        "uploaded files",
        "in both",
        "from both",
    ]

    if any(phrase in question_lower for phrase in multi_document_phrases):
        return True

    return len(mentioned(question, uploaded_names)) >= 2


def mentioned(question, names):
    normalized = " " + re.sub(r"[\W_]+", " ", question.lower()) + " "
    return [
        name
        for name in names
        if " " + re.sub(r"[\W_]+", " ", Path(name).stem.lower()).strip() + " "
        in normalized
    ]


st.set_page_config(page_title="MAY", initial_sidebar_state="expanded")


def get_authorized_documents(knowledge_base_documents, allowed_departments):
    """Return only documents the current role is authorized to access."""

    if "ALL" in allowed_departments:
        return knowledge_base_documents

    return [
        (file_path, file_name)
        for file_path, file_name in knowledge_base_documents
        if source_for(file_path).split("/", 1)[0] in allowed_departments
    ]


try:
    config = st.secrets.to_dict()
except FileNotFoundError:
    config = {}
groq_key = config.get("GROQ_API_KEY", "").strip()
google_key = config.get("GOOGLE_API_KEY", "").strip()
provider = config.get("LLM_PROVIDER", "groq" if groq_key else "google" if google_key else "local").lower().strip()
if provider not in ("groq", "google", "local"):
    st.error("LLM_PROVIDER must be groq, google or local.")
    st.stop()
api_key = {"groq": groq_key, "google": google_key, "local": ""}[provider]
if provider != "local" and not api_key:
    st.error("Add the API key for your selected provider in Streamlit Secrets.")
    st.stop()
fallback_key = google_key if provider == "groq" and config.get("ENABLE_GOOGLE_FALLBACK", False) else ""
model_label = {
    "groq": "Groq · GPT-OSS 20B",
    "google": "Google AI Studio · Gemini 3.1 Flash-Lite",
    "local": "Local Ollama",
}[provider]
password = str(config.get("ADMIN_PASSWORD", ""))

ROLE_DEPARTMENTS = {
    "HR User": ["People_HR"],
    "IT User": ["Engineering_IT", "Information_Security"],
    "Finance User": ["Finance"],
    "Legal/Compliance User": ["Legal_Compliance"],
    "Customer Support": ["Customer_Support"],
    "Operations": ["Operations"],
}


if password.strip() in ("0", "0000", "choose-your-password"):
    password = ""


# This public password only unlocks the portfolio files and temporary uploads.
PUBLIC_PASSWORD = "MAY-Explore26"


def login():
    typed = st.session_state.pop("admin_input", "")
    st.session_state.public_login = typed == PUBLIC_PASSWORD
    st.session_state.admin_ok = bool(
        not st.session_state.public_login
        and password
        and hmac.compare_digest(typed.encode(), password.encode())
    )


state = st.session_state
for key, value in dict(
    admin_ok=False,
    public_login=False,
    asked=0,
    uploaded=0,
    private_files={},
    chat_history=[],
    base=None,
    signature=None,
).items():
    state.setdefault(key, value)

owner = bool(password and state.admin_ok)
admin = owner or state.public_login
limit = 5
file_limit = int(config.get("MAX_UPLOADS", 2))
mb = int(config.get("MAX_FILE_MB", 5))
length = int(config.get("MAX_CHARS", 500))
options = dict(
    api_key=api_key,
    model="" if api_key else config.get("OLLAMA_MODEL", ""),
    provider=provider,
    fallback_key=fallback_key,
)
types = ["pdf", "docx", "txt", "md", "xml"]


def logout():
    state.admin_ok = False
    state.public_login = False

    state.update(base=None, chat_history=[], signature=None)


# Keep uploads separate from the shared library.
def add_uploads(files):
    if not admin or not files or (len(files) + state.uploaded > file_limit):
        st.warning("Choose files within your remaining allowance.")
        return
    staged = {}
    try:
        for f in files:
            name = f.name
            if (
                not name
                or any(c in name for c in "/\\:")
                or len(name) > 160
                or Path(name).suffix.lower()[1:] not in types
                or f.size > mb * 1024**2
            ):
                raise ValueError()
            if name in state.private_files or name in staged:
                raise ValueError()
            if name.lower().endswith(".docx"):
                from zipfile import ZipFile

                with ZipFile(f) as archive:
                    if (
                        sum(info.file_size for info in archive.infolist())
                        > 25 * 1024**2
                    ):
                        raise ValueError("Document too large")
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / ("input" + Path(name).suffix)
                path.write_bytes(f.getbuffer())
                staged[name] = load_existing_rag(
                    [(str(path), name)], temporary=True, **options
                )
    except Exception as error:
        for item in staged.values():
            item["cleanup"]()
        if not api_key and isinstance(error, ConnectionError):
            st.error(
                "Open Ollama and check that nomic-embed-text is installed. Then retry."
            )
        else:
            st.error(
                "Could not process upload. Check model availability or try a smaller, readable file with a unique name."
            )
        return
    state.private_files.update(staged)
    state.uploaded += len(files)
    state.chat_history = []
    state.notice = "Upload ready."
    st.rerun()


st.title(":primary[MAY :material/smart_toy:]")
st.markdown(":primary[Enterprise Knowledge Assistant]")
st.caption("Upload non-confidential documents only.")


def change_role():
    logout()
    for item in state.private_files.values():
        item["cleanup"]()
    state.private_files = {}
    state.pop("notice", None)


with st.sidebar:
    st.markdown("**:material/badge: Department role**")
    role = st.selectbox(
        "Department role",
        ["Admin", *ROLE_DEPARTMENTS],
        label_visibility="collapsed",
        key="role",
        on_change=change_role,
    )
    if role == "Admin":
        with st.container(border=True):
            st.markdown("**:material/admin_panel_settings: Admin login**")
            if admin:
                st.button("Sign out", on_click=change_role, icon=":material/logout:")
            else:
                with st.form("login", clear_on_submit=True, border=False):
                    st.text_input(
                        "Admin password",
                        type="password",
                        key="admin_input",
                        placeholder="Admin password",
                        label_visibility="collapsed",
                    )
                    st.markdown(f"Public password: **{PUBLIC_PASSWORD}**")
                    if st.form_submit_button(
                        "Sign in", on_click=login, width="stretch", type="primary"
                    ):
                        st.error("Incorrect password. Try again.")
    with st.expander("Advanced settings", icon=":material/tune:"):
        top_k = st.slider("Number of relevant chunks", 2, 10, 6)
        st.caption(model_label)
        if fallback_key:
            st.caption("Gemini fallback enabled")
        repo = get_knowledge_base_documents(APP_DIR / "demo")
        digest = fingerprint(repo)
        original_samples = (
            digest == "ae47a633e19f91a9452e8336aca4682d6639a3669672a28fe8ff64c5ffbddcdf"
        )

if role == "Admin" and not admin:
    st.markdown("Sign in to upload files, or select a department to ask questions.")
    st.caption("Supported formats: PDF, DOCX, TXT, MD, XML")
    st.stop()
with st.sidebar:
    # The bundled copy wins if an old local file has the same name.

    local = []
    if owner and (not api_key or config.get("INCLUDE_LOCAL", False)):
        local = get_knowledge_base_documents()
        if not api_key:
            local += get_knowledge_base_documents(
                APP_DIR.parent / "extra" / "documents"
            )

    def source(pair):
        return source_for(pair[0])

    library = {source(d): d for d in local + repo}
    allowed = ["ALL"] if admin else ROLE_DEPARTMENTS[role]
    authorized_documents = get_authorized_documents(list(library.values()), allowed)
    signature = (
        role,
        admin,
        fingerprint(authorized_documents) if local or not admin else digest,
        provider,
        bool(fallback_key),
        options["model"],
    )
    st.caption("Supported formats: PDF, DOCX, TXT, MD, XML")
    if signature != state.signature:
        state.update(signature=signature, base=None, chat_history=[])
    if admin:
        st.markdown("**:material/upload_file: Upload a file**")
        available = file_limit - state.uploaded
        st.caption(f"Session uploads left: {available} · File limit: {mb} MB")
        if available > 0:
            with st.form("upload", clear_on_submit=True):
                files = st.file_uploader(
                    "Choose files",
                    type=types,
                    accept_multiple_files=True,
                    max_upload_size=mb,
                )
                
                if st.form_submit_button(
                    "Process documents", icon=":material/cloud_upload:"
                ):
                    with st.spinner("Preparing your files…"):
                        add_uploads(files)
        if state.private_files:
            st.markdown("**My temporary documents**")
            for name in list(state.private_files):
                st.text(name)
                if st.button("Remove", key="remove_" + name):
                    state.private_files.pop(name)["cleanup"]()
                    state.chat_history = []
                    st.rerun()
    base_names = [source(d) for d in authorized_documents]
    all_document_names = base_names + ["My uploads/" + n for n in state.private_files]
    selected_document = st.selectbox(
        "Filter by document", ["All documents"] + all_document_names
    )
    st.markdown("**:material/library_books: Knowledge base**")
    groups = defaultdict(list)
    for path, name in authorized_documents:
        groups[source_for(path).split("/", 1)[0]].append((path, name))
    for dept, items in sorted(groups.items()):
        with st.expander(dept.replace("_", " "), expanded=not (admin)):
            for item in items:
                st.text(item[1])
    if not groups:
        st.caption("No files here yet. Switch departments or sign in as Admin.")
if state.get("notice"):
    st.markdown(state.pop("notice"))
st.caption(
    f":material/folder_open: Documents: {len(all_document_names)}   ·   :material/chat_bubble_outline: Questions left: {limit-state.asked}/{limit}"
)
if not all_document_names:
    st.warning(
        "Choose another department or add a file in the sidebar and click Process documents."
    )
    st.chat_input("Add a document to start", disabled=True)
    st.stop()

if (
    authorized_documents
    and state.base is None
    and not selected_document.startswith("My uploads/")
):
    with st.spinner("Preparing the knowledge base…"):
        try:
            state.base = load_existing_rag(authorized_documents, **options)
        except DocumentReadError as exc:
            st.error(
                "This file has no readable text or could not be opened. Check the file or use OCR, then refresh."
            )
            st.text(str(exc))
            st.stop()
        except Exception:
            st.error(
                "Library unavailable. Check the document files and embedding model, then retry."
            )
            if st.button("Retry"):
                st.rerun()
            st.stop()

if state.base and state.base["skipped"]:
    skipped = state.base["skipped"]
    st.warning("Skipped unreadable files. Check the format or use OCR for scans.")
    st.text("\n".join(skipped))
    all_document_names = [n for n in all_document_names if n not in skipped]
    if selected_document in skipped:
        st.warning("Choose a readable document or All documents.")
        st.stop()
parts = ([state.base] if state.base else []) + list(state.private_files.values())
rag = parts[0]
document_retrievers = {
    k: v for part in parts for k, v in part["document_retrievers"].items()
}
blocked = state.asked >= limit
if blocked:
    st.warning(
        "You've used this session’s question allowance. You can still review your answers."
    )
# Restore earlier answers when Streamlit redraws the page.
for chat in state.chat_history:
    with st.chat_message("user", avatar=":material/person:"):
        st.text(chat["question"])
    with st.chat_message("assistant", avatar=":material/auto_awesome:"):
        st.markdown(re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", chat["answer"]))
        with st.expander(
            "Sources and retrieval details", icon=":material/query_stats:"
        ):
            # Retrieval already includes reranking, so show it only once.
            st.markdown("**:primary[Retrieval diagnostics]**")
            st.markdown(
                f"Retrieval: **:primary[{chat['retrieval_time']:.2f} s]** · "
                f"Generation: **:primary[{chat['answer_time']:.2f} s]** · "
                f"Total: **:primary[{chat['total_time']:.2f} s]** · "
                f"Chunks used: **:primary[{chat['final_chunks']}]**"
            )
            if chat.get("model"):
                st.caption(chat["model"])
            st.markdown("**Sources**")
            st.caption("Higher scores indicate greater retrieval relevance")
            for item in chat["sources"]:
                page = f" · Page {item['page']}" if item["page"] != "N/A" else ""
                st.text(
                    f"[{item['citation_id']}] {item['source']}{page} · Chunk {item['chunk_id']} · Score {item['score']:.2f}"
                )
question = None
if not blocked:
    examples = {
        "People_HR/Leave.txt": [
            "How many days of annual leave do employees receive?",
            "How early should I request leave?",
            "What are the two main leave rules?",
        ],
        "Finance/Travel.txt": [
            "When should I submit travel receipts?",
            "What evidence is required for an expense claim?",
            "What starts the reimbursement deadline?",
        ],
        "Engineering_IT/Equipment.txt": [
            "How do I request a laptop?",
            "Who handles laptop requests?",
            "How early should new hires request equipment?",
        ],
        "Legal_Compliance/Contracts.txt": [
            "How long does a supplier agreement review take?",
            "Which team reviews supplier agreements?",
            "Is the review period measured in working days?",
        ],
        "Customer_Support/Returns.txt": [
            "How long do refunds take?",
            "Which items are eligible for return?",
            "When does the return window begin?",
        ],
        "Operations/Handover.txt": [
            "Who updates the handover log?",
            "What goes in the handover log?",
            "When must the incoming lead confirm receipt?",
        ],
        "Information_Security/Phishing.txt": [
            "How do I report phishing?",
            "What if I clicked a suspicious link?",
            "What should I avoid opening?",
        ],
    }
    prior = {c["question"] for c in state.chat_history}
    last = (
        [x["source"] for x in state.chat_history[-1]["sources"]]
        if state.chat_history
        else []
    )
    targets = (
        [selected_document]
        if selected_document != "All documents"
        else list(dict.fromkeys(last + all_document_names[::-1]))
    )
    content = {
        d.metadata["source_file"]: d.page_content
        for part in parts
        for d in part["document_router"].docs
    }
    choices = []
    for n in targets:
        title = Path(n).name
        questions = (
            list(examples.get(n, []))
            if original_samples
            and any(source(d) == n for d in repo if d in authorized_documents)
            else topic_questions(title, content.get(n, ""))
        )
        questions += [
            q.format(title)
            for q in [
                "Summarize {} in three points.",
                "What actions does {} recommend?",
                "What deadlines are mentioned in {}?",
                "Who is responsible for each step in {}?",
                "What conditions are listed in {}?",
                "Make a checklist from {}.",
                "What are the key facts in {}?",
                "What exceptions are mentioned in {}?",
                "Explain {} in plain language.",
                "What should a new employee know about {}?",
                "List the important numbers in {}.",
                "What is the purpose of {}?",
                "What should I do first according to {}?",
            ]
        ]
        choices.append([(n, q) for q in questions if q not in prior])
    st.markdown("**:primary[Suggested questions]**" if prior else "**:primary[Try a question]**")
    from itertools import zip_longest

    suggestions = [pair for row in zip_longest(*choices) for pair in row if pair][:3]
    for n, label in suggestions:
        if st.button(
            label,
            key="ask_" + n + label,
            icon=":material/arrow_forward:",
            width="stretch",
            help=n,
        ):
            question = label
            selected_document = n

with st.container(border=True):
    input_col, clear_col = st.columns([5, 1], vertical_alignment="center")
    with input_col:
        typed = st.chat_input(
            "Ask about your documents", max_chars=length, disabled=blocked
        )
    with clear_col:
        if st.button(
            "Clear chat",
            icon=":material/delete_sweep:",
            disabled=not state.chat_history,
        ):
            state.chat_history = []
            st.rerun()
    question = typed or question
if question and not blocked:
    if question.strip():
        if len(question) > length:
            st.warning(f"Please use up to {length} characters.")
            st.stop()
        state.asked += 1
    else:
        st.stop()
    try:
        with st.spinner("Searching the document and generating answer..."):

            llm = rag["llm"]
            prompt = rag["prompt"]

            # Measure query rewriting
            rewrite_start = time.time()
            rewritten_question = rewrite_query(question, llm)
            rewrite_time = time.time() - rewrite_start

            retrieval_start = time.time()
            names = mentioned(question, all_document_names)
            if selected_document != "All documents":
                names = [selected_document]
            if not names:
                names = all_document_names
            if len(names) > 1 and is_multi_document_question(
                question, all_document_names
            ):
                reranked_docs = balanced_multi_document_retrieval(
                    rewritten_question,
                    {n: document_retrievers[n] for n in names},
                    total_k=top_k,
                )
            else:
                if len(names) == 1:
                    docs = document_retrievers[names[0]].invoke(rewritten_question)
                else:
                    docs = [
                        doc
                        for part in parts
                        for doc in part["retriever"].invoke(rewritten_question)
                    ]
                reranked_docs = rerank_documents(question, docs, top_k=top_k)

                reranked_docs = prioritize_recent_documents(reranked_docs)

                reranked_docs = reranked_docs[:top_k]

            if "MIN_RERANK_SCORE" in config:
                reranked_docs = [
                    d
                    for d in reranked_docs
                    if d.metadata["rerank_score"] >= float(config["MIN_RERANK_SCORE"])
                ]
            retrieval_time = time.time() - retrieval_start

            context_parts = []

            for i, doc in enumerate(reranked_docs, start=1):

                doc.metadata["citation_id"] = i

                source_file = doc.metadata.get("source_file", "Unknown")

                page = doc.metadata.get("page", "N/A")

                chunk_id = doc.metadata.get("chunk_id", "N/A")

                context_parts.append(
                    f"[SOURCE {i}]\n"
                    f"Document: {source_file}\n"
                    f"Page: {page}\n"
                    f"Chunk: {chunk_id}\n"
                    f"Content:\n"
                    f"{doc.page_content}"
                )

            context = "\n\n".join(context_parts)

            sources = []

            for i, doc in enumerate(reranked_docs, start=1):

                sources.append(
                    {
                        "citation_id": i,
                        "source": doc.metadata.get("source_file", "Unknown"),
                        "page": doc.metadata.get("page", "N/A"),
                        "chunk_id": doc.metadata.get("chunk_id", "N/A"),
                        "score": doc.metadata.get("rerank_score", 0),
                    }
                )

            formatted_prompt = prompt.format(context=context, question=question)

            answer_start = time.time()
            result = llm.invoke(formatted_prompt) if reranked_docs else None
            answer_time = time.time() - answer_start
            answer_text = (
                result.content
                if result
                else "I don't know based on the uploaded documents."
            )
            total_time = time.time() - rewrite_start

    except CloudModelError as exc:
        st.error(str(exc))
        st.stop()
    except Exception as exc:
        st.error(
            f"Query failed ({type(exc).__name__}). Check the retrieval models and try again."
            if api_key else f"Query failed ({type(exc).__name__}). Check local Ollama and the installed models."
        )
        st.stop()

    st.session_state.chat_history.append(
        {
            "question": question,
            "answer": answer_text,
            "model": getattr(llm, "last_model", "") if result else "",
            "sources": sources,
            "retrieval_time": retrieval_time,
            "answer_time": answer_time,
            "total_time": total_time,
            "final_chunks": len(reranked_docs),
        }
    )

    st.rerun()
