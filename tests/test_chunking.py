import pytest

from rag import config
from rag.chunking import chunk_corpus, chunk_document, load_chunks, pack, save_chunks, sentence_spans
from rag.ingest import build_document, load_documents


def make_doc(text: str):
    return build_document({"doc_id": "d", "title": "D", "url": "u", "revision_id": 1, "text": text})


def sentences(text: str) -> list[str]:
    return [text[s:e] for s, e in sentence_spans(text, 0, len(text))]


def numbered(n: int) -> str:
    return " ".join(f"Sentence number {i} has exactly seven words." for i in range(n))


def test_abbreviations_and_initials_do_not_split():
    text = "President John F. Kennedy spoke. The U.S. Senate agreed! Was it 3.5 km? Yes."
    assert sentences(text) == [
        "President John F. Kennedy spoke.", "The U.S. Senate agreed!", "Was it 3.5 km?", "Yes."]


def test_chunks_respect_size_overlap_and_are_exact_slices():
    doc = make_doc(numbered(30))
    chunks = chunk_document(doc, size=30, overlap=10)
    assert all(c.n_words <= 30 for c in chunks)
    assert all(c.text == doc.text[c.start:c.end] for c in chunks)
    assert all(b.start < a.end for a, b in zip(chunks, chunks[1:]))


def test_zero_overlap_repeats_nothing():
    chunks = chunk_document(make_doc(numbered(30)), size=30, overlap=0)
    assert all(b.start > a.end for a, b in zip(chunks, chunks[1:]))


def test_no_word_is_lost():
    doc = make_doc(numbered(25) + " " + "word " * 100)
    covered = set()
    for c in chunk_document(doc, size=20, overlap=8):
        covered.update(range(c.start, c.end))
    assert all(i in covered for i, ch in enumerate(doc.text) if not ch.isspace())


def test_oversized_sentence_is_split():
    chunks = chunk_document(make_doc("word " * 95), size=40, overlap=10)
    assert [c.n_words for c in chunks] == [40, 40, 15]


def test_chunks_never_cross_sections():
    doc = make_doc("Short intro.\n== A ==\nAbout A.\n== B ==\nAbout B.")
    assert [c.section for c in chunk_document(doc, size=100, overlap=20)] == ["Introduction", "A", "B"]


def test_pack_always_moves_forward():
    # A long sentence right after short ones used to be the easy way to loop forever.
    assert pack([5, 5, 10], size=10, overlap=9) == [(0, 2), (2, 3)]


@pytest.mark.parametrize("size,overlap", [(0, 0), (10, 10), (10, -1)])
def test_bad_settings_are_rejected(size, overlap):
    with pytest.raises(ValueError):
        chunk_document(make_doc("Hi."), size=size, overlap=overlap)


def test_save_and_load_round_trip(tmp_path):
    chunks = chunk_document(make_doc(numbered(10)), size=20, overlap=7)
    save_chunks(chunks, tmp_path / "c.jsonl")
    assert load_chunks(tmp_path / "c.jsonl") == chunks


@pytest.mark.skipif(not list(config.RAW_DIR.glob("*.json")), reason="corpus not downloaded")
def test_real_corpus():
    docs = {d.doc_id: d for d in load_documents(config.RAW_DIR)}
    chunks = chunk_corpus(list(docs.values()), config.CHUNK_SIZE, config.CHUNK_OVERLAP)
    assert len(docs) == 32
    assert len({c.chunk_id for c in chunks}) == len(chunks)
    assert all(c.n_words <= config.CHUNK_SIZE for c in chunks)
    assert all(c.text == docs[c.doc_id].text[c.start:c.end] for c in chunks)
