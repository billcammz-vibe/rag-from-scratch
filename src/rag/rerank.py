"""Second stage: a cross-encoder reads the question together with each candidate and re-sorts them."""
from dataclasses import replace

from rag import config
from rag.embeddings import passage_text
from rag.retrieval import Retriever, SearchResult


class CrossEncoderScorer:
    def __init__(self, model_name: str = config.RERANKER_MODEL,
                 revision: str = config.RERANKER_REVISION):
        from sentence_transformers import CrossEncoder
        from transformers.utils import logging

        logging.disable_progress_bar()
        self.model_name = model_name
        try:
            self.model = CrossEncoder(model_name, revision=revision, local_files_only=True)
        except OSError:
            print(f"Downloading {model_name} (first run only)...")
            self.model = CrossEncoder(model_name, revision=revision)

    def score(self, query: str, passages: list[str]) -> list[float]:
        # Raw model outputs: only their order matters. They are not similarities or probabilities.
        pairs = [(query, passage) for passage in passages]
        return [float(s) for s in self.model.predict(pairs, show_progress_bar=False)]


class RerankingRetriever:
    """Retrieve many cheaply, then spend the expensive model on just those."""

    def __init__(self, retriever: Retriever | None = None, scorer=None,
                 candidates: int = config.RERANK_CANDIDATES):
        self.retriever = retriever or Retriever()
        self.scorer = scorer or CrossEncoderScorer()
        self.candidates = candidates

    def search(self, query: str, k: int = config.RERANK_TOP_N) -> list[SearchResult]:
        if k > self.candidates:
            raise ValueError(f"cannot keep {k} results from only {self.candidates} candidates")
        found = self.retriever.search(query, self.candidates)
        # The reranker sees the same "title | section" context the embedder saw.
        scores = self.scorer.score(query, [passage_text(r.chunk) for r in found])
        ordered = sorted(zip(scores, found), key=lambda pair: -pair[0])  # stable: ties keep the earlier order
        return [replace(r, rank=rank, score=score, first_stage_rank=r.rank)
                for rank, (score, r) in enumerate(ordered[:k], 1)]
