# RAG from Scratch

A question-answering app over 32 Wikipedia articles about space, built without a RAG framework, for developers who want to see how each part works and whether it helps.

| A cited answer | A question the articles can't answer |
|---|---|
| ![An answer about the Challenger accident, with its first cited source open below it](docs/ui-answer.png) | ![The app saying it does not know, above the sources it searched](docs/ui-no-answer.png) |

These are real runs on my computer. There is no hosted demo.

## The problem

Language models can give confident answers that are wrong. Retrieval-augmented generation (RAG) gives the model source text to answer from, but it can still pick the wrong text or misread the right text. This project builds each step in plain Python and measures both kinds of mistake.

## How it works

```mermaid
flowchart LR
    Q[Question] --> D[Search by meaning]
    Q --> K[Search by keyword]
    D --> M[Merge, keep 20]
    K --> M
    M --> R[Rerank, keep 5]
    R --> L[Local language model]
    L --> A["Cited answer, or I don't know"]
```

Before the first question, the articles are split into 1,715 passages and indexed.

## Results

Checked on 2026-12-22 in a fresh install. All 70 tests pass, with no language model needed:

```bash
pytest
```

**Finding the right passage**, on 44 questions. Higher is better, and 1.0 is perfect.

| Method | Correct passage ranked first | Ranking quality (nDCG@10) |
|---|---|---|
| Meaning only (baseline) | 0.773 | 0.687 |
| Keyword only | 0.568 | 0.611 |
| Both, merged | 0.727 | 0.717 |
| Meaning, then rerank | 0.795 | 0.740 |
| **Both, then rerank** | **0.818** | **0.754 to 0.757** |

The best score is a range because the vector database uses approximate search, which can return slightly different candidates each run. Ten runs split evenly between the two values. At 0.754 the 95% interval for the gain over the baseline is -0.001 to +0.139, so 44 questions are not enough to prove the improvement.

```bash
for m in dense bm25 hybrid rerank hybrid-rerank; do python -m rag.cli evaluate --method $m; done
python -m rag.cli diff baseline hybrid-rerank
```

**Answering**, with a small local model (`qwen3:4b-instruct`). I generated all 54 answers again on 2026-12-22. Seven were worded differently from the saved set, and the first two scores below did not change. The sentence checks use the answers saved on 2026-12-05, because those are the ones with labels.

| Check | Result |
|---|---|
| Said "I don't know" when the articles had no answer | 10 of 10 |
| Cited a passage labelled as holding the answer | 43 of 44 |
| Sentences not supported by the source they cite | 7 of 65 |
| Of those 7, caught by the automatic checker | 4 |
| Supported sentences the checker flagged by mistake | 5 or 6 of 55, depending on the run |

Three more sentences were borderline and are left out of the last two rows.

```bash
python scripts/generation_check.py     # reuses the saved answers
python scripts/faithfulness_eval.py    # reuses the saved verdicts
```

To start fresh, delete `results/generation.json` and `results/faithfulness.json` first. That took about 20 minutes on my Mac.

The questions, answer labels and support labels were drafted by an AI assistant and have not been independently reviewed.

## One hard problem

One test question asks what message the Voyager probes carried for aliens. The answer is the Golden Record, but the right passages ranked 32nd or lower when searching by meaning. The reranker only sees the top 20, so it could not fix that.

I added keyword search and merged the two lists by position, because their scores are on different scales. The right passage now reaches the reranker, which puts it first. Merging alone was a mixed result: it helped seven questions and hurt seven. It pays off as a wider net in front of the reranker.

## Quick start

You need Python 3 (tested on 3.13, on an Apple silicon Mac). The install includes PyTorch, so it is large.

```bash
git clone https://github.com/billcammz-vibe/rag-from-scratch.git
cd rag-from-scratch
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .

python -m rag.cli ingest    # split the articles into passages
python -m rag.cli index     # downloads the embedding model once
python -m rag.cli search "message for aliens on Voyager" --method hybrid-rerank
```

Search works at this point. For written answers, install [Ollama](https://ollama.com), run `ollama serve`, then in a second terminal:

```bash
ollama pull qwen3:4b-instruct    # 2.5 GB
streamlit run app.py             # opens http://localhost:8501
```

Use `requirements-lock.txt` instead for the exact package versions. To use a paid model, see `.env.example`.

## Tech choices

| Choice | Reason |
|---|---|
| Plain Python, no RAG framework | Every step can be read and measured |
| `bge-small-en-v1.5` embeddings | Runs locally and reads passages up to 512 tokens |
| ChromaDB | Stores the index in a local folder, with no server |
| BM25 keyword search | Finds passages that search by meaning ranks too low |
| MiniLM cross-encoder | Reads the question and passage together before ranking |
| Ollama with `qwen3:4b-instruct` | Free, and questions stay on your computer |
| Streamlit | A small web page without separate frontend code |

## Known limits

- A real citation can sit on a wrong sentence, and the automatic checker missed 3 of 7. Check the source.
- The test set is small, and most questions ask for a single fact. The 10 unanswerable questions are mostly easy to refuse.
- Answers took about 9 to 12 seconds each on my machine.
- The Claude and OpenAI options have only been tested with fake clients.
- The article export drops most tables and some lists.
- It is a local learning project, with no accounts, file uploads or hosting.

## License

The code is under the [MIT License](LICENSE). The article text comes from English Wikipedia under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Each file in `data/raw/` records its source and revision.

The stage-by-stage build log is in [PROGRESS.md](PROGRESS.md).
