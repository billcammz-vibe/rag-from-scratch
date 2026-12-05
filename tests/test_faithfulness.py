"""Sentence splitting, verdict parsing and the number rule. No real model is used."""
from rag.faithfulness import check_answer, missing_numbers, parse_verdict, split_claims
from rag.generate import NO_ANSWER, parse_answer
from rag.retrieval import SearchResult
from test_store import chunk

CHUNKS = [chunk(0, "The probe weighs 1,200 kg."), chunk(1, "It was launched in 1977.")]
SOURCES = [SearchResult(i + 1, 1.0, c) for i, c in enumerate(CHUNKS)]


class Judge:
    def __init__(self, reply):
        self.reply, self.prompts = reply, []

    def complete(self, system, user):
        self.prompts.append(user)
        return self.reply


def test_claims_keep_their_own_citations():
    claims = split_claims("It weighs 1,200 kg. [1] It left in 1977 [2]. It is far away.", 2)
    assert [c.sources for c in claims] == [[1], [2], [1, 2]]
    assert [c.cited for c in claims] == [True, True, False]
    assert claims[0].sentence.endswith("[1]")
    assert claims[1].context == claims[0].sentence


def test_invalid_and_absent_citations_fall_back_to_all_sources():
    assert split_claims("It is big [9].", 2)[0].sources == [1, 2]


def test_verdict_parsing():
    assert parse_verdict("Matches.\nVERDICT: SUPPORTED").supported is True
    assert parse_verdict("No.\n**VERDICT:** UNSUPPORTED").supported is False
    assert parse_verdict("VERDICT: NOT SUPPORTED").supported is False
    unclear = parse_verdict("I am not sure.")
    assert unclear.supported is None and unclear.flagged


def test_number_rule():
    assert missing_numbers("It weighs 1200 kg [1].", CHUNKS[:1]) == []
    assert missing_numbers("It weighs 1,300 kg [1].", CHUNKS[:1]) == ["1300"]
    assert missing_numbers("It left in 1977 [1].", CHUNKS[:1]) == ["1977"]  # wrong source cited


def test_judge_sees_only_the_cited_source():
    judge = Judge("VERDICT: SUPPORTED")
    results = check_answer(judge, parse_answer("q", "It left in 1977 [2].", SOURCES))
    assert len(results) == 1 and not results[0][1].flagged
    assert "launched in 1977" in judge.prompts[0] and "1,200" not in judge.prompts[0]


def test_nothing_to_check_when_the_answer_abstains():
    assert check_answer(Judge("unused"), parse_answer("q", NO_ANSWER, SOURCES)) == []
