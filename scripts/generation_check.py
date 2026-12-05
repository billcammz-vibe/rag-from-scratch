"""Run the whole pipeline on answerable and unanswerable questions, and check the answers.

The automatic checks are narrow: did it abstain, are the citation numbers real, and does it
cite a chunk we labelled as holding the answer. None of them proves a sentence is true, so
read the answers in results/generation.md too.

A local model is slow, so answers are saved one by one. Run again to resume.
"""
import argparse
import hashlib
import json
import time

from rag import config
from rag.evaluation.dataset import load_eval_set
from rag.generate import SYSTEM_PROMPT, RagAnswerer

OUT = config.RESULTS_DIR / "generation.json"


def report(rows: list[dict], model: str) -> str:
    answerable = [r for r in rows if r["answerable"]]
    unanswerable = [r for r in rows if not r["answerable"]]
    answered = [r for r in answerable if not r["abstained"]]
    retrieved = [r for r in answerable if r["evidence_retrieved"]]

    def share(part, whole):
        return f"{len(part)} of {len(whole)}"

    abstained = [r for r in unanswerable if r["abstained"]]
    checks = [
        ("Unanswerable: correctly said it does not know", share(abstained, unanswerable)),
        ("Answerable: a labelled chunk was among the sources", share(retrieved, answerable)),
        ("Answerable: gave an answer", share(answered, answerable)),
        ("...of those, refused although a labelled chunk was there",
         share([r for r in retrieved if r["abstained"]], retrieved)),
        ("Answers with at least one real citation", share([r for r in answered if r["cited"]], answered)),
        ("Answers citing a source number that does not exist",
         share([r for r in answered if r["invalid"]], answered)),
        ("Answers citing a labelled chunk", share([r for r in answered if r["cites_evidence"]], answered)),
        ("Median seconds per question", f"{sorted(r['seconds'] for r in rows)[len(rows) // 2]:.1f}"),
    ]
    lines = [f"# Generation check: {model}", "", "| Check | Result |", "|---|---|"]
    lines += [f"| {name} | {value} |" for name, value in checks]
    for title, group in (("Unanswerable questions", unanswerable), ("Answerable questions", answerable)):
        lines += ["", f"## {title}"]
        for r in group:
            lines += ["", f"**{r['id']} {r['question']}**  "]
            if r["answerable"]:
                lines.append(f"Expected: {r['expected']}  ")
            lines.append(f"Answer: {r['answer']}  ")
            lines.append("Cited: " + (", ".join(r["cited"]) or "none"))
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=float, default=1e9, help="stop after this many seconds")
    args = parser.parse_args()

    questions, relevant, _, _ = load_eval_set()
    tasks = [(q.id, q.question, q.answer, relevant[q.id]) for q in questions]
    unanswerable = config.UNANSWERABLE_PATH.read_text(encoding="utf-8").splitlines()
    tasks += [(u["id"], u["question"], None, set()) for u in map(json.loads, unanswerable)]

    answerer = RagAnswerer()
    # A saved answer is only reused if the prompt, model and chunks are unchanged,
    # and so are that question and its labels.
    key = hashlib.sha256(json.dumps([SYSTEM_PROMPT, answerer.llm.model, config.GENERATION_METHOD]).encode()
                         + config.CHUNKS_PATH.read_bytes()).hexdigest()[:12]
    marks = {t[0]: hashlib.sha256(json.dumps([t[1], t[2], sorted(t[3])]).encode()).hexdigest()[:12]
             for t in tasks}
    saved = json.loads(OUT.read_text()) if OUT.exists() else {}
    old = saved.get("rows", []) if saved.get("key") == key else []
    rows = [r for r in old if r.get("mark") == marks.get(r["id"])]
    done = {r["id"] for r in rows}
    started = time.perf_counter()
    for task_id, question, expected, wanted in tasks:
        if task_id in done:
            continue
        if time.perf_counter() - started > args.budget:
            break
        began = time.perf_counter()
        answer = answerer.ask(question)
        ids = [r.chunk.chunk_id for r in answer.sources]
        cited = [ids[n - 1] for n in answer.cited]
        rows.append({
            "id": task_id, "mark": marks[task_id], "question": question,
            "expected": expected, "answerable": expected is not None,
            "answer": answer.text, "abstained": answer.abstained, "sources": ids, "cited": cited,
            "invalid": answer.invalid, "evidence_retrieved": bool(wanted & set(ids)),
            "cites_evidence": bool(wanted & set(cited)), "seconds": time.perf_counter() - began,
        })
        OUT.parent.mkdir(exist_ok=True)
        OUT.write_text(json.dumps({"key": key, "model": answerer.llm.model, "rows": rows},
                                  indent=1, ensure_ascii=False))
    rows.sort(key=lambda r: list(marks).index(r["id"]))
    print(f"{len(rows)} of {len(tasks)} questions answered")
    if len(rows) == len(tasks):
        text = report(rows, answerer.llm.model)
        (config.RESULTS_DIR / "generation.md").write_text(text, encoding="utf-8")
        print(text.split("## ")[0])


if __name__ == "__main__":
    main()
