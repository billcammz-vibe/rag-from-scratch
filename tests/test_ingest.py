from rag.ingest import build_document

RAW = """Intro sentence about a probe.

== Mission ==
It launched in 1977.

=== Launch ===
The rocket was large.

== See also ==
Another probe

=== Nested list ===
More links

== Legacy ==
It is remembered.

== References ==
"""


def make_doc():
    return build_document({"doc_id": "d", "title": "D", "url": "u", "revision_id": 1, "text": RAW})


def test_sections_have_paths_and_skip_link_lists_with_their_children():
    assert [s.path for s in make_doc().sections] == [
        "Introduction", "Mission", "Mission > Launch", "Legacy"]


def test_section_offsets_point_at_their_own_text():
    doc = make_doc()
    bodies = [doc.text[s.start:s.end] for s in doc.sections]
    assert bodies[1] == "It launched in 1977."
    assert bodies[2] == "The rocket was large."  # non-breaking space normalised
    assert "links" not in doc.text
