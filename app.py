"""Optional web page for asking questions: streamlit run app.py

It only displays things. Retrieval, prompting and citation checks live in src/rag, so the
page and the command line cannot drift apart.
"""
import re

import streamlit as st

from rag import config, generate
from rag.llm import LLMError


def plain(text: str) -> str:
    """Escape Markdown, so model output and article text are shown as written.

    Both are untrusted: unescaped, either could make the browser load an image from
    somewhere else, and ordinary dollar signs would be typeset as formulas.
    """
    return re.sub(r"([\\`*_{}\[\]()<>#+\-.!|~$:])", r"\\\1", text)


# Loading the models takes seconds, so keep one copy for all reruns of the page.
@st.cache_resource(show_spinner="Loading models...")
def load_answerer():
    return generate.RagAnswerer()


def show_source(number: int, result, cited: bool) -> None:
    chunk = result.chunk
    label = f"[{number}] {chunk.title} | {chunk.section}" + (" (cited)" if cited else "")
    with st.expander(plain(label), expanded=cited):
        st.markdown(plain(chunk.text))
        st.caption(f"chunk {plain(chunk.chunk_id)} | reranker score {result.score:.2f}")
        st.link_button("Open the Wikipedia article", chunk.url)


st.title("Ask the space articles")
st.caption("Answers come only from 32 Wikipedia articles on space exploration. "
           "A citation shows where to look, not that the sentence is right: check the source.")

with st.form("ask"):
    question = st.text_input("Question", placeholder="Why did the Space Shuttle Challenger break apart?")
    submitted = st.form_submit_button("Ask")

if submitted and question.strip():
    try:
        answerer = load_answerer()
        with st.spinner(f"Searching, then asking {answerer.llm.model}..."):
            answer = answerer.ask(question.strip())
    except (LLMError, FileNotFoundError) as error:
        st.error(plain(str(error)))
        st.stop()

    st.subheader("Answer")
    if answer.abstained:
        st.info(plain(answer.text))
    else:
        st.markdown(plain(answer.text))
    for warning in answer.warnings:
        st.warning(plain(warning))
    st.caption(f"model {plain(answerer.llm.model)} | retrieval {config.GENERATION_METHOD}")

    st.subheader("Sources the model was given")
    for number, result in enumerate(answer.sources, 1):
        show_source(number, result, number in answer.cited)
