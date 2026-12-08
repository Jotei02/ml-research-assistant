# ingestion/__init__.py

from ingestion.fetcher import download_paper, extract_paper_id
from ingestion.parser import parse_paper
from ingestion.chunker import chunk_paper
from ingestion.embedder import embed_and_store, paper_exists
from ingestion.metadata import arxiv_titles

def ingest_paper(url: str) -> dict:
    """Full pipeline: URL → PDF → parse → chunk → embed → store."""

    paper_id = extract_paper_id(url)
    if paper_exists(paper_id):
        return {"paper_id": paper_id, "chunks_added": 0, "title": None, "status": "already_indexed"}
    
    pdf_path, paper_id = download_paper(url)
    parsed = parse_paper(pdf_path)
    parsed.title = arxiv_titles([paper_id]).get(paper_id) or parsed.title
    chunks = chunk_paper(
        full_text=parsed.full_text,
        paper_id=paper_id,
        title=parsed.title,
        abstract=parsed.abstract,
    )
    n_chunks = embed_and_store(chunks, paper_id)
    return {"paper_id": paper_id, "chunks_added": n_chunks, "title": parsed.title, "status": "new"}