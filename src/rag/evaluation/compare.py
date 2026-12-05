"""Put two saved evaluation runs side by side."""
import random
import statistics

METRICS = ("recall@1", "recall@5", "recall@10", "mrr", "ndcg@10", "hit@1", "hit@5", "hit@10", "hit@20")


def bootstrap_interval(differences: list[float], rounds: int = 10_000, seed: int = 0) -> tuple[float, float]:
    """95% range of the mean difference if we had drawn a similar set of questions again."""
    rng = random.Random(seed)
    means = sorted(statistics.fmean(rng.choices(differences, k=len(differences))) for _ in range(rounds))
    return means[int(0.025 * rounds)], means[int(0.975 * rounds) - 1]


def comparison_report(before: dict, after: dict) -> str:
    for key in ("questions_sha", "chunks_sha"):
        # Different answer keys or chunks would make the difference meaningless.
        if before["config"][key] != after["config"][key]:
            raise ValueError(f"runs are not comparable: {key} differs. Evaluate both again.")
    old = {r["id"]: r for r in before["per_question"]}
    lines = [f"# {before['name']} vs {after['name']}", "",
             f"{after['questions']} questions. The interval is a paired bootstrap 95% range for the change;",
             "if it includes 0, this question set cannot tell the change apart from chance.", "",
             f"| Metric | {before['name']} | {after['name']} | Change | 95% interval |",
             "|---|---|---|---|---|"]
    for metric in METRICS:
        differences = [r["scores"][metric] - old[r["id"]]["scores"][metric] for r in after["per_question"]]
        low, high = bootstrap_interval(differences)
        a, b = before["metrics"][metric], after["metrics"][metric]
        lines.append(f"| {metric} | {a:.3f} | {b:.3f} | {b - a:+.3f} | {low:+.3f} to {high:+.3f} |")
    lines += ["", f"| Latency per question | {before['name']} | {after['name']} |", "|---|---|---|"]
    for key in ("median", "p95"):
        lines.append(f"| {key} | {before['latency_ms'][key]:.1f} ms | {after['latency_ms'][key]:.1f} ms |")

    lines += ["", "| Category | Questions | hit@1 | mrr | ndcg@10 |", "|---|---|---|---|---|"]
    for category, b in after["by_category"].items():
        a = before["by_category"][category]
        cells = " | ".join(f"{a[m]:.3f} → {b[m]:.3f}" for m in ("hit@1", "mrr", "ndcg@10"))
        lines.append(f"| {category} | {b['questions']} | {cells} |")

    def rank_of(row):
        return row["first_relevant_rank"] or 10**6

    def show(row):
        return str(row["first_relevant_rank"] or "not found")

    for title, moved in (("Improved", lambda a, b: rank_of(b) < rank_of(a)),
                         ("Got worse", lambda a, b: rank_of(b) > rank_of(a))):
        rows = [r for r in after["per_question"] if moved(old[r["id"]], r)]
        lines += ["", f"## {title}: {len(rows)} questions (rank of first correct chunk)", "",
                  "| Id | Before | After | Question |", "|---|---|---|---|"]
        lines += [f"| {r['id']} | {show(old[r['id']])} | {show(r)} | {r['question']} |" for r in rows]
    return "\n".join(lines) + "\n"
