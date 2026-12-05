"""Vector store behaviour, using a tiny fake embedder so no model is needed."""
import numpy as np
import pytest

from rag.chunking import Chunk
from rag.store import build_index, open_collection


class FakeEmbedder:
    """Counts three words, so we know exactly which vectors should be close."""
    model_name = "fake"
    max_tokens = 50
    words = ("mars", "moon", "sun")

    def count_tokens(self, text):
        return len(text.split())

    def vector(self, text):
        v = np.array([text.lower().count(w) for w in self.words], dtype=float) + 0.01
        return v / np.linalg.norm(v)

    def embed_passages(self, texts, progress=False):
        return np.array([self.vector(t) for t in texts])


def chunk(i, text):
    return Chunk(f"d#{i:04}", "d", "Doc", "Introduction", "url", 1, 0, len(text), len(text.split()), text)


def test_index_persists_text_metadata_and_uses_cosine(tmp_path):
    build_index([chunk(0, "mars mars"), chunk(1, "moon moon")], FakeEmbedder(), tmp_path)
    collection = open_collection(tmp_path)  # reopened from disk
    result = collection.query(query_embeddings=[(FakeEmbedder().vector("moon") * 7).tolist()], n_results=2)
    assert result["ids"][0][0] == "d#0001"
    assert result["documents"][0][0] == "moon moon"
    assert result["metadatas"][0][0]["section"] == "Introduction"
    # A query 7 times longer still has distance ~0: only direction counts under cosine.
    assert result["distances"][0][0] == pytest.approx(0.0, abs=1e-4)


def test_rebuild_removes_stale_chunks(tmp_path):
    build_index([chunk(0, "mars"), chunk(1, "moon")], FakeEmbedder(), tmp_path)
    build_index([chunk(0, "sun")], FakeEmbedder(), tmp_path)
    assert open_collection(tmp_path).count() == 1


def test_over_long_chunks_are_refused(tmp_path):
    with pytest.raises(ValueError, match="exceed"):
        build_index([chunk(0, "mars " * 60)], FakeEmbedder(), tmp_path)


def test_missing_index_gives_a_helpful_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="rag.cli index"):
        open_collection(tmp_path)
