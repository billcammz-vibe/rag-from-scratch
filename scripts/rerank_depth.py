"""How many candidates should the reranker see? Quality and latency at several depths."""
from rag import config
from rag.evaluation import runner
from rag.evaluation.dataset import load_eval_set
from rag.rerank import RerankingRetriever

questions, relevant, _, _ = load_eval_set()
reranker = RerankingRetriever()
lines = ["# Reranker candidate depth", "",
         "Exploratory: measured on the same questions as the main results.", "",
         "| Candidates | hit@1 | hit@5 | recall@5 | mrr (top 5) | median ms |", "|---|---|---|---|---|---|"]
for depth in (5, 10, 20, 50):
    reranker.candidates = depth
    # Only the 5 kept results are scored, so every row is judged the same way.
    result = runner.evaluate(
        lambda q: [r.chunk.chunk_id for r in reranker.search(q, config.RERANK_TOP_N)], questions, relevant)
    m = result["metrics"]
    lines.append(f"| {depth} | {m['hit@1']:.3f} | {m['hit@5']:.3f} | {m['recall@5']:.3f} "
                 f"| {m['mrr']:.3f} | {result['latency_ms']['median']:.0f} |")
report = "\n".join(lines) + "\n"
(config.RESULTS_DIR / "rerank_depth.md").write_text(report, encoding="utf-8")
print(report)
