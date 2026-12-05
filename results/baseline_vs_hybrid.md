# baseline vs hybrid

44 questions. The interval is a paired bootstrap 95% range for the change;
if it includes 0, this question set cannot tell the change apart from chance.

| Metric | baseline | hybrid | Change | 95% interval |
|---|---|---|---|---|
| recall@1 | 0.307 | 0.300 | -0.007 | -0.065 to +0.052 |
| recall@5 | 0.681 | 0.688 | +0.007 | -0.060 to +0.081 |
| recall@10 | 0.744 | 0.802 | +0.058 | -0.015 to +0.136 |
| mrr | 0.844 | 0.833 | -0.011 | -0.097 to +0.074 |
| ndcg@10 | 0.687 | 0.717 | +0.030 | -0.027 to +0.088 |
| hit@1 | 0.773 | 0.727 | -0.045 | -0.182 to +0.091 |
| hit@5 | 0.955 | 0.977 | +0.023 | -0.045 to +0.114 |
| hit@10 | 0.955 | 1.000 | +0.045 | +0.000 to +0.114 |
| hit@20 | 0.977 | 1.000 | +0.023 | +0.000 to +0.068 |

| Latency per question | baseline | hybrid |
|---|---|---|
| median | 10.9 ms | 14.6 ms |
| p95 | 12.3 ms | 18.6 ms |

| Category | Questions | hit@1 | mrr | ndcg@10 |
|---|---|---|---|---|
| confusable | 6 | 1.000 → 0.833 | 1.000 → 0.917 | 0.953 → 0.909 |
| detail | 11 | 0.909 → 1.000 | 0.955 → 1.000 | 0.734 → 0.767 |
| direct | 13 | 0.769 → 0.769 | 0.865 → 0.885 | 0.717 → 0.708 |
| paraphrase | 14 | 0.571 → 0.429 | 0.672 → 0.618 | 0.508 → 0.605 |

## Improved: 7 questions (rank of first correct chunk)

| Id | Before | After | Question |
|---|---|---|---|
| q08 | 2 | 1 | How much lunar material did the Apollo 11 astronauts bring up to the lunar module in their sample boxes? |
| q11 | 3 | 1 | How did the Apollo 13 crew cope with carbon dioxide building up in their lifeboat module? |
| q15 | 4 | 1 | When did people first begin living on the International Space Station? |
| q18 | 2 | 1 | Why did the Space Shuttle Challenger break apart? |
| q19 | 14 | 4 | How did a famous physicist show on television why cold weather mattered in the Challenger accident? |
| q21 | not found | 5 | What message did the Voyager probes carry for any aliens who might find them? |
| q32 | 4 | 2 | What was the first probe to successfully land on a comet, and how long did its battery last? |

## Got worse: 7 questions (rank of first correct chunk)

| Id | Before | After | Question |
|---|---|---|---|
| q02 | 1 | 3 | What finally happened to the world's first artificial satellite? |
| q05 | 1 | 2 | How did Yuri Gagarin die? |
| q09 | 1 | 2 | Which Apollo 11 crew member stayed in orbit while the other two walked on the Moon? |
| q12 | 4 | 6 | Where did the debris from America's first space station end up when it fell? |
| q20 | 1 | 2 | What damaged Columbia's wing during its final launch? |
| q25 | 1 | 5 | What equipment failure limited how fast the Galileo Jupiter probe could send data home? |
| q27 | 1 | 2 | On what date did the Huygens lander touch down on Titan? |
