"""Merge dense and keyword results with reciprocal rank fusion (RRF)."""
from dataclasses import replace

from rag import config
from rag.retrieval import SearchResult


def reciprocal_rank_fusion(rankings: list[list[str]], k: int = config.RRF_K) -> list[tuple[str, float]]:
    """Each list gives an item 1 / (k + rank). Sum those, and sort by the total.

    Only positions are used. Cosine similarities and BM25 scores are on unrelated
    scales, so adding the raw numbers would let one searcher drown out the other.
    """
    totals: dict[str, float] = {}
    for ranking in rankings:
        for rank, item in enumerate(ranking, 1):
            totals[item] = totals.get(item, 0.0) + 1.0 / (k + rank)
    # sorted() is stable: on a tie, the item seen first (from the first list) stays first.
    return sorted(totals.items(), key=lambda pair: -pair[1])


class HybridRetriever:
    def __init__(self, dense, keyword, pool: int = config.HYBRID_POOL):
        self.dense, self.keyword, self.pool = dense, keyword, pool

    def search(self, query: str, k: int = 5) -> list[SearchResult]:
        if k > self.pool:
            raise ValueError(f"k={k} is larger than the pool of {self.pool} per searcher")
        lists = [self.dense.search(query, self.pool), self.keyword.search(query, self.pool)]
        by_id = {r.chunk.chunk_id: r for results in lists for r in results}
        fused = reciprocal_rank_fusion([[r.chunk.chunk_id for r in results] for results in lists])
        return [replace(by_id[chunk_id], rank=rank, score=score)
                for rank, (chunk_id, score) in enumerate(fused[:k], 1)]
