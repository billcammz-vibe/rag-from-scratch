# Retrieval evaluation: hybrid

- method: dense + BM25, reciprocal rank fusion
- embedding_model: BAAI/bge-small-en-v1.5
- chunks: 1715
- largest_chunk_words: 200
- results_per_question: 20
- questions_sha: b4c25cccea52
- chunks_sha: 1889a79e506d

| Metric | Score |
|---|---|
| recall@1 | 0.300 |
| recall@5 | 0.688 |
| recall@10 | 0.802 |
| mrr | 0.833 |
| ndcg@10 | 0.717 |
| hit@1 | 0.727 |
| hit@5 | 0.977 |
| hit@10 | 1.000 |
| hit@20 | 1.000 |

Highest recall@1 these labels allow: 0.441
Latency per question: median 14.6 ms, p95 18.6 ms

| Category | Questions | hit@1 | hit@5 | mrr | ndcg@10 |
|---|---|---|---|---|---|
| confusable | 6 | 0.833 | 1.000 | 0.917 | 0.909 |
| detail | 11 | 1.000 | 1.000 | 1.000 | 0.767 |
| direct | 13 | 0.769 | 1.000 | 0.885 | 0.708 |
| paraphrase | 14 | 0.429 | 0.929 | 0.618 | 0.605 |

## Questions where the first relevant chunk was not ranked 1

| Id | First relevant rank | Question |
|---|---|---|
| q12 | 6 | Where did the debris from America's first space station end up when it fell? |
| q21 | 5 | What message did the Voyager probes carry for any aliens who might find them? |
| q25 | 5 | What equipment failure limited how fast the Galileo Jupiter probe could send data home? |
| q19 | 4 | How did a famous physicist show on television why cold weather mattered in the Challenger accident? |
| q02 | 3 | What finally happened to the world's first artificial satellite? |
| q05 | 2 | How did Yuri Gagarin die? |
| q09 | 2 | Which Apollo 11 crew member stayed in orbit while the other two walked on the Moon? |
| q16 | 2 | Where do short-term visitors to the ISS sleep? |
| q20 | 2 | What damaged Columbia's wing during its final launch? |
| q27 | 2 | On what date did the Huygens lander touch down on Titan? |
| q32 | 2 | What was the first probe to successfully land on a comet, and how long did its battery last? |
| q40 | 2 | How much oxygen did the MOXIE experiment produce on Mars? |
