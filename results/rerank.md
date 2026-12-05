# Retrieval evaluation: rerank

- method: dense, then cross-encoder
- embedding_model: BAAI/bge-small-en-v1.5
- chunks: 1715
- largest_chunk_words: 200
- results_per_question: 20
- questions_sha: b4c25cccea52
- chunks_sha: 1889a79e506d

| Metric | Score |
|---|---|
| recall@1 | 0.333 |
| recall@5 | 0.701 |
| recall@10 | 0.801 |
| mrr | 0.863 |
| ndcg@10 | 0.740 |
| hit@1 | 0.795 |
| hit@5 | 0.955 |
| hit@10 | 0.977 |
| hit@20 | 0.977 |

Highest recall@1 these labels allow: 0.441
Latency per question: median 121.0 ms, p95 137.8 ms

| Category | Questions | hit@1 | hit@5 | mrr | ndcg@10 |
|---|---|---|---|---|---|
| confusable | 6 | 1.000 | 1.000 | 1.000 | 0.999 |
| detail | 11 | 0.909 | 1.000 | 0.932 | 0.772 |
| direct | 13 | 0.769 | 1.000 | 0.862 | 0.720 |
| paraphrase | 14 | 0.643 | 0.857 | 0.750 | 0.623 |

## Questions where the first relevant chunk was not ranked 1

| Id | First relevant rank | Question |
|---|---|---|
| q21 | not in top 20 | What message did the Voyager probes carry for any aliens who might find them? |
| q12 | 6 | Where did the debris from America's first space station end up when it fell? |
| q15 | 5 | When did people first begin living on the International Space Station? |
| q14 | 4 | Who holds the record for the longest single spaceflight, and how long was it? |
| q02 | 3 | What finally happened to the world's first artificial satellite? |
| q19 | 2 | How did a famous physicist show on television why cold weather mattered in the Challenger accident? |
| q20 | 2 | What damaged Columbia's wing during its final launch? |
| q32 | 2 | What was the first probe to successfully land on a comet, and how long did its battery last? |
| q40 | 2 | How much oxygen did the MOXIE experiment produce on Mars? |
