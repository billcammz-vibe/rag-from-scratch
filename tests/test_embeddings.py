"""Tests against the real model. Skipped if it has not been downloaded."""
import numpy as np
import pytest

from rag import config
from rag.embeddings import Embedder, cosine_similarity


def test_cosine_similarity_basics():
    assert cosine_similarity([1, 0], [5, 0]) == pytest.approx(1.0)   # length is ignored
    assert cosine_similarity([1, 0], [0, 3]) == pytest.approx(0.0)
    assert cosine_similarity([1, 0], [-2, 0]) == pytest.approx(-1.0)


@pytest.fixture(scope="module")
def embedder():
    from huggingface_hub import try_to_load_from_cache

    if not isinstance(try_to_load_from_cache(
            config.EMBEDDING_MODEL, "model.safetensors", revision=config.EMBEDDING_REVISION), str):
        pytest.skip("embedding model not downloaded; run: python -m rag.cli index")
    return Embedder()


def test_vectors_have_expected_shape_and_unit_length(embedder):
    vectors = embedder.embed_passages(["one", "two"])
    assert vectors.shape == (2, 384)
    assert np.linalg.norm(vectors, axis=1) == pytest.approx([1.0, 1.0], abs=1e-5)


def test_similar_sentences_score_higher_than_unrelated(embedder):
    base, similar, unrelated = embedder.embed_passages([
        "The rover landed on Mars.",
        "A robotic vehicle touched down on the red planet.",
        "I need to renew my car insurance.",
    ])
    assert cosine_similarity(base, similar) > cosine_similarity(base, unrelated) + 0.2
