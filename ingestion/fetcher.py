# ingestion/fetcher.py

import re
import requests
from pathlib import Path

# Where PDFs get saved
PAPERS_DIR = Path(__file__).resolve().parents[1] / "data" / "papers"


def looks_like_pdf(p: Path) -> bool:
    """A complete PDF starts with %PDF- and has %%EOF near the end (a cut-off download does not)."""
    try:
        with p.open("rb") as f:
            head = f.read(5)
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 2048))
            tail = f.read()
        return head == b"%PDF-" and b"%%EOF" in tail
    except OSError:
        return False


_ID_RE = re.compile(
    r"(?:arxiv\.org/(?:abs|pdf)/)?"
    r"(?P<id>\d{4}\.\d{4,5}|[a-z\-]+(?:\.[A-Za-z]{2})?/\d{7})"
    r"(?:v\d+)?(?:\.pdf)?\s*$",
    re.IGNORECASE,
)


# def extract_paper_id(arxiv_url: str) -> str:
#     """
#     Extracts the paper ID from an ArXiv URL.
    
#     Handles all common formats:
#     - https://arxiv.org/abs/2301.12345
#     - https://arxiv.org/abs/2301.12345v2   (versioned)
#     - https://arxiv.org/pdf/2301.12345
#     - 2301.12345                            (bare ID)
#     """
#     # Strip version suffix like v2, v3
#     url = arxiv_url.strip().rstrip("/")
    
#     # Try to match arxiv ID pattern: YYMM.NNNNN or YYMM.NNNNNvN
#     match = re.search(r"(\d{4}\.\d{4,5})(v\d+)?", url)
#     if not match:
#         raise ValueError(f"Could not extract ArXiv paper ID from: {arxiv_url}")
    
#     return match.group(1)  # Return ID without version

def extract_paper_id(arxiv_url: str) -> str:
    m = _ID_RE.search(arxiv_url.strip())
    if not m:
        raise ValueError(f"Could not extract ArXiv paper ID from: {arxiv_url}")
    return m.group("id")

def safe_id(paper_id: str) -> str:
    """Filesystem- and Chroma-safe form: astro-ph/0106400 -> astro-ph_0106400"""
    return paper_id.replace("/", "_")

def build_pdf_url(paper_id: str) -> str:
    """Constructs the direct PDF download URL from a paper ID."""
    return f"https://arxiv.org/pdf/{paper_id}"


def download_paper(arxiv_url: str) -> tuple[Path, str]:
    """
    Downloads a paper PDF from ArXiv and saves it locally.
    
    Args:
        arxiv_url: Any ArXiv URL format or bare paper ID
        
    Returns:
        Path to the saved PDF file and Paper ID.
        
    Raises:
        ValueError: If URL format is unrecognized
        requests.HTTPError: If download fails
    """
    paper_id = extract_paper_id(arxiv_url)
    output_path = PAPERS_DIR / f"{safe_id(paper_id)}.pdf"
    
    PAPERS_DIR.mkdir(parents=True, exist_ok=True)
    # Skip download if already exists — idempotent
    if output_path.exists() and looks_like_pdf(output_path):
        print(f"[fetcher] Already downloaded: {paper_id}")
        return output_path, paper_id
    
    pdf_url = build_pdf_url(paper_id)
    print(f"[fetcher] Downloading {paper_id} from {pdf_url}")
    
    headers = {"User-Agent": "Mozilla/5.0 (research tool)"}
    response = requests.get(pdf_url, headers=headers, timeout=30, stream=True)
    response.raise_for_status()  # Raises HTTPError for 4xx/5xx
    
    # Write in chunks — papers can be large
    # Download to .part, validate, then rename atomically: an interrupted download can
    # never be mistaken for a complete paper on the next run.
    part = output_path.with_suffix(".pdf.part")
    with open(part, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    if not looks_like_pdf(part):
        part.unlink(missing_ok=True)
        raise IOError(f"Incomplete or invalid PDF for {paper_id} (no %PDF- header or %%EOF)")
    part.replace(output_path)
    
    file_size_kb = output_path.stat().st_size / 1024
    print(f"[fetcher] Saved: {output_path} ({file_size_kb:.1f} KB)")
    
    return output_path, paper_id


# --- Quick test ---
if __name__ == "__main__":
    test_urls = [
        "https://arxiv.org/abs/2301.07868",      # standard abs URL
        "https://arxiv.org/abs/2301.07868v2",    # versioned URL
        "https://arxiv.org/pdf/2212.09561",      # pdf URL directly
        "https://arxiv.org/html/2212.09561",     # html URL
        "2310.06825",                             # bare paper ID
    ]
    
    for url in test_urls:
        try:
            path, paper_id = download_paper(url)
            print(f"✓ {url} → {path} (ID: {paper_id})\n")
        except Exception as e:
            print(f"✗ {url} → ERROR: {e}\n")