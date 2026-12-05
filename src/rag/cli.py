"""Command line entry point: python -m rag.cli <command>"""
import argparse
import json
import textwrap
import time

from rag import config
from rag.chunking import chunk_corpus, load_chunks, save_chunks
from rag.ingest import load_documents
from rag.pipeline import METHODS
from rag.stats import chunk_stats

COMPARE_SETTINGS = [(50, 10), (100, 20), (200, 0), (200, 40), (400, 80)]


def ingest(args: argparse.Namespace) -> None:
    docs = load_documents(config.RAW_DIR)
    chunks = chunk_corpus(docs, args.size, args.overlap)
    save_chunks(chunks, config.CHUNKS_PATH)
    print(f"size={args.size} words, overlap={args.overlap} words")
    for name, value in chunk_stats(chunks).items():
        print(f"  {name:28} {value}")
    print(f"saved to {config.CHUNKS_PATH.relative_to(config.ROOT)}")


def sample(args: argparse.Namespace) -> None:
    chunks = [c for c in load_chunks(config.CHUNKS_PATH) if c.doc_id == args.doc]
    if not chunks:
        raise SystemExit(f"No chunks for doc id {args.doc!r}")
    previous = None
    for c in chunks[args.first : args.first + args.count]:
        print(f"\n[{c.chunk_id}] {c.title} | {c.section} | {c.n_words} words | chars {c.start}-{c.end}")
        print(textwrap.fill(c.text.replace("\n", " "), width=90, initial_indent="  ", subsequent_indent="  "))
        if previous and c.start < previous.end:
            shared = previous.text[c.start - previous.start :]
            print(f"  >> repeats {len(shared.split())} words from {previous.chunk_id}: "
                  f"“{textwrap.shorten(shared, 100)}”")
        previous = c


def compare(args: argparse.Namespace) -> None:
    docs = load_documents(config.RAW_DIR)
    print(f"{'size':>5} {'overlap':>8} {'chunks':>7} {'median':>7} {'words stored':>13} {'<30 words':>10}")
    for size, overlap in COMPARE_SETTINGS:
        s = chunk_stats(chunk_corpus(docs, size, overlap))
        print(f"{size:>5} {overlap:>8} {s['chunks']:>7} {s['words_median']:>7} "
              f"{s['total_words_stored']:>13,} {s['chunks_under_30_words']:>10}")


DEMO_PAIRS = [
    ("similar meaning, different words",
     "The rover landed on Mars.", "A robotic vehicle touched down on the red planet."),
    ("unrelated",
     "The rover landed on Mars.", "I need to renew my car insurance."),
    ("same words, opposite meaning",
     "The mission was a success.", "The mission was not a success."),
    ("one character differs",
     "Voyager 1 was launched in 1977.", "Voyager 2 was launched in 1977."),
]


def index(args: argparse.Namespace) -> None:
    from rag.embeddings import Embedder, passage_text
    from rag.store import build_index

    chunks = load_chunks(config.CHUNKS_PATH)
    embedder = Embedder()
    longest = max(embedder.count_tokens(passage_text(c)) for c in chunks)
    print(f"{len(chunks)} chunks; longest is {longest} tokens (model limit {embedder.max_tokens})")
    started = time.perf_counter()
    collection = build_index(chunks, embedder, progress=True)
    print(f"stored {collection.count()} vectors in {config.INDEX_DIR.relative_to(config.ROOT)}/ "
          f"in {time.perf_counter() - started:.1f}s")


def similarity(args: argparse.Namespace) -> None:
    from rag.embeddings import Embedder, cosine_similarity

    if len(args.sentences) not in (0, 2):
        raise SystemExit("Give exactly two sentences, or none to run the demo.")
    pairs = [("your pair", *args.sentences)] if args.sentences else DEMO_PAIRS
    embedder = Embedder()
    for label, first, second in pairs:
        a, b = embedder.embed_passages([first, second])
        print(f"\n{cosine_similarity(a, b):.3f}  ({label})\n   A: {first}\n   B: {second}")


def peek(args: argparse.Namespace) -> None:
    from rag.store import open_collection

    collection = open_collection()
    row = collection.get(ids=[args.chunk_id], include=["embeddings", "documents", "metadatas"])
    if not row["ids"]:
        raise SystemExit(f"No chunk {args.chunk_id!r} in the index")
    vector = row["embeddings"][0]
    print(f"{collection.count()} records; collection settings: {collection.metadata}")
    print(f"id:       {row['ids'][0]}")
    print(f"metadata: {row['metadatas'][0]}")
    print(f"text:     {textwrap.shorten(row['documents'][0], 150)}")
    print(f"vector:   {len(vector)} numbers, first five {[round(float(x), 4) for x in vector[:5]]}, "
          f"length {sum(float(x) ** 2 for x in vector) ** 0.5:.4f}")


def search(args: argparse.Namespace) -> None:
    from rag.pipeline import build_searcher

    retriever = build_searcher(args.method)
    retriever.search("warm up", 1)  # the very first call is slow; keep it out of the timing
    for question in args.questions:
        started = time.perf_counter()
        results = retriever.search(question, args.k)
        elapsed = (time.perf_counter() - started) * 1000
        print(f"\nQ: {question}   (top {args.k} in {elapsed:.0f} ms)")
        for r in results:
            was = f"  (was rank {r.first_stage_rank})" if r.first_stage_rank else ""
            print(f"  {r.rank}. {r.score:.3f}  [{r.chunk.chunk_id}] {r.chunk.title} | {r.chunk.section}{was}")
            text = r.chunk.text.replace("\n", " ")
            if not args.full:
                text = textwrap.shorten(text, args.width)
            print(textwrap.fill(text, width=90, initial_indent="     ", subsequent_indent="     "))


def review(args: argparse.Namespace) -> None:
    from rag.evaluation.dataset import load_eval_set
    from rag.evaluation.review import review_page

    questions, relevant, docs, chunks = load_eval_set()
    config.REVIEW_PATH.write_text(review_page(questions, relevant, docs, chunks), encoding="utf-8")
    print(f"{len(questions)} questions written to {config.REVIEW_PATH.relative_to(config.ROOT)}")


def evaluate(args: argparse.Namespace) -> None:
    from rag.evaluation import runner
    from rag.evaluation.dataset import load_eval_set
    from rag.pipeline import build_searcher
    from rag.retrieval import Retriever

    questions, relevant, _, chunks = load_eval_set()
    retriever = Retriever()
    indexed = set(retriever.collection.get(include=[])["ids"])
    if indexed != {c.chunk_id for c in chunks}:
        raise SystemExit("The index does not match chunks.jsonl. Run: python -m rag.cli index")
    searcher = retriever if args.method == "dense" else build_searcher(args.method, runner.DEPTH)
    # All 20 results are scored (not only the 5 we keep), so @10 metrics stay comparable.
    result = runner.evaluate(
        lambda q: [r.chunk.chunk_id for r in searcher.search(q, runner.DEPTH)], questions, relevant)
    result["config"] = {
        "method": METHODS[args.method], "embedding_model": config.EMBEDDING_MODEL,
        "chunks": len(chunks), "largest_chunk_words": max(c.n_words for c in chunks),
        "results_per_question": runner.DEPTH,
        "questions_sha": runner.file_hash(config.QUESTIONS_PATH),
        "chunks_sha": runner.file_hash(config.CHUNKS_PATH),
    }
    args.name = args.name or ("baseline" if args.method == "dense" else args.method)
    _, md_path = runner.save(args.name, result, config.RESULTS_DIR)
    print(md_path.read_text())
    print(f"saved results/{args.name}.json and results/{args.name}.md")


def diff(args: argparse.Namespace) -> None:
    from rag.evaluation.compare import comparison_report

    runs = [json.loads((config.RESULTS_DIR / f"{n}.json").read_text(encoding="utf-8"))
            for n in (args.before, args.after)]
    report = comparison_report(*runs)
    path = config.RESULTS_DIR / f"{args.before}_vs_{args.after}.md"
    path.write_text(report, encoding="utf-8")
    print(report)
    print(f"saved {path.relative_to(config.ROOT)}")


def summary(args: argparse.Namespace) -> None:
    from rag.evaluation.summary import summary_report

    names = ["baseline" if m == "dense" else m for m in METHODS]
    runs = [json.loads((config.RESULTS_DIR / f"{n}.json").read_text(encoding="utf-8")) for n in names]
    report = summary_report(runs)
    (config.RESULTS_DIR / "summary.md").write_text(report, encoding="utf-8")
    print(report)


def ask(args: argparse.Namespace) -> None:
    from rag.generate import RagAnswerer
    from rag.llm import LLMError

    def wrap(text: str, indent: str = "  ") -> str:
        return textwrap.fill(text, width=92, initial_indent=indent, subsequent_indent=indent)

    try:
        answerer = RagAnswerer()
        print(f"model: {answerer.llm.model} | retrieval: {config.GENERATION_METHOD}")
        for question in args.questions:
            started = time.perf_counter()
            answer = answerer.ask(question)
            print(f"\nQ: {question}   ({time.perf_counter() - started:.1f}s)")
            print("\n".join(wrap(line) for line in answer.text.splitlines() if line.strip()))
            shown = range(1, len(answer.sources) + 1) if args.show_context else answer.cited
            for n in shown:
                c = answer.sources[n - 1].chunk
                print(f"    [{n}] {c.chunk_id}  {c.title} | {c.section}  {c.url}")
                if args.show_context:
                    print(wrap(c.text.replace("\n", " "), "        "))
            for warning in answer.warnings:
                print(f"  WARNING: {warning}")
            if args.check:
                print_faithfulness(answerer.llm, answer, wrap)
    except LLMError as error:
        raise SystemExit(f"error: {error}") from error


def print_faithfulness(llm, answer, wrap) -> None:
    from rag.faithfulness import check_answer

    results = check_answer(llm, answer)
    if not results:
        return
    print("  Faithfulness check (a second opinion from a model; it misses errors and raises false alarms):")
    for claim, verdict in results:
        print(wrap(f"{'LOOK AT' if verdict.flagged else 'passed '}  {claim.sentence}", "    "))
        if verdict.flagged:
            print(wrap(f"judge: {' '.join(verdict.reason.split())}", "             "))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="rag")
    commands = parser.add_subparsers(required=True)

    p = commands.add_parser("ingest", help="load, clean and chunk the articles")
    p.add_argument("--size", type=int, default=config.CHUNK_SIZE)
    p.add_argument("--overlap", type=int, default=config.CHUNK_OVERLAP)
    p.set_defaults(run=ingest)

    p = commands.add_parser("sample", help="print some chunks of one document")
    p.add_argument("--doc", default="voyager-1")
    p.add_argument("--first", type=int, default=0)
    p.add_argument("--count", type=int, default=3)
    p.set_defaults(run=sample)

    p = commands.add_parser("compare", help="chunk statistics for several settings (saves nothing)")
    p.set_defaults(run=compare)

    p = commands.add_parser("index", help="embed all chunks into the vector store")
    p.set_defaults(run=index)

    p = commands.add_parser("similarity", help="cosine similarity of two sentences (or a demo)")
    p.add_argument("sentences", nargs="*")
    p.set_defaults(run=similarity)

    p = commands.add_parser("peek", help="show one stored record")
    p.add_argument("chunk_id", nargs="?", default="voyager-1#0000")
    p.set_defaults(run=peek)

    p = commands.add_parser("search", help="find the chunks closest to a question")
    p.add_argument("questions", nargs="+", metavar="question")
    p.add_argument("-k", type=int, default=5, help="how many results (default 5)")
    p.add_argument("--full", action="store_true", help="print whole chunks")
    p.add_argument("--method", choices=list(METHODS), default="dense")
    p.add_argument("--width", type=int, default=170, help="preview length in characters")
    p.set_defaults(run=search)

    p = commands.add_parser("review", help="write the eval questions as a page to check")
    p.set_defaults(run=review)

    p = commands.add_parser("evaluate", help="score retrieval on the labelled questions")
    p.add_argument("--method", choices=list(METHODS), default="dense")
    p.add_argument("--name", help="file name under results/ (default depends on method)")
    p.set_defaults(run=evaluate)

    p = commands.add_parser("diff", help="compare two saved evaluation runs")
    p.add_argument("before")
    p.add_argument("after")
    p.set_defaults(run=diff)

    p = commands.add_parser("summary", help="one table for all evaluated methods")
    p.set_defaults(run=summary)

    p = commands.add_parser("ask", help="answer questions from the documents, with citations")
    p.add_argument("questions", nargs="+", metavar="question")
    p.add_argument("--show-context", action="store_true", help="print every source the model saw")
    p.add_argument("--check", action="store_true",
                   help="have the model re-check each sentence against its sources (slower)")
    p.set_defaults(run=ask)

    args = parser.parse_args(argv)
    args.run(args)


if __name__ == "__main__":
    main()
