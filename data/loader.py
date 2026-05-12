import re
import pdfplumber
from pathlib import Path
from typing import List

PDF_PATH = Path(__file__).parent / "corpus.pdf"

# Matches numbered section headings like "1. Microservices & Kubernetes"
_HEADING_RE = re.compile(r"\d{1,2}\.\s+[A-Z][^\n]+")


def load_corpus_from_pdf(pdf_path: Path = PDF_PATH) -> List[str]:
    """Extract body paragraphs from corpus.pdf, one string per section."""
    if not pdf_path.exists():
        raise FileNotFoundError(
            f"Corpus PDF not found at: {pdf_path}\n"
            "Run `uv run python -m data.generate_pdf` to generate it."
        )

    raw_pages: List[str] = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        print(f"  📄  Opened '{pdf_path.name}'  ({len(pdf.pages)} page(s))")
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                raw_pages.append(text)

    full_text = "\n".join(raw_pages)

    # Trim everything before the first section heading (removes title block)
    first = _HEADING_RE.search(full_text)
    if first:
        full_text = full_text[first.start():]

    # Split on headings — split() with no capturing group drops the headings
    bodies = [p for p in _HEADING_RE.split(full_text) if p.strip()]

    # Collapse internal whitespace / newlines into single spaces
    paragraphs = [" ".join(body.split()) for body in bodies if body.strip()]

    print(f"  ✅  Extracted {len(paragraphs)} paragraph(s) from PDF")
    return paragraphs


if __name__ == "__main__":
    for i, para in enumerate(load_corpus_from_pdf(), 1):
        print(f"\n[{i}] {para}")
