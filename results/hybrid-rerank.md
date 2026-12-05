# Retrieval evaluation: hybrid-rerank

- method: dense + BM25 fusion, then cross-encoder
- embedding_model: BAAI/bge-small-en-v1.5
- chunks: 1715
- largest_chunk_words: 200
- results_per_question: 20
- questions_sha: b4c25cccea52
- chunks_sha: 1889a79e506d

| Metric | Score |
|---|---|
| recall@1 | 0.341 |
| recall@5 | 0.718 |
| recall@10 | 0.815 |
| mrr | 0.884 |
| ndcg@10 | 0.757 |
| hit@1 | 0.818 |
| hit@5 | 0.977 |
| hit@10 | 1.000 |
| hit@20 | 1.000 |

Highest recall@1 these labels allow: 0.441
Latency per question: median 124.1 ms, p95 132.5 ms

| Category | Questions | hit@1 | hit@5 | mrr | ndcg@10 |
|---|---|---|---|---|---|
| confusable | 6 | 1.000 | 1.000 | 1.000 | 0.983 |
| detail | 11 | 0.909 | 1.000 | 0.927 | 0.787 |
| direct | 13 | 0.769 | 1.000 | 0.862 | 0.693 |
| paraphrase | 14 | 0.714 | 0.929 | 0.820 | 0.698 |

## Questions where the first relevant chunk was not ranked 1

| Id | First relevant rank | Question |
|---|---|---|
| q12 | 7 | Where did the debris from America's first space station end up when it fell? |
| q14 | 5 | Who holds the record for the longest single spaceflight, and how long was it? |
| q15 | 5 | When did people first begin living on the International Space Station? |
| q02 | 3 | What finally happened to the world's first artificial satellite? |
| q19 | 2 | How did a famous physicist show on television why cold weather mattered in the Challenger accident? |
| q20 | 2 | What damaged Columbia's wing during its final launch? |
| q32 | 2 | What was the first probe to successfully land on a comet, and how long did its battery last? |
| q40 | 2 | How much oxygen did the MOXIE experiment produce on Mars? |
