"""One table across all saved evaluation runs."""

COLUMNS = ("recall@1", "recall@5", "recall@10", "mrr", "ndcg@10", "hit@1", "hit@5", "hit@20")


def summary_report(runs: list[dict]) -> str:
    if len({(r["config"]["questions_sha"], r["config"]["chunks_sha"]) for r in runs}) != 1:
        raise ValueError("runs were measured on different questions or chunks. Evaluate all again.")
    lines = ["# All retrieval methods", "", f"{runs[0]['questions']} questions.", "",
             "| Run | " + " | ".join(COLUMNS) + " | median ms |",
             "|---" * (len(COLUMNS) + 2) + "|"]
    for run in runs:
        cells = " | ".join(f"{run['metrics'][c]:.3f}" for c in COLUMNS)
        lines.append(f"| {run['name']} | {cells} | {run['latency_ms']['median']:.1f} |")
    return "\n".join(lines) + "\n"
