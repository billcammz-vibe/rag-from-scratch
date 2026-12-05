"""Generation logic, tested with fake models. No network and no paid calls."""
from types import SimpleNamespace

import pytest

from rag import llm
from rag.generate import NO_ANSWER, SYSTEM_PROMPT, RagAnswerer, build_prompt, parse_answer
from rag.retrieval import SearchResult
from test_store import chunk

SOURCES = [SearchResult(1, 1.0, chunk(0, "The mirror is 6.5 m.")),
           SearchResult(2, 0.5, chunk(1, "It launched in 2021."))]


def test_prompt_numbers_the_sources_and_ends_with_the_question():
    prompt = build_prompt("How big?", SOURCES)
    assert prompt.index('number="1"') < prompt.index("6.5 m") < prompt.index('number="2"')
    assert prompt.endswith("Question: How big?")
    assert NO_ANSWER in SYSTEM_PROMPT


def test_citations_are_parsed_and_invented_ones_flagged():
    answer = parse_answer("q", "It is 6.5 m [1]. Launched 2021 [1, 2][7].", SOURCES)
    assert answer.cited == [1, 2]
    assert answer.invalid == [7]
    assert "do not exist" in answer.warnings[0]


def test_uncited_answer_is_flagged_but_abstaining_is_not():
    assert "without any valid citation" in parse_answer("q", "It is huge.", SOURCES).warnings[0]
    abstained = parse_answer("q", "I don’t know based on the provided documents.", SOURCES)
    assert abstained.abstained and not abstained.warnings


class Searcher:
    def __init__(self, results):
        self.results = results

    def search(self, query, k):
        return self.results[:k]


class Model:
    calls = 0

    def complete(self, system, user):
        self.calls += 1
        return "<think>hmm [9]</think>It is 6.5 m [1]."


def test_answerer_sends_sources_and_strips_thinking():
    answer = RagAnswerer(Searcher(SOURCES), Model()).ask("How big?")
    assert (answer.text, answer.cited, answer.invalid) == ("It is 6.5 m [1].", [1], [])


def test_no_sources_means_no_model_call():
    model = Model()
    assert RagAnswerer(Searcher([]), model).ask("?").abstained
    assert model.calls == 0


def test_provider_defaults_to_local_even_if_a_paid_key_exists(monkeypatch):
    monkeypatch.setattr(llm, "load_dotenv", lambda *a: None)
    monkeypatch.delenv("LLM_PROVIDER", raising=False)
    monkeypatch.delenv("LLM_MODEL", raising=False)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "not-a-real-key")
    assert isinstance(llm.llm_from_env(), llm.OllamaLLM)


@pytest.mark.parametrize("provider", ["magic", "openai"])
def test_bad_configuration_is_explained(monkeypatch, provider):
    monkeypatch.setattr(llm, "load_dotenv", lambda *a: None)
    monkeypatch.setenv("LLM_PROVIDER", provider)
    monkeypatch.delenv("LLM_MODEL", raising=False)
    with pytest.raises(llm.LLMError):
        llm.llm_from_env()


def test_ollama_not_running_gives_a_helpful_error():
    with pytest.raises(llm.LLMError, match="ollama serve"):
        llm.OllamaLLM("m", url="http://127.0.0.1:9").complete("s", "u")


def test_claude_adapter_reads_text_blocks_and_reports_refusals():
    def fake(stop_reason):
        response = SimpleNamespace(stop_reason=stop_reason, content=[
            SimpleNamespace(type="thinking"), SimpleNamespace(type="text", text="Yes [1].")])
        return SimpleNamespace(beta=SimpleNamespace(messages=SimpleNamespace(create=lambda **k: response)))

    assert llm.AnthropicLLM("claude-opus-5-5", fake("end_turn")).complete("s", "u") == "Yes [1]."
    with pytest.raises(llm.LLMError, match="refusal"):
        llm.AnthropicLLM("claude-opus-5-5", fake("refusal")).complete("s", "u")
