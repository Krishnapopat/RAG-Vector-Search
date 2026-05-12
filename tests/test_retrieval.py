import pytest
from data.corpus import CORPUS
from embedding.embedder import LocalEmbedder
from storage.vector_store import FAISSVectorStore
from retrieval.strategy_a import RawVectorRetriever
from retrieval.strategy_b import QueryExpansionRetriever, mock_expand_query, GenerativeModel

KNOWN_QUERIES = [
    "How does the system handle peak load?",
    "What caching strategy is used?",
    "How is observability implemented?",
]


@pytest.fixture(scope="module")
def pipeline():
    embedder = LocalEmbedder()
    store = FAISSVectorStore(embedding_dim=embedder.embedding_dim)
    store.add(CORPUS, embedder.embed(CORPUS))
    return embedder, store


@pytest.fixture(scope="module")
def retriever_a(pipeline):
    embedder, store = pipeline
    return RawVectorRetriever(embedder, store)


@pytest.fixture(scope="module")
def retriever_b(pipeline):
    embedder, store = pipeline
    return QueryExpansionRetriever(embedder, store)


class TestStrategyA:
    def test_returns_top_3_results(self, retriever_a):
        assert len(retriever_a.retrieve(KNOWN_QUERIES[0], top_k=3)) == 3

    def test_results_are_str_float_tuples(self, retriever_a):
        for doc, score in retriever_a.retrieve(KNOWN_QUERIES[0], top_k=3):
            assert isinstance(doc, str) and isinstance(score, float)

    def test_scores_in_valid_range(self, retriever_a):
        for _, score in retriever_a.retrieve(KNOWN_QUERIES[1], top_k=3):
            assert -1.0 <= score <= 1.0 + 1e-5

    def test_retrieved_docs_from_corpus(self, retriever_a):
        for doc, _ in retriever_a.retrieve(KNOWN_QUERIES[2], top_k=3):
            assert doc in CORPUS

    def test_results_sorted_descending(self, retriever_a):
        scores = [s for _, s in retriever_a.retrieve(KNOWN_QUERIES[0], top_k=3)]
        assert scores == sorted(scores, reverse=True)

    def test_top_k_1_returns_single_result(self, retriever_a):
        assert len(retriever_a.retrieve(KNOWN_QUERIES[0], top_k=1)) == 1

    @pytest.mark.parametrize("query", KNOWN_QUERIES)
    def test_all_benchmark_queries(self, retriever_a, query):
        assert len(retriever_a.retrieve(query, top_k=3)) == 3


class TestStrategyB:
    def test_returns_expanded_query_and_results(self, retriever_b):
        expanded, results = retriever_b.retrieve(KNOWN_QUERIES[0], top_k=3)
        assert isinstance(expanded, str) and len(results) == 3

    def test_expanded_query_longer_than_original(self, retriever_b):
        expanded, _ = retriever_b.retrieve(KNOWN_QUERIES[0], top_k=3)
        assert len(expanded) > len(KNOWN_QUERIES[0])

    def test_scores_in_valid_range(self, retriever_b):
        _, results = retriever_b.retrieve(KNOWN_QUERIES[1], top_k=3)
        for _, score in results:
            assert -1.0 <= score <= 1.0 + 1e-5

    def test_retrieved_docs_from_corpus(self, retriever_b):
        _, results = retriever_b.retrieve(KNOWN_QUERIES[2], top_k=3)
        for doc, _ in results:
            assert doc in CORPUS

    def test_generative_model_mock_called_correctly(self, pipeline):
        from unittest.mock import call
        embedder, store = pipeline
        QueryExpansionRetriever(embedder, store)
        assert call("gemini-2.5-flash") in GenerativeModel.call_args_list

    @pytest.mark.parametrize("query", KNOWN_QUERIES)
    def test_all_benchmark_queries(self, retriever_b, query):
        expanded, results = retriever_b.retrieve(query, top_k=3)
        assert len(results) == 3 and len(expanded) > len(query)


class TestMockExpandQuery:
    def test_known_query_returns_long_expansion(self):
        assert len(mock_expand_query("How does the system handle peak load?")) > 80

    def test_known_query_contains_relevant_terms(self):
        result = mock_expand_query("How does the system handle peak load?")
        assert any(kw in result.lower() for kw in ["load", "scale", "rate limiting", "circuit"])

    def test_unknown_query_fallback_contains_original(self):
        original = "What is the database schema?"
        assert original in mock_expand_query(original)

    def test_expansion_is_deterministic(self):
        q = "What caching strategy is used?"
        assert mock_expand_query(q) == mock_expand_query(q)

    @pytest.mark.parametrize("query", KNOWN_QUERIES)
    def test_all_known_queries_expand(self, query):
        assert len(mock_expand_query(query)) > len(query)
