"""How good are the faithfulness checks? Run both on hand-labelled sentences.

data/eval/faithfulness.jsonl holds real sentences from the saved answers ("natural") and
correct sentences with one error put in on purpose ("planted"). A check is useful if it
flags the unsupported ones and leaves the supported ones alone.

The judge is slow, so verdicts are saved one by one. Run again to resume.
"""
import argparse
import hashlib
import json
import time

from rag import config
from rag.chunking import load_chunks
from rag.faithfulness import JUDGE_PROMPT, Claim, judge_claim, judge_prompt, missing_numbers
from rag.llm import llm_from_env

OUT = config.RESULTS_DIR / "faithfulness.json"
CHECKS = {"number rule": ("numbers",), "LLM judge": ("judge",), "either one": ("numbers", "judge")}


def flagged(row: dict, check: str) -> bool:
    return any(row[f"{part}_flag"] for part in CHECKS[check])


def report(rows: list[dict], model: str) -> str:
    real_bad = [r for r in rows if r["set"] == "natural" and r["label"] == "unsupported"]
    groups = {
        "Real unsupported sentences caught": real_bad,
        "Planted errors caught": [r for r in rows if r["set"] == "planted"],
        "Supported sentences wrongly flagged": [r for r in rows if r["label"] == "supported"],
        "Borderline sentences flagged": [r for r in rows if r["label"] == "borderline"],
    }
    lines = [f"# Faithfulness checks (judge: {model})", "",
             "Labels were written by Claude before the judge ran; no person has reviewed them.", "",
             "| | " + " | ".join(CHECKS) + " |", "|---" * (len(CHECKS) + 1) + "|"]
    for name, group in groups.items():
        cells = [f"{sum(flagged(r, c) for r in group)} of {len(group)}" for c in CHECKS]
        lines.append(f"| {name} | " + " | ".join(cells) + " |")
    natural = [r for r in rows if r["set"] == "natural" and r["label"] != "borderline"]
    cells = []
    for check in CHECKS:
        raised = [r for r in natural if flagged(r, check)]
        right = sum(r["label"] == "unsupported" for r in raised)
        cells.append(f"{right} of {len(raised)}")
    lines.append("| Flags on real sentences that were correct | " + " | ".join(cells) + " |")

    kinds: dict[str, list[dict]] = {}
    for r in groups["Planted errors caught"]:
        kinds.setdefault(r["note"].split(",")[0], []).append(r)
    lines += ["", "## Planted errors by kind", "", "| Kind | " + " | ".join(CHECKS) + " |",
              "|---" * (len(CHECKS) + 1) + "|"]
    for kind, group in kinds.items():
        cells = [f"{sum(flagged(r, c) for r in group)} of {len(group)}" for c in CHECKS]
        lines.append(f"| {kind} | " + " | ".join(cells) + " |")

    lines += ["", "## Every disagreement between the label and the judge"]
    for r in rows:
        wrong = r["label"] != "borderline" and r["judge_flag"] != (r["label"] == "unsupported")
        if wrong or r["label"] == "borderline":
            lines += ["", f"**{r['id']}** label {r['label']}, judge "
                          f"{'flagged' if r['judge_flag'] else 'passed'}  ", f"Sentence: {r['sentence']}  "]
            if r["note"]:
                lines.append(f"Label note: {r['note']}  ")
            lines.append(f"Judge said: {' '.join(r['judge_reason'].split())}")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=float, default=1e9, help="stop after this many seconds")
    args = parser.parse_args()

    chunks = {c.chunk_id: c for c in load_chunks(config.CHUNKS_PATH)}
    items = [json.loads(line) for line in config.FAITHFULNESS_PATH.read_text(encoding="utf-8").splitlines()]
    llm = llm_from_env()
    saved = json.loads(OUT.read_text()) if OUT.exists() else {}
    old = {r["mark"]: r for r in saved.get("rows", [])}
    rows, started = [], time.perf_counter()
    for item in items:
        claim = Claim(item["sentence"], item["context"], item["numbers"], True)
        sources = [chunks[i] for i in item["chunk_ids"]]
        # A saved verdict is reused only if the model and everything it was shown are unchanged.
        mark = hashlib.sha256(json.dumps(
            [llm.model, JUDGE_PROMPT, judge_prompt(item["question"], claim, sources)]).encode()).hexdigest()
        if mark in old:
            verdict = old[mark]
        elif time.perf_counter() - started > args.budget:
            continue
        else:
            began = time.perf_counter()
            result = judge_claim(llm, item["question"], claim, sources)
            verdict = {"judge_flag": result.flagged, "judge_unclear": result.supported is None,
                       "judge_reason": result.reason, "seconds": time.perf_counter() - began}
        missing = missing_numbers(item["sentence"], sources)
        kept = ("judge_flag", "judge_unclear", "judge_reason", "seconds")
        rows.append({**item, **{k: verdict[k] for k in kept},
                     "mark": mark, "numbers_flag": bool(missing), "missing_numbers": missing})
        # Keep older verdicts for items not reached yet, so an interrupted run loses nothing.
        old[mark] = rows[-1]
        progress = {"model": llm.model, "rows": list(old.values())}
        OUT.write_text(json.dumps(progress, indent=1, ensure_ascii=False))
    print(f"{len(rows)} of {len(items)} sentences checked")
    if len(rows) == len(items):
        text = report(rows, llm.model)
        OUT.write_text(json.dumps({"model": llm.model, "rows": rows}, indent=1, ensure_ascii=False))
        (config.RESULTS_DIR / "faithfulness.md").write_text(text, encoding="utf-8")
        seconds = sorted(r["seconds"] for r in rows)
        print(text.split("## Every")[0])
        print(f"median seconds per sentence: {seconds[len(seconds) // 2]:.1f}; "
              f"unreadable verdicts: {sum(r['judge_unclear'] for r in rows)}")


if __name__ == "__main__":
    main()
