import math

import pytest

from rag import config
from rag.chunking import chunk_document, load_chunks
from rag.evaluation import runner
from rag.evaluation.dataset import Question, load_questions, relevant_chunks
from rag.evaluation.metrics import hit_at_k, ndcg_at_k, recall_at_k, reciprocal_rank
from rag.ingest import build_document, load_documents

RANKED = ["a", "x", "b", "y", "z"]
RELEVANT = {"a", "b"}


def test_recall_and_hit():
    assert recall_at_k(RANKED, RELEVANT, 1) == 0.5
    assert recall_at_k(RANKED, RELEVANT, 3) == 1.0
    assert hit_at_k(RANKED, RELEVANT, 1) == 1.0
    assert hit_at_k(["x", "a"], RELEVANT, 1) == 0.0


def test_reciprocal_rank():
    assert reciprocal_rank(["x", "y", "b"], RELEVANT) == pytest.approx(1 / 3)
    assert reciprocal_rank(["x", "y"], RELEVANT) == 0.0


def test_ndcg_against_hand_calculation():
    # relevant at positions 1 and 3; the ideal order would put them at 1 and 2
    expected = (1 + 1 / math.log2(4)) / (1 + 1 / math.log2(3))
    assert ndcg_at_k(RANKED, RELEVANT, 10) == pytest.approx(expected)
    assert ndcg_at_k(["a", "b"], RELEVANT, 10) == pytest.approx(1.0)
    assert ndcg_at_k(["x"], RELEVANT, 10) == 0.0


def test_quote_maps_to_every_overlapping_chunk():
    doc = build_document({"doc_id": "d", "title": "D", "url": "u", "revision_id": 1,
                          "text": "One two three. Four five six. Seven eight nine."})
    chunks = chunk_document(doc, size=6, overlap=3)
    q = Question("q1", "direct", "?", "!", [{"doc_id": "d", "quote": "Four five six."}])
    assert relevant_chunks(q, {"d": doc}, chunks) == {"d#0000", "d#0001"}


@pytest.mark.parametrize("quote", ["not in the text", "three. Four five six. Seven"])
def test_unusable_quotes_fail_loudly(quote):
    doc = build_document({"doc_id": "d", "title": "D", "url": "u", "revision_id": 1,
                          "text": "One two three. Four five six. Seven eight nine."})
    q = Question("q1", "direct", "?", "!", [{"doc_id": "d", "quote": quote}])
    with pytest.raises(ValueError):
        relevant_chunks(q, {"d": doc}, chunk_document(doc, size=3, overlap=0))


def test_evaluate_averages_over_questions():
    questions = [Question(i, "direct", i, "", []) for i in ("q1", "q2")]
    result = runner.evaluate(lambda q: ["a", "b"], questions, {"q1": {"a"}, "q2": {"b"}})
    assert result["metrics"]["hit@1"] == 0.5
    assert result["metrics"]["mrr"] == pytest.approx(0.75)


@pytest.mark.skipif(not config.CHUNKS_PATH.exists(), reason="run: python -m rag.cli ingest")
def test_every_real_question_has_labels():
    docs = {d.doc_id: d for d in load_documents(config.RAW_DIR)}
    chunks = load_chunks(config.CHUNKS_PATH)
    questions = load_questions(config.QUESTIONS_PATH)
    assert 25 <= len(questions) <= 50
    assert all(relevant_chunks(q, docs, chunks) for q in questions)
