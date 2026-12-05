import pytest

from rag.bm25 import BM25Retriever, tokenize
from rag.hybrid import HybridRetriever, reciprocal_rank_fusion
from rag.pipeline import build_searcher
from rag.retrieval import SearchResult
from test_store import chunk

CHUNKS = [chunk(0, "the rover drove across the plain"), chunk(1, "the probe carries a golden record"),
          chunk(2, "the telescope observed a distant galaxy"), chunk(3, "engineers tested the engine")]


def test_tokenize_lowercases_and_drops_filler_words():
    assert tokenize("What IS the Golden-Record of Voyager 2?") == ["golden", "record", "voyager", "2"]


def test_bm25_finds_shared_words_and_returns_nothing_without_any():
    searcher = BM25Retriever(CHUNKS)
    assert searcher.search("golden record", k=3)[0].chunk.chunk_id == "d#0001"
    assert len(searcher.search("golden record", k=3)) == 1
    assert searcher.search("lasagna", k=3) == []


def test_rrf_by_hand():
    fused = reciprocal_rank_fusion([["a", "b", "c"], ["c", "a"]], k=60)
    assert [item for item, _ in fused] == ["a", "c", "b"]
    assert dict(fused)["a"] == pytest.approx(1 / 61 + 1 / 62)
    assert dict(fused)["b"] == pytest.approx(1 / 62)


class Fixed:
    def __init__(self, *indexes):
        self.results = [SearchResult(r, 1.0, CHUNKS[i]) for r, i in enumerate(indexes, 1)]

    def search(self, query, k):
        return self.results[:k]


def test_hybrid_rewards_agreement_and_keeps_one_sided_finds():
    results = HybridRetriever(Fixed(0, 1), Fixed(2, 1), pool=5).search("q", k=3)
    assert results[0].chunk.chunk_id == "d#0001"  # second in both beats first in only one
    assert {r.chunk.chunk_id for r in results[1:]} == {"d#0000", "d#0002"}
    assert [r.rank for r in results] == [1, 2, 3]


def test_unknown_method_is_rejected():
    with pytest.raises(ValueError, match="unknown method"):
        build_searcher("magic")
