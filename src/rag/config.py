"""Paths and default settings, kept in one place so experiments change one file."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"
CHUNKS_PATH = ROOT / "data" / "processed" / "chunks.jsonl"

# Measured in words. The embedding model (Stage 2) reads at most 512 tokens, and
# 200 English words is usually well under that, leaving room for the title.
CHUNK_SIZE = 200
CHUNK_OVERLAP = 40

INDEX_DIR = ROOT / "index"
COLLECTION = "chunks"

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
# Pinned so that vectors, and therefore evaluation results, stay reproducible.
EMBEDDING_REVISION = "5c38ec7c405ec4b44b94cc5a9bb96e735b38267a"
# The model's authors recommend this prefix on short search queries, never on passages.
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "

QUESTIONS_PATH = ROOT / "data" / "eval" / "questions.jsonl"
UNANSWERABLE_PATH = ROOT / "data" / "eval" / "unanswerable.jsonl"
FAITHFULNESS_PATH = ROOT / "data" / "eval" / "faithfulness.jsonl"
REVIEW_PATH = ROOT / "data" / "eval" / "review.md"
RESULTS_DIR = ROOT / "results"

RERANKER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
RERANKER_REVISION = "233902d25c440f23af6f7d6e94d2946bac0bee0a"
RERANK_CANDIDATES = 20  # how many chunks dense retrieval hands to the reranker
RERANK_TOP_N = 5        # how many we keep, and later give to the LLM

# Hybrid search. Both values were fixed before measuring, to avoid tuning on the eval set.
HYBRID_POOL = 50  # how many results each searcher contributes to the merge
RRF_K = 60        # the constant from the original reciprocal rank fusion paper

# Stage 7: generation. The provider and model come from .env (see .env.example).
GENERATION_METHOD = "hybrid-rerank"
DEFAULT_PROVIDER = "ollama"  # free and local; paid providers must be chosen explicitly
DEFAULT_MODELS = {"ollama": "qwen3:4b-instruct", "anthropic": "claude-opus-5-5", "openai": None}
OLLAMA_URL = "http://127.0.0.1:11434"
OLLAMA_CONTEXT = 8192  # tokens; Ollama silently drops what does not fit, so we also check
