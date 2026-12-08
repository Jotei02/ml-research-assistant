# ingestion/metadata.py
"""Real paper titles from the arXiv API (the PDF title heuristic garbles many)."""

import logging

logger = logging.getLogger(__name__)


def arxiv_titles(paper_ids: list[str]) -> dict[str, str]:
    """{paper_id: title}; missing on any API failure (caller keeps its fallback)."""
    try:
        import arxiv
        res = arxiv.Client().results(arxiv.Search(id_list=list(paper_ids)))
        return {r.get_short_id().rsplit("v", 1)[0]: " ".join(r.title.split()) for r in res}
    except Exception as e:  # noqa: BLE001
        logger.warning("arXiv metadata lookup failed: %s", e)
        return {}
