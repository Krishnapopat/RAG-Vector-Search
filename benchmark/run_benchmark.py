import argparse
import json
import sys
import textwrap
from pathlib import Path

# Ensure the project root is on sys.path so absolute imports work
# regardless of which directory you run this script from.
sys.path.insert(0, str(Path(__file__).parent.parent))

from data.corpus import CORPUS
from embedding.embedder import LocalEmbedder
from storage.vector_store import FAISSVectorStore
from retrieval.strategy_a import RawVectorRetriever
from retrieval.strategy_b import QueryExpansionRetriever

BENCHMARK_QUERIES = [
    "How does the system handle peak load?",
    "What caching strategy is used?",
    "How is observability implemented?",
]

TOP_K             = 3
CHUNK_PREVIEW_LEN = 120
OUTPUT_MD         = Path(__file__).parent.parent / "retrieval_benchmark.md"
INDEX_PATH        = Path(__file__).parent.parent / "storage" / "faiss_index.bin"
DOCS_PATH         = Path(__file__).parent.parent / "storage" / "documents.json"


def _get_store(force_rebuild: bool = False) -> tuple[LocalEmbedder, FAISSVectorStore]:
    """Load the persisted FAISS index if available, otherwise build and save it."""
    embedder = LocalEmbedder()

    if not force_rebuild and FAISSVectorStore.exists(INDEX_PATH, DOCS_PATH):
        print("📂  Loading existing FAISS index from disk...")
        store = FAISSVectorStore.load(embedder.embedding_dim, INDEX_PATH, DOCS_PATH)
    else:
        action = "Rebuilding" if force_rebuild else "Building"
        print(f"⚙   {action} index — embedding {len(CORPUS)} documents...")
        store = FAISSVectorStore(embedder.embedding_dim, INDEX_PATH, DOCS_PATH)
        store.add(CORPUS, embedder.embed(CORPUS))
        print(f"  ✅  {len(store)} vectors added")
        store.save()

    return embedder, store


def _format_results(results: list[tuple[str, float]]) -> list[dict]:
    return [
        {
            "rank":          i + 1,
            "score":         round(score, 4),
            "chunk_preview": chunk[:CHUNK_PREVIEW_LEN] + ("..." if len(chunk) > CHUNK_PREVIEW_LEN else ""),
        }
        for i, (chunk, score) in enumerate(results)
    ]


def _build_markdown(report: list[dict]) -> str:
    lines = [
        "# Retrieval Strategy Benchmark", "",
        "**Strategy A** — Raw Vector Search: embed the query directly.",
        "**Strategy B** — AI-Enhanced Retrieval: mock GenerativeModel expands the query, then embed.",
        "", "---", "",
    ]
    for entry in report:
        lines += [
            f"## Query: *\"{entry['query']}\"*", "",
            "### Strategy A — Raw Vector Search", "",
            "| Rank | Score | Chunk Preview |", "|------|-------|---------------|",
        ]
        for r in entry["strategy_a"]["results"]:
            lines.append(f"| {r['rank']} | {r['score']} | {r['chunk_preview']} |")
        lines += [
            "", "### Strategy B — Query Expansion + Vector Search", "",
            f"> **Expanded query:** {entry['strategy_b']['expanded_query']}", "",
            "| Rank | Score | Chunk Preview |", "|------|-------|---------------|",
        ]
        for r in entry["strategy_b"]["results"]:
            lines.append(f"| {r['rank']} | {r['score']} | {r['chunk_preview']} |")
        lines += ["", "---", ""]

    lines += ["## JSON Report", "", "```json", json.dumps(report, indent=2), "```"]
    return "\n".join(lines)


def run_benchmark(force_rebuild: bool = False) -> list[dict]:
    embedder, store = _get_store(force_rebuild=force_rebuild)
    retriever_a = RawVectorRetriever(embedder, store)
    retriever_b = QueryExpansionRetriever(embedder, store)
    report = []

    for query in BENCHMARK_QUERIES:
        print(f"\n🔍  Query: \"{query}\"")
        results_a = retriever_a.retrieve(query, top_k=TOP_K)
        expanded, results_b = retriever_b.retrieve(query, top_k=TOP_K)
        print(f"  [A] score={results_a[0][1]:.4f}  → {textwrap.shorten(results_a[0][0], 80)}")
        print(f"  [B] score={results_b[0][1]:.4f}  → {textwrap.shorten(results_b[0][0], 80)}")
        report.append({
            "query": query,
            "strategy_a": {"method": "Raw Vector Search", "results": _format_results(results_a)},
            "strategy_b": {"method": "Query Expansion + Vector Search", "expanded_query": expanded, "results": _format_results(results_b)},
        })

    OUTPUT_MD.write_text(_build_markdown(report), encoding="utf-8")
    print(f"\n📄  Benchmark report → {OUTPUT_MD}")
    print("\n=== FULL JSON REPORT ===\n")
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="RAG benchmark runner")
    parser.add_argument("--rebuild", action="store_true", help="Force re-embedding even if index exists.")
    args = parser.parse_args()
    run_benchmark(force_rebuild=args.rebuild)
