"""One place that knows how to assemble each search method, so CLI and evaluation agree."""
from rag import config
from rag.retrieval import Retriever

METHODS = {
    "dense": "dense retrieval",
    "bm25": "BM25 keyword search",
    "hybrid": "dense + BM25, reciprocal rank fusion",
    "rerank": "dense, then cross-encoder",
    "hybrid-rerank": "dense + BM25 fusion, then cross-encoder",
}


def build_searcher(method: str, candidates: int = config.RERANK_CANDIDATES):
    """Return an object with .search(query, k). `candidates` only matters when reranking."""
    if method not in METHODS:
        raise ValueError(f"unknown method {method!r}; choose from {', '.join(METHODS)}")
    if method == "bm25":
        from rag.bm25 import BM25Retriever

        return BM25Retriever()
    searcher = Retriever()
    if method.startswith("hybrid"):
        from rag.bm25 import BM25Retriever
        from rag.hybrid import HybridRetriever

        searcher = HybridRetriever(searcher, BM25Retriever())
    if method.endswith("rerank"):
        from rag.rerank import RerankingRetriever

        searcher = RerankingRetriever(searcher, candidates=candidates)
    return searcher
