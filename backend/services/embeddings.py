from typing import List
import os
from loguru import logger

try:
    from sentence_transformers import SentenceTransformer
    import torch
except Exception:
    SentenceTransformer = None
    torch = None


_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def _get_batch_size() -> int:
    try:
        return int(os.getenv("EMBEDDING_BATCH_SIZE", "32"))
    except Exception:
        return 32


class EmbeddingError(Exception):
    pass


class EmbeddingGenerator:
    def __init__(self, model_name: str = _MODEL_NAME):
        if SentenceTransformer is None:
            raise EmbeddingError("sentence-transformers is not installed")
        self.model_name = model_name
        logger.info("Loading embedding model: {}", model_name)
        self.model = SentenceTransformer(model_name)
        self.model.max_seq_length = 512

    def embed_text(self, text: str) -> List[float]:
        if not text:
            return []
        emb = self.model.encode(text, show_progress_bar=False)
        return emb.tolist() if hasattr(emb, "tolist") else list(emb)

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        batch_size = _get_batch_size()
        embeddings = []
        logger.info("Generating embeddings for {} texts (batch_size={})", len(texts), batch_size)
        for i in range(0, len(texts), batch_size):
            batch = texts[i : i + batch_size]
            emb = self.model.encode(batch, show_progress_bar=False)
            # Convert to native python lists
            for v in emb:
                embeddings.append(v.tolist() if hasattr(v, "tolist") else list(v))
        logger.info("Generated {} embeddings", len(embeddings))
        return embeddings


def get_embedding_generator() -> EmbeddingGenerator:
    return EmbeddingGenerator()
