"""Keyword search with BM25: rewards chunks that share rare words with the question."""
import re
from pathlib import Path

from rank_bm25 import BM25Okapi

from rag import config
from rag.chunking import Chunk, load_chunks
from rag.embeddings import passage_text
from rag.retrieval import SearchResult

# Words so common that matching them says nothing about the topic.
STOPWORDS = frozenset("""a an and are as at be by did do does for from had has have how in is it its
of on or that the their them they this to was were what when where which who whom whose why
with""".split())


def tokenize(text: str) -> list[str]:
    # No stemming: "land" and "landed" count as different words. Simple, and a known limit.
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS]


class BM25Retriever:
    def __init__(self, chunks: list[Chunk] | None = None, path: Path = config.CHUNKS_PATH):
        self.chunks = chunks if chunks is not None else load_chunks(path)
        # Same "title | section" context the embedder sees, so the comparison is fair.
        tokens = [tokenize(passage_text(c)) for c in self.chunks]
        self.words = [set(t) for t in tokens]
        self.index = BM25Okapi(tokens)  # built in memory; takes well under a second here

    def search(self, query: str, k: int = 5) -> list[SearchResult]:
        if k < 1:
            raise ValueError(f"k must be at least 1, got {k}")
        terms = tokenize(query)
        scores = self.index.get_scores(terms)
        # A chunk sharing no word with the question is not a result at all.
        matching = [i for i, words in enumerate(self.words) if words.intersection(terms)]
        best = sorted(matching, key=lambda i: -scores[i])[:k]
        return [SearchResult(rank, float(scores[i]), self.chunks[i]) for rank, i in enumerate(best, 1)]
