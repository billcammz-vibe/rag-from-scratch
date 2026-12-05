"""Score any ranking method on the labelled questions, and write the results down."""
import hashlib
import json
import statistics
import time
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

from rag.evaluation.dataset import Question
from rag.evaluation.metrics import hit_at_k, ndcg_at_k, recall_at_k, reciprocal_rank

# How many results every method must return. Stage 5 reranks exactly this many.
DEPTH = 20

# A ranker takes a question and returns chunk ids, best first.
Ranker = Callable[[str], list[str]]


def score_one(ranked: list[str], relevant: set[str]) -> dict[str, float]:
    return {
        "recall@1": recall_at_k(ranked, relevant, 1),
        "recall@5": recall_at_k(ranked, relevant, 5),
        "recall@10": recall_at_k(ranked, relevant, 10),
        "mrr": reciprocal_rank(ranked, relevant),
        "ndcg@10": ndcg_at_k(ranked, relevant, 10),
        "hit@1": hit_at_k(ranked, relevant, 1),
        "hit@5": hit_at_k(ranked, relevant, 5),
        "hit@10": hit_at_k(ranked, relevant, 10),
        f"hit@{DEPTH}": hit_at_k(ranked, relevant, DEPTH),
    }


def mean_scores(rows: list[dict]) -> dict[str, float]:
    # Every question counts equally, however many relevant chunks it has.
    return {name: statistics.mean(r["scores"][name] for r in rows) for name in rows[0]["scores"]}


def evaluate(ranker: Ranker, questions: list[Question], relevant: dict[str, set[str]]) -> dict:
    ranker(questions[0].question)  # warm-up, so one-off startup cost is not timed
    rows = []
    for q in questions:
        started = time.perf_counter()
        ranked = ranker(q.question)[:DEPTH]
        elapsed = (time.perf_counter() - started) * 1000
        wanted = relevant[q.id]
        rows.append({
            "id": q.id, "category": q.category, "question": q.question,
            "relevant": sorted(wanted),
            "first_relevant_rank": next((i for i, c in enumerate(ranked, 1) if c in wanted), None),
            "ranked": ranked, "latency_ms": elapsed, "scores": score_one(ranked, wanted),
        })
    latencies = sorted(r["latency_ms"] for r in rows)
    categories = sorted({r["category"] for r in rows})
    return {
        "questions": len(rows),
        "metrics": mean_scores(rows),
        "best_possible_recall@1": statistics.mean(1 / len(relevant[q.id]) for q in questions),
        "by_category": {c: {"questions": sum(r["category"] == c for r in rows),
                            **mean_scores([r for r in rows if r["category"] == c])}
                        for c in categories},
        "latency_ms": {"median": statistics.median(latencies),
                       "p95": latencies[int(0.95 * (len(latencies) - 1))]},
        "per_question": rows,
    }


def file_hash(path: Path) -> str:
    # Lets us tell whether two result files were measured against the same data.
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def markdown_report(name: str, result: dict) -> str:
    m = result["metrics"]
    lines = [f"# Retrieval evaluation: {name}", ""]
    lines += [f"- {key}: {value}" for key, value in result["config"].items()]
    lines += ["", "| Metric | Score |", "|---|---|"]
    for key in ("recall@1", "recall@5", "recall@10", "mrr", "ndcg@10",
                "hit@1", "hit@5", "hit@10", f"hit@{DEPTH}"):
        lines.append(f"| {key} | {m[key]:.3f} |")
    lines += ["", f"Highest recall@1 these labels allow: {result['best_possible_recall@1']:.3f}",
              f"Latency per question: median {result['latency_ms']['median']:.1f} ms, "
              f"p95 {result['latency_ms']['p95']:.1f} ms", "",
              "| Category | Questions | hit@1 | hit@5 | mrr | ndcg@10 |", "|---|---|---|---|---|---|"]
    for category, s in result["by_category"].items():
        lines.append(f"| {category} | {s['questions']} | {s['hit@1']:.3f} | {s['hit@5']:.3f} "
                     f"| {s['mrr']:.3f} | {s['ndcg@10']:.3f} |")
    lines += ["", "## Questions where the first relevant chunk was not ranked 1", "",
              "| Id | First relevant rank | Question |", "|---|---|---|"]
    worst = [r for r in result["per_question"] if r["first_relevant_rank"] != 1]
    for r in sorted(worst, key=lambda r: -(r["first_relevant_rank"] or DEPTH + 1)):
        lines.append(f"| {r['id']} | {r['first_relevant_rank'] or f'not in top {DEPTH}'} | {r['question']} |")
    return "\n".join(lines) + "\n"


def save(name: str, result: dict, results_dir: Path) -> tuple[Path, Path]:
    results_dir.mkdir(parents=True, exist_ok=True)
    result = {"name": name, "created": datetime.now().isoformat(timespec="seconds"), **result}
    json_path, md_path = results_dir / f"{name}.json", results_dir / f"{name}.md"
    json_path.write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    md_path.write_text(markdown_report(name, result), encoding="utf-8")
    return json_path, md_path
