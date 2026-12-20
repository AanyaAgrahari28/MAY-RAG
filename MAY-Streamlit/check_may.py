"""Run from the folder containing app.py. No server or embeddings required."""

from pathlib import Path
import secrets
import sys
import re
import os
import tempfile
import tomllib as toml

ROOT = Path(__file__).resolve().parent


def setup():
    path = ROOT / ".streamlit" / "secrets.toml"
    path.parent.mkdir(exist_ok=True)
    old = path.read_text(encoding="utf-8-sig") if path.exists() else ""
    config = toml.loads(old)
    if str(config.get("ADMIN_PASSWORD", "")).strip() not in (
        "",
        "0000",
        "0",
        "choose-your-password",
    ):
        print(
            "Existing Admin password kept. To change it, edit .streamlit/secrets.toml."
        )
        return
    password = secrets.token_urlsafe(18)
    line = f'ADMIN_PASSWORD = "{password}"'
    if "ADMIN_PASSWORD" in config:
        new = re.sub(r"(?m)^[ \t]*ADMIN_PASSWORD[ \t]*=.*$", line, old, count=1)
    else:
        new = line + "\n" + old
    if toml.loads(new) != {**config, "ADMIN_PASSWORD": password}:
        raise ValueError()
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as f:
        f.write(new)
    try:
        os.replace(f.name, path)
    finally:
        Path(f.name).unlink(missing_ok=True)
    print("Save your private Admin password:", password)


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
    if "--setup" in sys.argv:
        try:
            setup()
        except Exception:
            sys.exit(
                "Could not set password. Check permissions and TOML syntax in .streamlit/secrets.toml."
            )
    check()
