import pytest

from rag import config
from rag.evaluation.compare import bootstrap_interval, comparison_report
from rag.rerank import RerankingRetriever
from rag.retrieval import Retriever
from rag.store import build_index
from test_retrieval import QueryableFake
from test_store import chunk


class PrefersSun:
    """A fake reranker that disagrees with the dense order on purpose."""

    def score(self, query, passages):
        self.seen = passages
        return [float(p.count("sun")) for p in passages]


@pytest.fixture
def dense(tmp_path):
    chunks = [chunk(0, "moon moon moon"), chunk(1, "moon moon sun"), chunk(2, "moon sun sun sun")]
    build_index(chunks, QueryableFake(), tmp_path)
    return Retriever(QueryableFake(), tmp_path)


def test_reranker_reorders_and_remembers_first_stage_rank(dense):
    scorer = PrefersSun()
    results = RerankingRetriever(dense, scorer, candidates=3).search("moon", k=2)
    assert [r.chunk.chunk_id for r in results] == ["d#0002", "d#0001"]
    assert [(r.rank, r.first_stage_rank) for r in results] == [(1, 3), (2, 2)]
    assert scorer.seen[0].startswith("Doc | Introduction\n")


def test_reranker_cannot_rescue_what_was_not_retrieved(dense):
    results = RerankingRetriever(dense, PrefersSun(), candidates=2).search("moon", k=2)
    assert "d#0002" not in [r.chunk.chunk_id for r in results]


def test_cannot_keep_more_than_the_candidates(dense):
    with pytest.raises(ValueError):
        RerankingRetriever(dense, PrefersSun(), candidates=2).search("moon", k=3)


def test_bootstrap_interval():
    assert bootstrap_interval([0.5] * 10) == (0.5, 0.5)
    low, high = bootstrap_interval([1.0, -1.0] * 20)
    assert low < 0 < high


def test_runs_on_different_labels_are_not_compared():
    a = {"config": {"questions_sha": "1", "chunks_sha": "x"}}
    b = {"config": {"questions_sha": "2", "chunks_sha": "x"}}
    with pytest.raises(ValueError, match="questions_sha"):
        comparison_report(a, b)


def test_real_reranker_prefers_the_passage_that_answers():
    from huggingface_hub import try_to_load_from_cache

    if not isinstance(try_to_load_from_cache(
            config.RERANKER_MODEL, "model.safetensors", revision=config.RERANKER_REVISION), str):
        pytest.skip("reranker not downloaded")
    from rag.rerank import CrossEncoderScorer

    good, same_topic, unrelated = CrossEncoderScorer().score("How large is Webb's primary mirror?", [
        "Webb's primary mirror is 6.5 m in diameter.",
        "Webb was launched on an Ariane 5 rocket.",
        "I need to renew my car insurance.",
    ])
    assert good > same_topic > unrelated
