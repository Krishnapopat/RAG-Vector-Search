from unittest.mock import MagicMock
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List

# Mocks vertexai.language_models.TextEmbeddingModel — no GCP credentials needed
TextEmbeddingModel = MagicMock(name="TextEmbeddingModel")


class LocalEmbedder:
    """Wraps sentence-transformers to simulate Vertex AI textembedding-gecko@003.

    Uses all-mpnet-base-v2 which produces 768-dim vectors, matching gecko's output.
    """

    DEFAULT_MODEL = "all-mpnet-base-v2"

    def __init__(self, model_name: str = DEFAULT_MODEL):
        print(f"  Loading model: '{model_name}' (768-dim, mocking gecko@003)")
        self.model = SentenceTransformer(model_name)
        # Mock call — tracks where the real Vertex AI SDK would be used
        self.vertex_mock = TextEmbeddingModel.from_pretrained("textembedding-gecko@003")

    @property
    def embedding_dim(self) -> int:
        return self.model.get_sentence_embedding_dimension()

    def embed(self, texts: List[str]) -> np.ndarray:
        """Return L2-normalised float32 embeddings, shape (len(texts), 768)."""
        return np.array(
            self.model.encode(texts, normalize_embeddings=True, show_progress_bar=True),
            dtype="float32",
        )

    def embed_single(self, text: str) -> np.ndarray:
        """Return a single L2-normalised float32 embedding, shape (768,)."""
        return self.embed([text])[0]
