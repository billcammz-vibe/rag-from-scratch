# RAG from scratch

A small Retrieval-Augmented Generation system over 32 Wikipedia articles on space
exploration, built in stages to learn how each part works and to **measure** whether it helps.
No RAG framework: chunking, rank fusion, metrics and the prompt are plain Python.

Everything runs locally and free by default.

**Highlights**

- Hybrid search plus reranking raised nDCG@10 from 0.687 to 0.757 on 44 labelled questions.
- The system declined all 10 questions the articles cannot answer.
- Checking answers sentence by sentence found 7 of 65 that their cited sources do not support.
  An automatic LLM judge, measured against those labels, caught 4 of the 7.

## What it looks like

| An answer with its cited source | A question the articles cannot answer |
|---|---|
| ![A cited answer about the Challenger accident, with source 1 opened below it](docs/ui-answer.png) | ![The page replying that it does not know, above the five sources it searched](docs/ui-no-answer.png) |

These are real runs of the local web page.

## How it works

```mermaid
flowchart TD
    subgraph prep["Preparation (run once)"]
        A["32 articles<br/>data/raw"] --> B["Clean and chunk<br/>1,715 chunks"]
        B --> C["Embed<br/>bge-small-en-v1.5"]
        C --> D[("ChromaDB<br/>index/")]
    end
    subgraph query["Each question"]
        Q["Question"] --> E["Dense search<br/>top 50"]
        Q --> F["BM25 keyword search<br/>top 50"]
        E --> G["Reciprocal rank fusion<br/>keep 20"]
        F --> G
        G --> H["Cross-encoder rerank<br/>keep 5"]
        H --> I["LLM with numbered sources<br/>qwen3:4b-instruct"]
        I --> J["Answer with citations,<br/>or I don't know"]
    end
    D --> E
    B --> F
```

| Part | Choice | Code |
|---|---|---|
| Chunking | Whole sentences, up to 200 words, up to 40 overlapping, never across sections | `src/rag/chunking.py` |
| Embeddings | `BAAI/bge-small-en-v1.5`, 384 dimensions | `src/rag/embeddings.py` |
| Vector store | ChromaDB, cosine distance | `src/rag/store.py` |
| Keyword search | BM25 (`rank-bm25`) | `src/rag/bm25.py` |
| Fusion | Reciprocal rank fusion, k = 60 | `src/rag/hybrid.py` |
| Reranker | `cross-encoder/ms-marco-MiniLM-L-6-v2` | `src/rag/rerank.py` |
| Generation | Ollama by default; Claude or OpenAI optional | `src/rag/generate.py`, `src/rag/llm.py` |
| Evaluation | Recall@k, hit@k, MRR, nDCG@10, bootstrap intervals | `src/rag/evaluation/` |

## Setup

Needs Python 3.11 or newer. Developed on an Apple silicon Mac with Python 3.13.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt      # large: includes PyTorch
pip install -e .

python -m rag.cli ingest             # chunk the articles
python -m rag.cli index              # embed them (downloads the embedding model once)
pytest
```

For the exact package versions behind the results below, install
`requirements-lock.txt` instead of `requirements.txt`.

For answer generation, install [Ollama](https://ollama.com) and fetch the model (2.5 GB):

```bash
brew install ollama                  # macOS with Homebrew
ollama serve                         # leave running in its own terminal
ollama pull qwen3:4b-instruct        # in a second terminal
```

The reranker model downloads the first time you use a reranking method.

## Usage

```bash
python -m rag.cli ask "Why did the Space Shuttle Challenger break apart?"
python -m rag.cli ask "How tall was Yuri Gagarin?" --show-context   # see what the model read
python -m rag.cli search "message for aliens on Voyager" --method hybrid-rerank
```

`--method` is one of `dense` (default for `search`), `bm25`, `hybrid`, `rerank`,
`hybrid-rerank`. `ask` always uses `hybrid-rerank`. Run `python -m rag.cli --help` for all
commands, including ones for inspecting chunks, vectors and similarity.

### Web page

```bash
streamlit run app.py                 # with `ollama serve` running; opens http://localhost:8501
```

Type a question to see the answer next to the five sources the model was given, with the
cited ones opened. It listens only on your own computer, and usage statistics are turned
off (`.streamlit/config.toml`). Stop it with Ctrl+C.

### Using a paid model instead

Copy `.env.example` to `.env`, set `LLM_PROVIDER` to `anthropic` or `openai`, and
`pip install` the package of the same name. OpenAI also needs `LLM_MODEL`. For Claude, sign
in with `ant auth login` or set `ANTHROPIC_API_KEY`; for OpenAI set `OPENAI_API_KEY`. Never
commit `.env`. These two adapters have only been tested with fake clients, not against the
live APIs.

## Evaluation

### Retrieval

44 hand-labelled questions (`data/eval/questions.jsonl`, readable in
`data/eval/review.md`). A label is a quote from an article; any chunk holding the whole
quote counts as correct.

| Method | recall@5 | recall@10 | MRR | nDCG@10 | hit@1 | hit@5 | hit@20 | median ms |
|---|---|---|---|---|---|---|---|---|
| dense (baseline) | 0.681 | 0.744 | 0.844 | 0.687 | 0.773 | 0.955 | 0.977 | 10.9 |
| BM25 | 0.597 | 0.729 | 0.697 | 0.611 | 0.568 | 0.864 | 1.000 | 1.8 |
| hybrid | 0.688 | 0.802 | 0.833 | 0.717 | 0.727 | 0.977 | 1.000 | 14.6 |
| dense + rerank | 0.701 | 0.801 | 0.863 | 0.740 | 0.795 | 0.955 | 0.977 | 121.0 |
| **hybrid + rerank** | **0.718** | **0.815** | **0.884** | **0.757** | **0.818** | **0.977** | **1.000** | 124.1 |

Latency is from one machine and varies a little between runs. Against the baseline, the
95% bootstrap interval for hybrid + rerank excludes zero only for nDCG@10
(+0.071, from +0.004 to +0.140). With 44 questions, treat the other gains as unproven.

By question type, baseline against hybrid + rerank:

| Type | Questions | MRR | nDCG@10 |
|---|---|---|---|
| paraphrase | 14 | 0.672 → 0.820 | 0.508 → 0.698 |
| detail | 11 | 0.955 → 0.927 | 0.734 → 0.787 |
| direct | 13 | 0.865 → 0.862 | 0.717 → 0.693 |
| confusable | 6 | 1.000 → 1.000 | 0.953 → 0.983 |

### Generation

`qwen3:4b-instruct` on the 44 questions above plus 10 that the articles cannot answer.

| Check | Result |
|---|---|
| Unanswerable: said it does not know | 10 of 10 |
| Answerable: a labelled chunk was among the 5 sources | 43 of 44 |
| Answerable: gave an answer | 44 of 44 |
| Answers citing a labelled chunk | 43 of 44 |
| Answers citing a source number that does not exist | 0 of 44 |
| Median seconds per question | 12.3 |

**These checks do not measure whether answers are true.** Reading them showed errors that
pass every check. For example, asked about carbon dioxide on Apollo 13, the model said the
crew improvised *canisters*; the source says they improvised an *adapter* so that existing
canisters would fit. All answers are in `results/generation.md`.

### Reproducing

```bash
for m in dense bm25 hybrid rerank hybrid-rerank; do python -m rag.cli evaluate --method $m; done
python -m rag.cli summary
python -m rag.cli diff baseline hybrid-rerank
python scripts/rerank_depth.py
python scripts/generation_check.py   # needs Ollama; reuses saved answers that are still valid
```

To force every answer to be generated again, delete `results/generation.json` (about 12
minutes on the development machine).

### Faithfulness check

Does each sentence follow from the sources it cites? Two checks, scored on 65 sentences
from the saved answers and 20 correct sentences with one error planted in each
(`data/eval/faithfulness.jsonl`).

| | Number rule | LLM judge |
|---|---|---|
| Real unsupported sentences caught | 0 of 7 | 4 of 7 |
| Planted errors caught | 5 of 20 | 20 of 20 |
| Supported sentences wrongly flagged | 0 of 55 | 6 of 55 |

- The **number rule** flags a number that appears nowhere in the cited sources. It is
  instant and cannot see swapped names or roles.
- The **LLM judge** is `qwen3:4b-instruct` again, about 8 s per sentence. Of its 10 flags on
  real sentences, 4 matched the labels. At least one of its explanations misquoted the
  source, so read the source, not just the verdict.
- Planted errors are blunt next to real ones; do not read 20 of 20 as real-world accuracy.
- Three further sentences were labelled borderline and are left out above; the judge
  passed all three.
- Labels were written by an AI assistant before the judge ran and have not been
  independently reviewed. The judge prompt was not tuned on them.

```bash
python -m rag.cli ask "Why was the Galileo spacecraft deliberately destroyed?" --check
python scripts/faithfulness_eval.py    # needs Ollama; reuses saved verdicts
```

## Lessons learned

1. **Build the test set before improving anything.** It turned "this looks better" into
   numbers, and showed that several changes helped some questions and hurt others.
2. **Labels are the weakest link.** The first labels missed correct passages that used other
   words. Each time a new method surfaced unlabelled results, they had to be checked, or
   that method would have been scored unfairly.
3. **A reranker can only reorder what it is given.** The chunks answering the Voyager
   "message for aliens" question ranked below the top 20 in dense search, so reranking could
   not help. Adding keyword search brought them into the candidates.
4. **Hybrid search alone was a mixed result** here: better for some questions, worse for as
   many. Its value was as a wider net in front of the reranker.
5. **Better ranking costs time.** Reranking took retrieval from about 11 ms to about 120 ms.
   Next to roughly 12 s of local generation that hardly matters; in a search box it might.
6. **Similar is not the same.** The embedding model scores "Voyager 1 was launched in 1977"
   and the same sentence about Voyager 2 at 0.92, and a sentence and its negation at 0.78.
7. **A real citation can sit on a wrong claim.** Checking citation numbers is easy;
   checking that the source supports the sentence is a separate problem.
8. **Verify the tests too.** One "unanswerable" question turned out to be answerable: the
   check used to confirm it had cut off long sentences. The model was right and the label
   was wrong.

## Limitations and next ideas

- The questions were drafted by an AI model that had read the articles, and have not been
  independently reviewed. Most ask for a single fact.
- Chunk sizes were compared only by chunk statistics, not by retrieval scores.
- The 10 unanswerable questions are mostly easy to refuse.
- The faithfulness check is optional, slow and misses subtle errors.
- The article export drops most tables and some lists.
- Possible next steps: harder questions, a stronger or independent faithfulness judge,
  trying other chunk sizes, and comparing a larger generation model.

## Project layout

```
data/raw/        article snapshot (revision ids recorded)
data/eval/       questions and labels
src/rag/         the library and command line
scripts/         download, reranker depth experiment, generation check
app.py           optional web page
docs/            screenshots
results/         saved evaluation runs and reports
tests/           pytest suite
PROGRESS.md      stage-by-stage log of decisions and results
```

## License

The code is released under the [MIT License](LICENSE). The article text is not covered by it;
see below.

## Data

Article text is from English Wikipedia, licensed
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Each file in `data/raw/`
records its source and revision. `scripts/download_data.py` fetches missing articles;
`--force` replaces the snapshot with newer text, which can invalidate evaluation labels.
