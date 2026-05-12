import numpy as np
import pytest
from embedding.embedder import LocalEmbedder, TextEmbeddingModel


@pytest.fixture(scope="module")
def embedder() -> LocalEmbedder:
    return LocalEmbedder()


class TestEmbedShape:
    def test_embed_batch_returns_2d_array(self, embedder):
        result = embedder.embed(["Hello world", "Test sentence"])
        assert result.ndim == 2
        assert result.shape[0] == 2

    def test_embed_batch_correct_dim(self, embedder):
        assert embedder.embed(["Hello"]).shape[1] == embedder.embedding_dim

    def test_embed_single_returns_1d(self, embedder):
        assert embedder.embed_single("Hello").ndim == 1

    def test_embed_single_correct_dim(self, embedder):
        assert embedder.embed_single("Test").shape[0] == embedder.embedding_dim

    def test_embed_dtype_is_float32(self, embedder):
        assert embedder.embed(["dtype check"]).dtype == np.float32

    def test_embedding_dim_matches_gecko(self, embedder):
        assert embedder.embedding_dim == 768, f"Expected 768 (gecko@003 dim), got {embedder.embedding_dim}"


class TestEmbedNormalisation:
    def test_single_vector_is_unit_norm(self, embedder):
        norm = float(np.linalg.norm(embedder.embed_single("Normalised vector test")))
        assert abs(norm - 1.0) < 1e-5, f"Expected unit norm, got {norm}"

    def test_batch_vectors_are_unit_norm(self, embedder):
        norms = np.linalg.norm(embedder.embed(["First", "Second", "Third"]), axis=1)
        for i, norm in enumerate(norms):
            assert abs(norm - 1.0) < 1e-5, f"Vector {i} norm={norm}"

    def test_cosine_similarity_identical_texts(self, embedder):
        e1 = embedder.embed_single("The quick brown fox")
        e2 = embedder.embed_single("The quick brown fox")
        assert float(np.dot(e1, e2)) > 0.99


class TestVertexAIMock:
    def test_vertex_mock_from_pretrained_called(self):
        TextEmbeddingModel.from_pretrained.assert_called_with("textembedding-gecko@003")

    def test_vertex_mock_is_mock_object(self):
        from unittest.mock import MagicMock
        assert isinstance(TextEmbeddingModel, MagicMock)
