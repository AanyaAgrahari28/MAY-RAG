"""Check the portfolio documents without changing any settings."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check():
    from rag_utils import (
        get_knowledge_base_documents,
        load_document,
        source_for,
        FORMATS,
    )

    folder = ROOT / "demo"
    print("Checking", folder)
    if not folder.is_dir():
        print("Missing demo folder beside app.py.")
        return
    files = get_knowledge_base_documents(folder)
    readable = 0
    for path, _ in files:
        try:
            ok = any(d.page_content.strip() for d in load_document(path))
            status = "Readable" if ok else "No text - check for scans"
            readable += int(ok)
        except Exception as exc:
            status = "Cannot read - " + type(exc).__name__
        print(status, source_for(path))
    for f in folder.rglob("*"):
        if f.is_file() and f.suffix.lower() not in FORMATS:
            print("Unsupported", f.relative_to(folder))
    print(
        f"{readable} of {len(files)} supported files have readable text. General files are Admin only."
    )


if __name__ == "__main__":
    check()
