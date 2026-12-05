"""The vector store: ChromaDB, saved on disk in index/."""
from dataclasses import asdict
from pathlib import Path

import chromadb
from chromadb.config import Settings

from rag import config
from rag.chunking import Chunk
from rag.embeddings import passage_text

BATCH = 1000


def open_client(index_dir: Path = config.INDEX_DIR):
    return chromadb.PersistentClient(path=str(index_dir), settings=Settings(anonymized_telemetry=False))


def build_index(chunks: list[Chunk], embedder, index_dir: Path = config.INDEX_DIR,
                progress: bool = False):
    """Embed every chunk and store it, replacing any earlier index."""
    # Check first: the model would silently ignore whatever does not fit.
    too_long = [c.chunk_id for c in chunks
                if embedder.count_tokens(passage_text(c)) > embedder.max_tokens]
    if too_long:
        raise ValueError(f"{len(too_long)} chunks exceed {embedder.max_tokens} tokens, "
                         f"e.g. {too_long[:3]}. Use a smaller --size.")
    vectors = embedder.embed_passages([passage_text(c) for c in chunks], progress=progress)

    client = open_client(index_dir)
    # Rebuild from scratch so chunks from an older chunking setup cannot linger.
    if config.COLLECTION in [c.name for c in client.list_collections()]:
        client.delete_collection(config.COLLECTION)
    collection = client.create_collection(
        config.COLLECTION,
        configuration={"hnsw": {"space": "cosine"}},  # Chroma's default is squared L2
        metadata={"embedding_model": embedder.model_name},
        embedding_function=None,  # we always supply vectors ourselves
    )
    for i in range(0, len(chunks), BATCH):
        batch = chunks[i : i + BATCH]
        collection.add(
            ids=[c.chunk_id for c in batch],
            embeddings=vectors[i : i + BATCH].tolist(),
            documents=[c.text for c in batch],
            metadatas=[{k: v for k, v in asdict(c).items() if k not in ("chunk_id", "text")}
                       for c in batch],
        )
    return collection


def open_collection(index_dir: Path = config.INDEX_DIR):
    client = open_client(index_dir)
    if config.COLLECTION not in [c.name for c in client.list_collections()]:
        raise FileNotFoundError("No index yet. Run: python -m rag.cli index")
    return client.get_collection(config.COLLECTION, embedding_function=None)
