import pytest

from rag import config
from rag.retrieval import Retriever
from rag.store import build_index
from test_store import FakeEmbedder, chunk


class QueryableFake(FakeEmbedder):
    def embed_query(self, text):
        return self.vector(text)


@pytest.fixture
def retriever(tmp_path):
    chunks = [chunk(0, "mars mars"), chunk(1, "moon moon"), chunk(2, "mars moon")]
    build_index(chunks, QueryableFake(), tmp_path)
    return Retriever(QueryableFake(), tmp_path)


def test_results_are_ranked_best_first(retriever):
    results = retriever.search("moon", k=3)
    assert [r.chunk.chunk_id for r in results] == ["d#0001", "d#0002", "d#0000"]
    assert [r.rank for r in results] == [1, 2, 3]
    assert results[0].score > results[1].score > results[2].score
    assert results[0].score == pytest.approx(1.0, abs=1e-4)


def test_chunks_come_back_intact(retriever):
    assert retriever.search("mars", k=1)[0].chunk == chunk(0, "mars mars")


@pytest.mark.parametrize("query,k", [("  ", 3), ("mars", 0)])
def test_bad_input_is_rejected(retriever, query, k):
    with pytest.raises(ValueError):
        retriever.search(query, k)


def test_model_mismatch_is_caught(tmp_path):
    build_index([chunk(0, "mars")], QueryableFake(), tmp_path)
    other = QueryableFake()
    other.model_name = "another-model"
    with pytest.raises(ValueError, match="was built with"):
        Retriever(other, tmp_path)


@pytest.mark.skipif(not (config.INDEX_DIR / "chroma.sqlite3").exists(), reason="no index built")
def test_real_search_finds_the_right_article():
    results = Retriever().search("Who was the first human to travel into space?", k=5)
    assert any(r.chunk.doc_id in ("yuri-gagarin", "vostok-1") for r in results)
