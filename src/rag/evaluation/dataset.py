"""The labelled questions, and how their evidence quotes become chunk ids."""
import json
from dataclasses import dataclass
from pathlib import Path

from rag import config
from rag.chunking import Chunk, load_chunks
from rag.ingest import Document, load_documents


@dataclass(frozen=True)
class Question:
    id: str
    category: str
    question: str
    answer: str
    evidence: list[dict]  # [{"doc_id": ..., "quote": ...}]; any one of them answers


def load_questions(path: Path) -> list[Question]:
    with path.open(encoding="utf-8") as f:
        questions = [Question(**json.loads(line)) for line in f if line.strip()]
    if len({q.id for q in questions}) != len(questions):
        raise ValueError("question ids must be unique")
    return questions


def relevant_chunks(question: Question, docs: dict[str, Document], chunks: list[Chunk]) -> set[str]:
    """Every chunk that fully contains one of the question's evidence quotes."""
    found: set[str] = set()
    for evidence in question.evidence:
        doc_id, quote = evidence["doc_id"], evidence["quote"]
        text = docs[doc_id].text
        position = text.find(quote)
        if position < 0:
            raise ValueError(f"{question.id}: quote not found in {doc_id}: {quote!r}")
        holders: set[str] = set()
        while position >= 0:
            end = position + len(quote)
            holders.update(c.chunk_id for c in chunks
                           if c.doc_id == doc_id and c.start <= position and end <= c.end)
            position = text.find(quote, position + 1)
        if not holders:
            # With very small chunks a quote can be cut in two. Fail loudly: silently
            # dropping a label would quietly change the scores.
            raise ValueError(f"{question.id}: no chunk holds the whole quote: {quote!r}")
        found |= holders
    return found


def load_eval_set():
    """The questions, their relevant chunk ids, and the documents and chunks behind them."""
    docs = {d.doc_id: d for d in load_documents(config.RAW_DIR)}
    chunks = load_chunks(config.CHUNKS_PATH)
    questions = load_questions(config.QUESTIONS_PATH)
    relevant = {q.id: relevant_chunks(q, docs, chunks) for q in questions}
    return questions, relevant, docs, chunks
