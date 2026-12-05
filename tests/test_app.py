"""The web page, run headless with a fake model and fake search."""
import pytest

from rag import config, generate
from rag.llm import LLMError
from rag.retrieval import SearchResult
from test_store import chunk

st = pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest  # noqa: E402

SOURCES = [SearchResult(1, 2.0, chunk(0, "The mirror is 6.5 m.")),
           SearchResult(2, 1.0, chunk(1, "![x](http://example.invalid/leak) costs $5 and $6"))]


def run_page(monkeypatch, reply):
    class FakeLLM:
        model = "fake-model"

        def complete(self, system, user):
            if isinstance(reply, Exception):
                raise reply
            return reply

    class FakeSearcher:
        def search(self, question, k):
            return SOURCES

    real = generate.RagAnswerer
    monkeypatch.setattr(generate, "RagAnswerer", lambda: real(FakeSearcher(), FakeLLM()))
    st.cache_resource.clear()  # otherwise one test's fake would be reused by the next
    page = AppTest.from_file(str(config.ROOT / "app.py"), default_timeout=30).run()
    page.text_input[0].input("How big is the mirror?")
    return page.button[0].click().run()


def test_shows_answer_and_marks_cited_source(monkeypatch):
    page = run_page(monkeypatch, "It is 6.5 m [1].")
    assert not page.exception
    assert any("6\\.5 m" in m.value for m in page.markdown)
    assert [e.label.endswith("\\(cited\\)") for e in page.expander] == [True, False]
    assert not page.warning


def test_warns_about_a_made_up_citation(monkeypatch):
    page = run_page(monkeypatch, "It is 6.5 m [9].")
    assert len(page.warning) == 2  # a source that does not exist, and so no valid citation


def test_markdown_in_documents_is_not_rendered(monkeypatch):
    page = run_page(monkeypatch, "![y](http://example.invalid/a) [1]")
    shown = " ".join(m.value for m in page.markdown)
    assert "![" not in shown and "!\\[" in shown


def test_model_errors_are_shown_not_raised(monkeypatch):
    page = run_page(monkeypatch, LLMError("Ollama is not running"))
    assert not page.exception
    assert "Ollama is not running" in page.error[0].value
