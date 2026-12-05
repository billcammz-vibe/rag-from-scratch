"""Cut documents into overlapping chunks made of whole sentences.

Rules:
1. A chunk never crosses a section boundary, so it stays on one topic.
2. A chunk holds whole sentences, up to `size` words.
3. Neighbouring chunks in a section share up to `overlap` words of whole sentences.
4. A chunk's text is an exact slice of the document, so we can always trace it back.
"""
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from rag.ingest import Document

Span = tuple[int, int]

# A possible sentence end: punctuation, space, then something that can start a sentence.
BOUNDARY = re.compile(r"""[.!?]["”')\]]*(\s+)(?=["“'(\[]?[A-Z0-9])""")
# Words whose trailing dot usually does NOT end a sentence.
ABBREVIATIONS = {
    "u.s.", "u.k.", "dr.", "mr.", "mrs.", "ms.", "st.", "mt.", "lt.", "col.", "gen.",
    "capt.", "cmdr.", "maj.", "sgt.", "adm.", "prof.", "sen.", "rep.", "gov.", "jr.",
    "no.", "vs.", "approx.", "e.g.", "i.e.", "fig.", "a.m.", "p.m.",
}


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    doc_id: str
    title: str
    section: str
    url: str
    revision_id: int
    start: int  # character offsets into Document.text
    end: int
    n_words: int
    text: str


def count_words(text: str) -> int:
    return len(text.split())


def _is_abbreviation(text_before: str) -> bool:
    last = text_before.rsplit(None, 1)[-1].lstrip("(\"'“").lower()
    is_initial = len(last) == 2 and last[0].isalpha()  # "John F. Kennedy"
    return is_initial or last in ABBREVIATIONS


def sentence_spans(text: str, start: int, end: int) -> list[Span]:
    """Character spans of the sentences in text[start:end]. A newline always ends one."""
    spans: list[Span] = []
    for line in re.finditer(r"[^\n]+", text[start:end]):
        content, base = line.group(), start + line.start()
        begin = 0
        for match in BOUNDARY.finditer(content):
            if _is_abbreviation(content[: match.start(1)]):
                continue
            spans.append((base + begin, base + match.start(1)))
            begin = match.end(1)
        spans.append((base + begin, base + len(content)))
    return spans


def _limit_length(text: str, spans: list[Span], size: int) -> list[Span]:
    """Break any single sentence longer than a whole chunk into word groups."""
    result: list[Span] = []
    for start, end in spans:
        words = [(start + m.start(), start + m.end()) for m in re.finditer(r"\S+", text[start:end])]
        for i in range(0, len(words), size):
            group = words[i : i + size]
            result.append((group[0][0], group[-1][1]))
    return result


def pack(lengths: list[int], size: int, overlap: int) -> list[tuple[int, int]]:
    """Group consecutive sentences into [first, last+1) ranges. Each length must be <= size."""
    ranges: list[tuple[int, int]] = []
    first = 0
    while first < len(lengths):
        stop, total = first, 0
        while stop < len(lengths) and total + lengths[stop] <= size:
            total += lengths[stop]
            stop += 1
        ranges.append((first, stop))
        if stop == len(lengths):
            break
        # Walk backwards to collect the sentences the next chunk will repeat.
        back, shared = stop, 0
        while back - 1 > first and shared + lengths[back - 1] <= overlap:
            back -= 1
            shared += lengths[back]
        # The repeated part must leave room for at least one new sentence.
        while back < stop and shared + lengths[stop] > size:
            shared -= lengths[back]
            back += 1
        first = back
    return ranges


def chunk_document(doc: Document, size: int, overlap: int) -> list[Chunk]:
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError(f"need size > 0 and 0 <= overlap < size, got size={size}, overlap={overlap}")
    chunks: list[Chunk] = []
    for section in doc.sections:
        spans = _limit_length(doc.text, sentence_spans(doc.text, section.start, section.end), size)
        lengths = [count_words(doc.text[s:e]) for s, e in spans]
        for first, stop in pack(lengths, size, overlap):
            start, end = spans[first][0], spans[stop - 1][1]
            text = doc.text[start:end]
            chunks.append(Chunk(
                chunk_id=f"{doc.doc_id}#{len(chunks):04}", doc_id=doc.doc_id, title=doc.title,
                section=section.path, url=doc.url, revision_id=doc.revision_id,
                start=start, end=end, n_words=count_words(text), text=text,
            ))
    return chunks


def chunk_corpus(docs: list[Document], size: int, overlap: int) -> list[Chunk]:
    return [chunk for doc in docs for chunk in chunk_document(doc, size, overlap)]


def save_chunks(chunks: list[Chunk], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(asdict(chunk), ensure_ascii=False) + "\n")


def load_chunks(path: Path) -> list[Chunk]:
    if not path.exists():
        raise FileNotFoundError(f"{path} not found. Run: python -m rag.cli ingest")
    with path.open(encoding="utf-8") as f:
        return [Chunk(**json.loads(line)) for line in f]
