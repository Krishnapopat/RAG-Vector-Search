from unittest.mock import MagicMock
from embedding.embedder import LocalEmbedder
from storage.vector_store import FAISSVectorStore
from typing import List, Tuple

# Mocks vertexai.generative_models.GenerativeModel — no GCP credentials needed
GenerativeModel = MagicMock(name="GenerativeModel")

# Deterministic expansions for the 3 benchmark queries
_MOCK_RESPONSES: dict[str, str] = {
    "How does the system handle peak load?": (
        "How does the system manage high traffic and peak concurrent user load, "
        "including auto-scaling policies, rate limiting, circuit breakers, "
        "load balancing strategies, request queuing, and backpressure mechanisms "
        "to prevent service overload and ensure reliability under stress?"
    ),
    "What caching strategy is used?": (
        "What caching strategy and technology is employed, such as Redis or Memcached, "
        "including cache invalidation policies, TTL configurations, write-through or "
        "write-behind approaches, and how the system handles cache misses and "
        "consistency under concurrent writes?"
    ),
    "How is observability implemented?": (
        "How is observability and monitoring implemented across the system, including "
        "metrics collection tools like Prometheus, log aggregation with Loki or "
        "Elasticsearch, distributed tracing with Jaeger or Zipkin, alerting workflows, "
        "SLO tracking, and on-call escalation processes?"
    ),
}


def mock_expand_query(query: str) -> str:
    """Return a semantically richer version of the query (mocks GenerativeModel.generate_content)."""
    return _MOCK_RESPONSES.get(
        query,
        f"Provide a detailed technical explanation covering implementation details, "
        f"trade-offs, and best practices for: {query}",
    )


class QueryExpansionRetriever:
    """Strategy B: expand the query via a mocked GenerativeModel, then embed and search."""

    def __init__(self, embedder: LocalEmbedder, store: FAISSVectorStore):
        self.embedder = embedder
        self.store = store
        self.generative_model = GenerativeModel("gemini-2.5-flash")

    def retrieve(self, query: str, top_k: int = 3) -> Tuple[str, List[Tuple[str, float]]]:
        """Returns (expanded_query, [(doc, score), ...])."""
        expanded = mock_expand_query(query)
        return expanded, self.store.search(self.embedder.embed_single(expanded), top_k=top_k)
