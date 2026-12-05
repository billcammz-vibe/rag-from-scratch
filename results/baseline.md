# Retrieval evaluation: baseline

- method: dense retrieval
- embedding_model: BAAI/bge-small-en-v1.5
- chunks: 1715
- largest_chunk_words: 200
- results_per_question: 20
- questions_sha: b4c25cccea52
- chunks_sha: 1889a79e506d

| Metric | Score |
|---|---|
| recall@1 | 0.307 |
| recall@5 | 0.681 |
| recall@10 | 0.744 |
| mrr | 0.844 |
| ndcg@10 | 0.687 |
| hit@1 | 0.773 |
| hit@5 | 0.955 |
| hit@10 | 0.955 |
| hit@20 | 0.977 |

Highest recall@1 these labels allow: 0.441
Latency per question: median 10.9 ms, p95 12.3 ms

| Category | Questions | hit@1 | hit@5 | mrr | ndcg@10 |
|---|---|---|---|---|---|
| confusable | 6 | 1.000 | 1.000 | 1.000 | 0.953 |
| detail | 11 | 0.909 | 1.000 | 0.955 | 0.734 |
| direct | 13 | 0.769 | 1.000 | 0.865 | 0.717 |
| paraphrase | 14 | 0.571 | 0.857 | 0.672 | 0.508 |

## Questions where the first relevant chunk was not ranked 1

| Id | First relevant rank | Question |
|---|---|---|
| q21 | not in top 20 | What message did the Voyager probes carry for any aliens who might find them? |
| q19 | 14 | How did a famous physicist show on television why cold weather mattered in the Challenger accident? |
| q12 | 4 | Where did the debris from America's first space station end up when it fell? |
| q15 | 4 | When did people first begin living on the International Space Station? |
| q32 | 4 | What was the first probe to successfully land on a comet, and how long did its battery last? |
| q11 | 3 | How did the Apollo 13 crew cope with carbon dioxide building up in their lifeboat module? |
| q08 | 2 | How much lunar material did the Apollo 11 astronauts bring up to the lunar module in their sample boxes? |
| q16 | 2 | Where do short-term visitors to the ISS sleep? |
| q18 | 2 | Why did the Space Shuttle Challenger break apart? |
| q40 | 2 | How much oxygen did the MOXIE experiment produce on Mars? |
