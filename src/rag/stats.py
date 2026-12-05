"""Summaries that help judge whether a chunking setup is sensible."""
from statistics import mean, median

from rag.chunking import Chunk

SMALL_CHUNK_WORDS = 30


def chunk_stats(chunks: list[Chunk]) -> dict:
    words = [c.n_words for c in chunks]
    # Pairs of neighbours in the same section are the only places overlap can happen.
    pairs = [(a, b) for a, b in zip(chunks, chunks[1:])
             if (a.doc_id, a.section) == (b.doc_id, b.section)]
    overlapping = sum(b.start < a.end for a, b in pairs)
    return {
        "documents": len({c.doc_id for c in chunks}),
        "chunks": len(chunks),
        "words_min": min(words),
        "words_median": int(median(words)),
        "words_mean": round(mean(words), 1),
        "words_max": max(words),
        "total_words_stored": sum(words),
        f"chunks_under_{SMALL_CHUNK_WORDS}_words": sum(w < SMALL_CHUNK_WORDS for w in words),
        "neighbours_that_overlap": f"{overlapping}/{len(pairs)}",
    }
