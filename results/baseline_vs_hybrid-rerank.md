# baseline vs hybrid-rerank

44 questions. The interval is a paired bootstrap 95% range for the change;
if it includes 0, this question set cannot tell the change apart from chance.

| Metric | baseline | hybrid-rerank | Change | 95% interval |
|---|---|---|---|---|
| recall@1 | 0.307 | 0.341 | +0.034 | -0.025 to +0.102 |
| recall@5 | 0.681 | 0.718 | +0.038 | -0.045 to +0.127 |
| recall@10 | 0.744 | 0.815 | +0.071 | -0.002 to +0.150 |
| mrr | 0.844 | 0.884 | +0.039 | -0.046 to +0.127 |
| ndcg@10 | 0.687 | 0.757 | +0.071 | +0.004 to +0.140 |
| hit@1 | 0.773 | 0.818 | +0.045 | -0.068 to +0.182 |
| hit@5 | 0.955 | 0.977 | +0.023 | -0.045 to +0.114 |
| hit@10 | 0.955 | 1.000 | +0.045 | +0.000 to +0.114 |
| hit@20 | 0.977 | 1.000 | +0.023 | +0.000 to +0.068 |

| Latency per question | baseline | hybrid-rerank |
|---|---|---|
| median | 10.9 ms | 124.1 ms |
| p95 | 12.3 ms | 132.5 ms |

| Category | Questions | hit@1 | mrr | ndcg@10 |
|---|---|---|---|---|
| confusable | 6 | 1.000 → 1.000 | 1.000 → 1.000 | 0.953 → 0.983 |
| detail | 11 | 0.909 → 0.909 | 0.955 → 0.927 | 0.734 → 0.787 |
| direct | 13 | 0.769 → 0.769 | 0.865 → 0.862 | 0.717 → 0.693 |
| paraphrase | 14 | 0.571 → 0.714 | 0.672 → 0.820 | 0.508 → 0.698 |

## Improved: 7 questions (rank of first correct chunk)

| Id | Before | After | Question |
|---|---|---|---|
| q08 | 2 | 1 | How much lunar material did the Apollo 11 astronauts bring up to the lunar module in their sample boxes? |
| q11 | 3 | 1 | How did the Apollo 13 crew cope with carbon dioxide building up in their lifeboat module? |
| q16 | 2 | 1 | Where do short-term visitors to the ISS sleep? |
| q18 | 2 | 1 | Why did the Space Shuttle Challenger break apart? |
| q19 | 14 | 2 | How did a famous physicist show on television why cold weather mattered in the Challenger accident? |
| q21 | not found | 1 | What message did the Voyager probes carry for any aliens who might find them? |
| q32 | 4 | 2 | What was the first probe to successfully land on a comet, and how long did its battery last? |

## Got worse: 5 questions (rank of first correct chunk)

| Id | Before | After | Question |
|---|---|---|---|
| q02 | 1 | 3 | What finally happened to the world's first artificial satellite? |
| q12 | 4 | 7 | Where did the debris from America's first space station end up when it fell? |
| q14 | 1 | 5 | Who holds the record for the longest single spaceflight, and how long was it? |
| q15 | 4 | 5 | When did people first begin living on the International Space Station? |
| q20 | 1 | 2 | What damaged Columbia's wing during its final launch? |
