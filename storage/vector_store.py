import json
import faiss
import numpy as np
from pathlib import Path
from typing import List, Tuple

_DEFAULT_INDEX_PATH = Path(__file__).parent / "faiss_index.bin"
_DEFAULT_DOCS_PATH  = Path(__file__).parent / "documents.json"


class FAISSVectorStore:
    """FAISS IndexFlatIP vector store with save/load persistence.

    Uses inner product on L2-normalised vectors, which equals cosine similarity.
    Persists to storage/faiss_index.bin + storage/documents.json.
    """

    def __init__(
        self,
        embedding_dim: int,
        index_path: Path = _DEFAULT_INDEX_PATH,
        docs_path: Path  = _DEFAULT_DOCS_PATH,
    ):
        self.embedding_dim = embedding_dim
        self.index_path    = Path(index_path)
        self.docs_path     = Path(docs_path)
        self.index         = faiss.IndexFlatIP(embedding_dim)
        self.documents: List[str] = []

    def add(self, texts: List[str], embeddings: np.ndarray) -> None:
        if embeddings.shape[1] != self.embedding_dim:
            raise ValueError(f"Embedding dim mismatch: expected {self.embedding_dim}, got {embeddings.shape[1]}")
        if len(texts) != embeddings.shape[0]:
            raise ValueError(f"texts ({len(texts)}) and embeddings ({embeddings.shape[0]}) must have the same length.")
        self.index.add(embeddings)
        self.documents.extend(texts)

    def save(self) -> None:
        """Write FAISS index and documents to disk."""
        self.index_path.parent.mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, str(self.index_path))
        self.docs_path.write_text(json.dumps(self.documents, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  💾  Saved → {self.index_path}  ({self.index_path.stat().st_size:,} bytes)")
        print(f"  💾  Saved → {self.docs_path}  ({self.docs_path.stat().st_size:,} bytes)")

    @classmethod
    def load(
        cls,
        embedding_dim: int,
        index_path: Path = _DEFAULT_INDEX_PATH,
        docs_path: Path  = _DEFAULT_DOCS_PATH,
    ) -> "FAISSVectorStore":
        """Load a saved index from disk. Raises FileNotFoundError if missing."""
        index_path, docs_path = Path(index_path), Path(docs_path)
        if not index_path.exists():
            raise FileNotFoundError(f"FAISS index not found at: {index_path}\nRun `uv run python pipeline.py` first.")
        if not docs_path.exists():
            raise FileNotFoundError(f"Documents file not found at: {docs_path}\nRun `uv run python pipeline.py` first.")

        store = cls(embedding_dim=embedding_dim, index_path=index_path, docs_path=docs_path)
        store.index     = faiss.read_index(str(index_path))
        store.documents = json.loads(docs_path.read_text(encoding="utf-8"))
        print(f"  📂  Loaded index ← {index_path}  ({store.index.ntotal} vectors)")
        print(f"  📂  Loaded docs  ← {docs_path}  ({len(store.documents)} paragraphs)")
        return store

    @classmethod
    def exists(cls, index_path: Path = _DEFAULT_INDEX_PATH, docs_path: Path = _DEFAULT_DOCS_PATH) -> bool:
        return Path(index_path).exists() and Path(docs_path).exists()

    def search(self, query_embedding: np.ndarray, top_k: int = 3) -> List[Tuple[str, float]]:
        """Return top-k (document, cosine_score) tuples, sorted by score descending."""
        if len(self) == 0:
            return []
        query = query_embedding.reshape(1, -1).astype("float32")
        scores, indices = self.index.search(query, min(top_k, len(self)))
        return [(self.documents[idx], float(score)) for score, idx in zip(scores[0], indices[0]) if idx != -1]

    def __len__(self) -> int:
        return self.index.ntotal

    def __repr__(self) -> str:
        return f"FAISSVectorStore(docs={len(self)}, dim={self.embedding_dim}, index={self.index_path.name})"
