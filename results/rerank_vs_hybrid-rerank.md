# rerank vs hybrid-rerank

44 questions. The interval is a paired bootstrap 95% range for the change;
if it includes 0, this question set cannot tell the change apart from chance.

| Metric | rerank | hybrid-rerank | Change | 95% interval |
|---|---|---|---|---|
| recall@1 | 0.333 | 0.341 | +0.008 | +0.000 to +0.023 |
| recall@5 | 0.701 | 0.718 | +0.018 | -0.030 to +0.068 |
| recall@10 | 0.801 | 0.815 | +0.014 | -0.044 to +0.071 |
| mrr | 0.863 | 0.884 | +0.021 | -0.004 to +0.068 |
| ndcg@10 | 0.740 | 0.757 | +0.017 | -0.024 to +0.066 |
| hit@1 | 0.795 | 0.818 | +0.023 | +0.000 to +0.068 |
| hit@5 | 0.955 | 0.977 | +0.023 | +0.000 to +0.068 |
| hit@10 | 0.977 | 1.000 | +0.023 | +0.000 to +0.068 |
| hit@20 | 0.977 | 1.000 | +0.023 | +0.000 to +0.068 |

| Latency per question | rerank | hybrid-rerank |
|---|---|---|
| median | 121.0 ms | 124.1 ms |
| p95 | 137.8 ms | 132.5 ms |

| Category | Questions | hit@1 | mrr | ndcg@10 |
|---|---|---|---|---|
| confusable | 6 | 1.000 → 1.000 | 1.000 → 1.000 | 0.999 → 0.983 |
| detail | 11 | 0.909 → 0.909 | 0.932 → 0.927 | 0.772 → 0.787 |
| direct | 13 | 0.769 → 0.769 | 0.862 → 0.862 | 0.720 → 0.693 |
| paraphrase | 14 | 0.643 → 0.714 | 0.750 → 0.820 | 0.623 → 0.698 |

## Improved: 1 questions (rank of first correct chunk)

| Id | Before | After | Question |
|---|---|---|---|
| q21 | not found | 1 | What message did the Voyager probes carry for any aliens who might find them? |

## Got worse: 2 questions (rank of first correct chunk)

| Id | Before | After | Question |
|---|---|---|---|
| q12 | 6 | 7 | Where did the debris from America's first space station end up when it fell? |
| q14 | 4 | 5 | Who holds the record for the longest single spaceflight, and how long was it? |
