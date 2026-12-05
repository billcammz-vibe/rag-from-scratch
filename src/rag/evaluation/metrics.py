"""Retrieval metrics for ONE question.

`ranked` is the list of chunk ids returned, best first. `relevant` is the set of
chunk ids that answer the question. Relevance is yes/no.
"""
import math


def recall_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """Share of all relevant chunks that appear in the top k."""
    return len(relevant & set(ranked[:k])) / len(relevant)


def hit_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """1 if at least one relevant chunk is in the top k, else 0."""
    return float(bool(relevant & set(ranked[:k])))


def reciprocal_rank(ranked: list[str], relevant: set[str]) -> float:
    """1 / position of the first relevant chunk; 0 if none was returned."""
    for position, chunk_id in enumerate(ranked, 1):
        if chunk_id in relevant:
            return 1.0 / position
    return 0.0


def ndcg_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """Rewards relevant chunks more the higher they sit, scaled so a perfect order is 1."""
    gain = sum(1 / math.log2(position + 1)
               for position, chunk_id in enumerate(ranked[:k], 1) if chunk_id in relevant)
    ideal = sum(1 / math.log2(position + 1) for position in range(1, min(len(relevant), k) + 1))
    return gain / ideal
