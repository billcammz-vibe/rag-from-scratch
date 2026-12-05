"""Turn text into vectors, and compare vectors."""
import numpy as np

from rag import config
from rag.chunking import Chunk


def cosine_similarity(a, b) -> float:
    """Cosine of the angle between two vectors: 1 same direction, 0 unrelated, -1 opposite."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def passage_text(chunk: Chunk) -> str:
    # A chunk that says only "it launched in 1977" is ambiguous on its own. Putting the
    # article and section in front tells the model what "it" is.
    return f"{chunk.title} | {chunk.section}\n{chunk.text}"


class Embedder:
    def __init__(self, model_name: str = config.EMBEDDING_MODEL,
                 revision: str = config.EMBEDDING_REVISION):
        # Imported here because loading PyTorch takes seconds that other commands don't need.
        from sentence_transformers import SentenceTransformer
        from transformers.utils import logging

        logging.disable_progress_bar()  # "Loading weights" bars bury our own output
        self.model_name = model_name
        try:
            # Load from the local cache: faster, works offline, and no network request.
            self.model = SentenceTransformer(model_name, revision=revision, local_files_only=True)
        except OSError:
            print(f"Downloading {model_name} (first run only)...")
            self.model = SentenceTransformer(model_name, revision=revision)

    @property
    def max_tokens(self) -> int:
        return self.model.max_seq_length

    def count_tokens(self, text: str) -> int:
        return len(self.model.tokenizer(text, truncation=False, verbose=False)["input_ids"])

    def embed_passages(self, texts: list[str], progress: bool = False) -> np.ndarray:
        # normalize_embeddings gives every vector length 1, so only direction matters.
        return self.model.encode(texts, normalize_embeddings=True, batch_size=64,
                                 show_progress_bar=progress)

    def embed_query(self, query: str) -> np.ndarray:
        return self.model.encode(config.QUERY_PREFIX + query, normalize_embeddings=True,
                                 show_progress_bar=False)
