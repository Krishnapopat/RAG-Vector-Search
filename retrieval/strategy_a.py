from embedding.embedder import LocalEmbedder
from storage.vector_store import FAISSVectorStore
from typing import List, Tuple


class RawVectorRetriever:
    """Strategy A: embed the query directly and search the vector store."""

    def __init__(self, embedder: LocalEmbedder, store: FAISSVectorStore):
        self.embedder = embedder
        self.store = store

    def retrieve(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        return self.store.search(self.embedder.embed_single(query), top_k=top_k)
