"""Dense retrieval: find the chunks whose vectors point closest to the question's vector."""
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from rag import config
from rag.chunking import Chunk
from rag.store import open_collection


@dataclass(frozen=True)
class SearchResult:
    rank: int
    score: float  # higher is better; cosine similarity unless reranked
    chunk: Chunk
    first_stage_rank: int | None = None  # position before reranking, if it was reranked


class Retriever:
    """Holds the loaded model and open index, so they are set up once for many questions."""

    def __init__(self, embedder=None, index_dir: Path = config.INDEX_DIR):
        self.collection = open_collection(index_dir)  # fails fast, before the slow model load
        if embedder is None:
            from rag.embeddings import Embedder

            embedder = Embedder()
        # Vectors from different models live on different "maps" and cannot be compared.
        built_with = self.collection.metadata["embedding_model"]
        if built_with != embedder.model_name:
            raise ValueError(f"Index was built with {built_with}, not {embedder.model_name}. "
                             "Run: python -m rag.cli index")
        self.embedder = embedder

    def search_by_vector(self, vector, k: int) -> list[SearchResult]:
        found = self.collection.query(
            query_embeddings=[vector.tolist()], n_results=k,
            include=["documents", "metadatas", "distances"],
        )
        rows = zip(found["ids"][0], found["documents"][0], found["metadatas"][0], found["distances"][0])
        return [
            # Chroma returns cosine distance; flip it back into similarity.
            SearchResult(rank, 1.0 - distance, Chunk(chunk_id=chunk_id, text=text, **metadata))
            for rank, (chunk_id, text, metadata, distance) in enumerate(rows, 1)
        ]

    def search(self, query: str, k: int = 5) -> list[SearchResult]:
        if not query.strip():
            raise ValueError("the question is empty")
        if k < 1:
            raise ValueError(f"k must be at least 1, got {k}")
        return self.search_by_vector(self.embedder.embed_query(query), k)


@lru_cache(maxsize=1)
def _default_retriever() -> Retriever:
    return Retriever()


def search(query: str, k: int = 5) -> list[SearchResult]:
    """The k chunks most similar to the query, best first."""
    return _default_retriever().search(query, k)
