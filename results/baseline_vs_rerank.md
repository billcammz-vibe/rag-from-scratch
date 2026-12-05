# baseline vs rerank

44 questions. The interval is a paired bootstrap 95% range for the change;
if it includes 0, this question set cannot tell the change apart from chance.

| Metric | baseline | rerank | Change | 95% interval |
|---|---|---|---|---|
| recall@1 | 0.307 | 0.333 | +0.027 | -0.030 to +0.095 |
| recall@5 | 0.681 | 0.701 | +0.020 | -0.051 to +0.100 |
| recall@10 | 0.744 | 0.801 | +0.057 | +0.004 to +0.121 |
| mrr | 0.844 | 0.863 | +0.018 | -0.056 to +0.090 |
| ndcg@10 | 0.687 | 0.740 | +0.053 | -0.001 to +0.111 |
| hit@1 | 0.773 | 0.795 | +0.023 | -0.091 to +0.136 |
| hit@5 | 0.955 | 0.955 | +0.000 | -0.068 to +0.068 |
| hit@10 | 0.955 | 0.977 | +0.023 | +0.000 to +0.068 |
| hit@20 | 0.977 | 0.977 | +0.000 | +0.000 to +0.000 |

| Latency per question | baseline | rerank |
|---|---|---|
| median | 11.8 ms | 120.7 ms |
| p95 | 17.7 ms | 129.7 ms |

| Category | Questions | hit@1 | mrr | ndcg@10 |
|---|---|---|---|---|
| confusable | 6 | 1.000 → 1.000 | 1.000 → 1.000 | 0.953 → 0.999 |
| detail | 11 | 0.909 → 0.909 | 0.955 → 0.932 | 0.734 → 0.772 |
| direct | 13 | 0.769 → 0.769 | 0.865 → 0.862 | 0.717 → 0.720 |
| paraphrase | 14 | 0.571 → 0.643 | 0.672 → 0.750 | 0.508 → 0.623 |

## Improved: 6 questions (rank of first correct chunk)

| Id | Before | After | Question |
|---|---|---|---|
| q08 | 2 | 1 | How much lunar material did the Apollo 11 astronauts bring up to the lunar module in their sample boxes? |
| q11 | 3 | 1 | How did the Apollo 13 crew cope with carbon dioxide building up in their lifeboat module? |
| q16 | 2 | 1 | Where do short-term visitors to the ISS sleep? |
| q18 | 2 | 1 | Why did the Space Shuttle Challenger break apart? |
| q19 | 14 | 2 | How did a famous physicist show on television why cold weather mattered in the Challenger accident? |
| q32 | 4 | 2 | What was the first probe to successfully land on a comet, and how long did its battery last? |

## Got worse: 5 questions (rank of first correct chunk)

| Id | Before | After | Question |
|---|---|---|---|
| q02 | 1 | 3 | What finally happened to the world's first artificial satellite? |
| q12 | 4 | 6 | Where did the debris from America's first space station end up when it fell? |
| q14 | 1 | 4 | Who holds the record for the longest single spaceflight, and how long was it? |
| q15 | 4 | 5 | When did people first begin living on the International Space Station? |
| q20 | 1 | 2 | What damaged Columbia's wing during its final launch? |
