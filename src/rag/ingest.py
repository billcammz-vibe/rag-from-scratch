"""Load raw articles, strip what we don't want to search, and remember section boundaries."""
import json
import re
from dataclasses import dataclass
from pathlib import Path

# These sections are link lists and citations: they match many queries and answer none.
SKIP_SECTIONS = {
    "see also", "references", "external links", "notes", "further reading",
    "bibliography", "citations", "sources", "footnotes", "gallery",
}
HEADING = re.compile(r"^(={2,6})\s*(.*?)\s*\1\s*$")


@dataclass(frozen=True)
class Section:
    path: str   # e.g. "Mission profile > Launch"
    start: int  # character offsets into Document.text
    end: int


@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    url: str
    revision_id: int
    text: str   # cleaned text; every offset in the project points into this
    sections: list[Section]


def normalize(line: str) -> str:
    # Non-breaking and doubled spaces would make later exact-quote matching fail.
    line = line.replace(" ", " ").replace("​", "")
    line = re.sub(r"\(\s*[;,]\s*", "(", line)  # leftovers of stripped pronunciations
    line = re.sub(r"\(\s*\)", "", line)
    return re.sub(r"[ \t]+", " ", line).strip()


def split_sections(raw: str) -> list[tuple[str, str]]:
    """Return (section path, body) pairs, leaving out unwanted sections and their children."""
    headings: list[tuple[int, str]] = []  # stack of (level, title)
    body: list[str] = []
    found: list[tuple[str, str]] = []

    def flush() -> None:
        skipped = any(title.lower() in SKIP_SECTIONS for _, title in headings)
        text = "\n".join(body)
        if text and not skipped:
            path = " > ".join(title for _, title in headings) or "Introduction"
            found.append((path, text))
        body.clear()

    for line in raw.splitlines():
        line = normalize(line)
        match = HEADING.match(line)
        if match:
            flush()
            level = len(match.group(1))
            while headings and headings[-1][0] >= level:
                headings.pop()
            headings.append((level, match.group(2)))
        elif line:
            body.append(line)
    flush()
    return found


def build_document(record: dict) -> Document:
    parts: list[str] = []
    sections: list[Section] = []
    offset = 0
    for path, body in split_sections(record["text"]):
        sections.append(Section(path, offset, offset + len(body)))
        parts.append(body)
        offset += len(body) + 2  # the "\n\n" that joins sections
    return Document(
        doc_id=record["doc_id"], title=record["title"], url=record["url"],
        revision_id=record["revision_id"], text="\n\n".join(parts), sections=sections,
    )


def load_documents(raw_dir: Path) -> list[Document]:
    paths = sorted(raw_dir.glob("*.json"))
    if not paths:
        raise FileNotFoundError(f"No articles in {raw_dir}. Run: python scripts/download_data.py")
    return [build_document(json.loads(p.read_text(encoding="utf-8"))) for p in paths]
