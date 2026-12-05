# RAG from scratch: progress log

## How we work
One stage at a time. Each stage ends with: what we built, concept, how to run,
proof, 2 questions. Then wait for "next". Ask before any paid API or large download.

## Status
| Stage | Topic                    | Status |
|-------|--------------------------|--------|
| 0     | Plan and setup           | done, plan approved |
| 1     | Ingestion and chunking   | done |
| 2     | Embeddings, vector store | done |
| 3     | Retrieval                | done |
| 4     | Retrieval evaluation     | done (user moved on without label changes) |
| 5     | Reranking                | done |
| 6     | Hybrid search (optional) | done |
| 7     | Generation with citations| done |
| 8     | Polish                   | done, including the optional Streamlit UI |

## Decisions (approved 2026-12-05, including the Stage 2 downloads)
- Python 3.13 in `.venv`; package lives in `src/rag`, installed with `pip install -e .`
- Dataset: 32 English Wikipedia articles on space exploration (titles verified to exist).
  Overlapping topics make retrieval hard enough to measure. License: CC BY-SA 4.0.
- Embeddings: `BAAI/bge-small-en-v1.5` (512-token input; all-MiniLM-L6-v2 cuts off at 256)
- Vector store: ChromaDB, persisted in `index/`, cosine distance set explicitly
- Reranker: `cross-encoder/ms-marco-MiniLM-L-6-v2`
- Eval labels: record source article + evidence quote, derive the correct chunk ids
  from it, so labels survive a change of chunk size
- LLM: provider read from `.env`; default is local Ollama `qwen3:4b-instruct` (free,
  approved at Stage 7). Claude and OpenAI are optional and paid.

## Dataset
Sputnik 1, Vostok 1, Yuri Gagarin, Neil Armstrong, Apollo program, Apollo 11,
Apollo 13, Skylab, Mir, International Space Station, Space Shuttle program,
Space Shuttle Challenger disaster, Space Shuttle Columbia disaster, Voyager program,
Voyager 1, Voyager 2, Pioneer 10, Galileo (spacecraft), Cassini–Huygens, New Horizons,
Juno (spacecraft), Rosetta (spacecraft), Parker Solar Probe, Hubble Space Telescope,
James Webb Space Telescope, Kepler space telescope, Curiosity (rover),
Perseverance (rover), Opportunity (rover), Chandrayaan-3, Artemis program, Falcon 9

## Stage 1 results (2026-12-05)
- 32 articles, 240,627 raw words, snapshot in `data/raw/` (revision ids recorded; the
  files are no longer gitignored because a re-download would fetch newer text)
- Chunking: whole sentences, max 200 words, up to 40 words overlap, never across sections
- 1,715 chunks; median 173 words; 37 under 30 words (mostly lead-ins to lists or tables
  that the plain-text export drops). Kept for now: some hold facts.
- Reference-style sections (References, See also, External links...) are removed
- Chunk text is an exact slice of the cleaned document (`start`/`end`), for eval labels

## Stage 2 results (2026-12-05)
- torch 2.15.0, sentence-transformers, chromadb 1.5.9 installed (.venv is 1.4 GB)
- bge-small-en-v1.5 (384 dims, revision pinned in config.py), runs on Apple GPU (mps)
- Embedded text is "Title | Section" + chunk text; longest is 353 tokens (limit 512)
- 1,715 vectors in `index/` (20 MB fresh, 25 MB after one rebuild), cosine space; `index` rebuilds
- Similarity demo: paraphrase 0.812, unrelated 0.432, negation 0.780,
  "Voyager 1" vs "Voyager 2" 0.922 (a known weakness to watch in Stages 3-6)

## Stage 3 results (2026-12-05)
- `rag.retrieval.search(query, k)` and `python -m rag.cli search "..." [-k 5] [--full]`
- Median over 35 queries: 8.8 ms to embed the question, 0.9 ms vector search
- Chroma's approximate (HNSW) search matched exact search on 140/140 top-20 results (7 questions)
- Observed failures to measure later: Apollo 13 CO2 and Challenger cause both rank a
  topical chunk without the answer at #1, with the answering chunk lower
- Off-topic questions still return k results; there is no built-in "nothing found"

## Stage 4 results (2026-12-05)
- 44 questions in `data/eval/questions.jsonl` (drafted by Claude from article text);
  readable copy: `data/eval/review.md` (`python -m rag.cli review`). **Not yet reviewed.**
- Labels are evidence quotes; correct chunks = those holding a whole quote
- Labels were widened twice after the first run (missed paraphrases such as "gold-plated
  audio-visual disc"), by pooling embedding top 6 + keyword top 5 for every question.
  Unfound labels may remain.
- Baseline (results/baseline.json, .md): recall@1 0.310, recall@5 0.693,
  recall@10 0.747, MRR 0.844, nDCG@10 0.689, hit@5 0.955
- Metrics use binary relevance; every method returns 20 results (runner.DEPTH)
- Known bias: written by someone who had read the articles and seen some Stage 3 results;
  mostly single-fact questions

## Stage 5 results (2026-12-05)
- cross-encoder/ms-marco-MiniLM-L-6-v2 (88 MB, revision pinned); longest pair 374 tokens
- `rag.rerank.RerankingRetriever`: dense top 20, rerank, keep 5; `search --rerank`
- Pooled the reranker's unlabelled top 5 (60 chunks), added 3 correct ones; now 131
  labels. Both methods re-evaluated, so baseline numbers differ slightly from Stage 4.
- baseline -> rerank: hit@1 .773 -> .795, MRR .844 -> .863, nDCG@10 .687 -> .740,
  recall@10 .744 -> .801, hit@5 .955 -> .955; median latency 12 -> 121 ms
- Only recall@10's bootstrap interval excludes 0, and barely. 6 questions better, 5 worse.
- q21 (Golden Record) correct chunks sit at dense ranks 32, 46, 53: outside the 20
  candidates. Good test for hybrid search.
- results/: baseline, rerank, baseline_vs_rerank.md, rerank_depth.md (exploratory)

## Stage 6 results (2026-12-05)
- BM25 (rank-bm25 0.2.2, no stemming, small stopword list) + RRF (k=60, 50 per searcher),
  fixed before measuring. `--method dense|bm25|hybrid|rerank|hybrid-rerank`
- Pooled 59 new unlabelled results from the new methods: none were valid; labels unchanged
- hit@1 / MRR / nDCG@10: dense .773/.844/.687, bm25 .568/.697/.611, hybrid .727/.833/.717,
  rerank .795/.863/.740, hybrid-rerank .818/.884/.757 (results/summary.md)
- Hybrid alone: mixed (7 better, 7 worse); hit@20 reaches 1.000. Hybrid + rerank is best on
  most metrics, but the gain over rerank is mostly q21 (Golden Record); intervals include
  or touch 0. Extra cost about 3 ms.
- Decision: use hybrid-rerank for Stage 7

## Stage 7 results (2026-12-05)
- Ollama 0.33.3 (Homebrew) + `qwen3:4b-instruct` (2.5 GB). Server is not a login item
- `rag/llm.py` (Ollama, Anthropic, OpenAI), `rag/generate.py` (prompt, citation parsing),
  `python -m rag.cli ask "..." [--show-context]`
- Anthropic and OpenAI adapters are untested against live APIs; packages not installed
- Retrieval: hybrid-rerank, top 5. Prompt not tuned after seeing results
- `scripts/generation_check.py` (results/generation.md): unanswerable abstained 10/10;
  answerable: labelled chunk retrieved 43/44, answered 44/44, cited a labelled chunk
  43/44, invalid citation numbers 0/44; median 12.3 s per question
- One original "unanswerable" question (Gagarin's height) was in fact answerable; the
  check that cleared it truncated long sentences. Replaced with shoe size.
- Manual read of the answers by Claude (not by the user) found faithfulness errors that
  pass the citation checks: Apollo 13 demo says the canisters were improvised (the
  adapter was); q32 mixes in a figure that conflicts with an uncited source; q05 blends
  competing theories
- The 10 unanswerable questions are mostly easy refusals; a small test

## Stage 8 results (2026-12-05)
- README.md (Mermaid diagram, setup, usage, results, lessons, limitations). Diagram not
  rendered locally
- Cleanup: `load_eval_set` moved from cli.py to evaluation/dataset.py; lint fixes;
  requirements.txt tidied; requirements-lock.txt added
- 60 tests pass. A copy without chunks or index reproduced all retrieval quality metrics
  exactly (same venv and cached models: a fresh install was not tested)

## Streamlit UI (2026-12-05, requested by the user)
- `app.py` + `.streamlit/config.toml` (localhost only, usage statistics off)
- Streamlit 1.68.0; added about 330 MB to `.venv`
- Model output and article text are Markdown-escaped before display
- 4 headless tests in `tests/test_app.py` (64 tests in total); also checked in headless
  Chrome with the real models

## Faithfulness check (2026-12-05, requested by the user after Stage 8)
- `rag/faithfulness.py`, `ask --check`, `scripts/faithfulness_eval.py`
  (results/faithfulness.md). Not added to the web page
- Labels (data/eval/faithfulness.jsonl): 65 real sentences (55 supported, 7 unsupported,
  3 borderline) + 20 planted errors. Written by Claude before the judge ran, not reviewed
- Judge prompt written once, not tuned. Judge = qwen3:4b-instruct, median 8.4 s/sentence
- Real unsupported caught: judge 4/7, number rule 0/7. Planted: 20/20 and 5/20.
  Supported wrongly flagged: 6/55 and 0/55
- Judge missed q05.3, q12.2, q41.1; invented a "60-volt" quote on q10.3
- One flag counted as false (q39.1, "controlled" is not in the cited chunk) is arguably
  right; label left as written
- Careful labelling found unsupported sentences the earlier read-through at Stage 7
  missed (q12.2, q26.2, among others)

## Next
1. All planned stages are complete.
2. Ideas: independent/stronger judge (ask before any download or paid API), harder
   questions, chunk-size experiment.

## Resume in a new session
    cd ~/rag-from-scratch && source .venv/bin/activate && pytest
    python -m rag.cli ingest && python -m rag.cli index   # if index/ is missing
    for m in dense bm25 hybrid rerank hybrid-rerank; do python -m rag.cli evaluate --method $m; done
    python -m rag.cli summary
    ollama serve                      # separate terminal, needed for `ask`
    python scripts/generation_check.py
    streamlit run app.py              # optional web page

## Publishing
- Private GitHub repository `rag-from-scratch` created 2026-12-05. Not deployed anywhere.
- The user chose to show the work through the repository rather than host it; screenshots
  added in `docs/`. Making it public awaits the user's confirmation
- MIT license added (code only). Commit history rewritten to use the GitHub noreply address
- Repository deleted by the user and recreated from the rewritten history, so the old
  commits are no longer served
- Made public on 2026-12-05 at the user's request
