from pathlib import Path


def load_text_documents(root: Path) -> list[tuple[str, str]]:
    docs: list[tuple[str, str]] = []
    for path in sorted(root.rglob("*.md")):
        docs.append((path.stem, path.read_text(encoding="utf-8").strip()))
    return docs
