"""Write the labelled questions as a readable page, so a person can check them."""
from rag.chunking import Chunk
from rag.evaluation.dataset import Question
from rag.ingest import Document


def review_page(questions: list[Question], relevant: dict[str, set[str]],
                docs: dict[str, Document], chunks: list[Chunk]) -> str:
    lines = [
        "# Eval set review", "",
        "Check each question: is it clear? Is the answer right? Does every quote answer it?",
        "Is a valid answer missing? To change something, edit `questions.jsonl` (this page is",
        "generated from it), then run `python -m rag.cli review` and `python -m rag.cli evaluate`.",
    ]
    for q in questions:
        lines += ["", f"## {q.id} ({q.category}) {q.question}", "",
                  f"Expected answer: **{q.answer}**  ",
                  f"Correct chunks ({len(relevant[q.id])}): {', '.join(sorted(relevant[q.id]))}", ""]
        lines += [f"- {docs[e['doc_id']].title}: “{e['quote']}”" for e in q.evidence]
    return "\n".join(lines) + "\n"
