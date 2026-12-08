# ingestion/parser.py

import re
import json
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import Optional

import pymupdf  # PyMuPDF
import pymupdf4llm



# ─── Data structures ────────────────────────────────────────────────────────

@dataclass
class TableData:
    """A table extracted from the paper."""
    page_num: int
    table_index: int          # which table on that page (0-indexed)
    rows: list[list[str]]     # table as list of rows, each row is list of cell strings
    bbox: tuple               # bounding box on page (x0, y0, x1, y1)
    raw_text: str             # fallback plain text of the table region


@dataclass
class ImageData:
    """An image/figure extracted from the paper."""
    page_num: int
    image_index: int          # which image on that page (0-indexed)
    width: int
    height: int
    image_bytes: bytes        # raw PNG bytes — save to disk or embed later
    bbox: tuple               # bounding box on page
    caption: str = ""         # figure caption if found nearby


@dataclass
class PageData:
    """Everything extracted from a single page."""
    page_num: int             # 1-indexed
    text: str                 # cleaned plain text of the page
    tables: list[TableData] = field(default_factory=list)
    images: list[ImageData] = field(default_factory=list)


@dataclass
class ParsedPaper:
    """
    Complete structured output of parsing one PDF.
    
    Usage:
        parsed = parse_paper("data/papers/2301.12345.pdf")
        print(parsed.title)
        print(parsed.full_text[:500])
        print(f"Found {len(parsed.all_tables)} tables")
        print(f"Found {len(parsed.all_images)} images")
    """
    paper_id: str
    file_path: str
    title: str
    authors: str
    abstract: str
    full_text: str            # entire paper text concatenated, cleaned
    pages: list[PageData]

    @property
    def all_tables(self) -> list[TableData]:
        return [t for p in self.pages for t in p.tables]

    @property
    def all_images(self) -> list[ImageData]:
        return [img for p in self.pages for img in p.images]

    @property
    def num_pages(self) -> int:
        return len(self.pages)

    def to_dict(self, include_image_bytes: bool = False) -> dict:
        """Serialize to dict. Exclude image bytes by default (too large)."""
        d = {
            "paper_id": self.paper_id,
            "file_path": self.file_path,
            "title": self.title,
            "authors": self.authors,
            "abstract": self.abstract,
            "num_pages": self.num_pages,
            "num_tables": len(self.all_tables),
            "num_images": len(self.all_images),
            "full_text_length": len(self.full_text),
        }
        return d


# ─── Text cleaning ───────────────────────────────────────────────────────────

def clean_text(text: str) -> str:
    """
    Cleans raw text extracted from a PDF page.
    
    Handles the most common ML paper artifacts:
    - Hyphenated line breaks (word wrap in two-column layouts)
    - Multiple spaces / weird whitespace from PDF encoding
    - Ligature characters (fi, fl, ff etc.) that PDFs encode oddly
    - Form feed characters between pages
    """
    # Fix hyphenated line breaks: "predic-\ntion" → "prediction"
    text = re.sub(r"-\n(\w)", r"\1", text)

    # Replace form feeds
    text = text.replace("\f", "\n")

    # Normalize unicode ligatures (common in LaTeX PDFs)
    ligatures = {
        "\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl",
        "\ufb03": "ffi", "\ufb04": "ffl", "\u2019": "'",
        "\u201c": '"', "\u201d": '"',
    }
    for lig, replacement in ligatures.items():
        text = text.replace(lig, replacement)

    # Collapse multiple spaces (not newlines — preserve paragraph structure)
    text = re.sub(r" {2,}", " ", text)

    # Collapse 3+ consecutive newlines to 2 (preserve paragraph breaks)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def is_header_or_footer(text: str, page_height: float, bbox: tuple) -> bool:
    """
    Heuristic to detect running headers/footers.
    
    In ML papers these are typically:
    - Conference name at top: "NeurIPS 2023" / "ICML 2024"
    - Page numbers at bottom: "12" or "- 12 -"
    - Author names in header
    
    We check: is this text block in the top 8% or bottom 8% of the page
    AND is it short (under 100 chars)?
    """
    _, y0, _, y1 = bbox
    block_height_pct_top = y0 / page_height
    block_height_pct_bottom = y1 / page_height
    is_short = len(text.strip()) < 100

    in_header_zone = block_height_pct_top < 0.08
    in_footer_zone = block_height_pct_bottom > 0.93

    return is_short and (in_header_zone or in_footer_zone)


def strip_references_section(text: str) -> str:
    """
    Removes the References section from the end of the paper.
    
    We don't want the references in our RAG chunks — they're just citation
    noise. This finds the last occurrence of a "References" header and strips
    everything after it.
    """
    # Match section headers like "References", "REFERENCES", "Bibliography"
    pattern = r"\n\s*(References|REFERENCES|Bibliography|BIBLIOGRAPHY)\s*\n"
    matches = list(re.finditer(pattern, text))

    if matches:
        last_ref_start = matches[-1].start()
        return text[:last_ref_start].strip()

    return text


# ─── Metadata extraction ─────────────────────────────────────────────────────
def extract_metadata(doc: pymupdf.Document) -> tuple[str, str, str]:
    """
    Extracts title, authors, abstract from an arXiv paper PDF.
    
    Strategy:
    1. PDF metadata fields (usually empty for arXiv)
    2. Font-size heuristic on first page — largest font = title
       with arXiv stamp filtered out
    3. Authors from markdown text between title and abstract
    4. Abstract via keyword search
    """
    # --- Try PDF metadata first ---
    meta = doc.metadata
    title = meta.get("title", "").strip()
    authors = meta.get("author", "").strip()

    # Patterns that are NOT the title
    NOISE_PATTERNS = [
        r"^arXiv:\d{4}\.\d+",          # arXiv stamp
        r"^\d{4}\.\d+v\d+",            # bare arXiv ID
        r"^\d+$",                       # page numbers
        r"^(Published|Accepted|Submitted|Preprint)",  # venue stamps
        r"^Under review",
    ]

    def is_noise(text: str) -> bool:
        for pat in NOISE_PATTERNS:
            if re.match(pat, text.strip(), re.IGNORECASE):
                return True
        return False

    # --- Font-size heuristic on first page ---
    first_page = doc[0]
    page_height = first_page.rect.height
    blocks = first_page.get_text("dict")["blocks"]

    # Collect all spans in top 45% of page with their font sizes
    # Group by (font_size, y_rounded) to merge split title spans
    from collections import defaultdict
    size_to_spans = defaultdict(list)

    for block in blocks:
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                y_pos = span["bbox"][1]
                if y_pos / page_height > 0.45:
                    continue
                text = span["text"].strip()
                if not text or is_noise(text):
                    continue
                size = round(span["size"], 1)
                size_to_spans[size].append({
                    "text": text,
                    "y": y_pos,
                    "x": span["bbox"][0],
                })

    if not title and size_to_spans:
        # Largest font size = title
        largest_size = max(size_to_spans.keys())
        title_spans = sorted(size_to_spans[largest_size], key=lambda s: (s["y"], s["x"]))
        
        # Concatenate spans at same font size — reconstructs split titles
        title_parts = [s["text"] for s in title_spans if len(s["text"]) > 3]
        candidate = " ".join(title_parts).strip()
        
        # Sanity check: real titles are between 10 and 200 chars
        if 10 < len(candidate) < 200:
            title = candidate

    # --- Get full first page text for abstract + author extraction ---
    full_first_page = first_page.get_text()

    # --- Abstract: find "Abstract" keyword ---
    abstract = ""
    abstract_match = re.search(
        r"\bAbstract\b[\s\.\-–:]*\n(.+?)(?=\n\s*\n\s*(?:1[\.\s]|Introduction)|$)",
        full_first_page,
        re.DOTALL | re.IGNORECASE,
    )
    if abstract_match:
        abstract = clean_text(abstract_match.group(1))

    # --- Authors: text between title and abstract ---
    # In arXiv papers this zone contains: author names, affiliations, emails
    # We want just the author names line(s), not affiliations
    if not authors and title:
        # Find the title in the text, grab what comes before "Abstract"
        # Authors are usually within first 800 chars after title
        title_search = re.escape(title[:50])  # use first 50 chars to find it
        author_zone_match = re.search(
            title_search + r"(.+?)\bAbstract\b",
            full_first_page,
            re.DOTALL | re.IGNORECASE,
        )
        if author_zone_match:
            zone = author_zone_match.group(1).strip()
            # Take just first 1-2 lines — author names, before affiliations
            lines = [l.strip() for l in zone.split("\n") if l.strip()]
            # Author lines: contain commas and names, not URLs or numbers
            author_lines = []
            for line in lines[:6]:  # look at first 6 lines only
                # Skip affiliation lines (contain numbers, university names, emails)
                if re.search(r"@|university|institute|inc\.|department|\d{5}", line, re.IGNORECASE):
                    break
                if len(line) > 5:
                    author_lines.append(line)
            authors = ", ".join(author_lines) if author_lines else ""
            # Clean superscript artifacts: "Jin1∗" → "Jin"
            authors = re.sub(r"(\w)\d+[∗*†‡§¶#]*", r"\1", authors)  # [∗...]* not +
            authors = re.sub(r"\d+[∗*†‡§¶#]+", "", authors)
            authors = re.sub(r"\s{2,}", " ", authors).strip()

    return title, authors, abstract


# ─── Table extraction ────────────────────────────────────────────────────────

def extract_tables_from_page(page: pymupdf.Page, page_num: int) -> list[TableData]:
    """
    Extracts tables from a page using PyMuPDF's built-in table finder.
    
    PyMuPDF detects tables by looking for grid lines and text alignment.
    Works well for formal tables in ML papers (results tables, ablation tables).
    May miss informal tables with no border lines.
    """
    tables = []

    try:
        tab_finder = page.find_tables()

        for idx, tab in enumerate(tab_finder.tables):
            # Extract as list of rows
            rows = tab.extract()  # list[list[str | None]]

            # Clean None cells and strip whitespace
            cleaned_rows = [
                [cell.strip() if cell else "" for cell in row]
                for row in rows
            ]

            # Get the raw text of the table bounding box as fallback
            bbox = tab.bbox
            rect = pymupdf.Rect(bbox)
            raw_text = page.get_text(clip=rect)

            tables.append(TableData(
                page_num=page_num,
                table_index=idx,
                rows=cleaned_rows,
                bbox=bbox,
                raw_text=raw_text.strip(),
            ))

    except Exception as e:
        print(f"  [parser] Table extraction warning on page {page_num}: {e}")

    return tables


# ─── Image extraction ────────────────────────────────────────────────────────

def find_caption_near_image(page: pymupdf.Page, img_bbox: tuple, page_height: float) -> str:
    """
    Looks for a 'Figure N:' caption near an image bounding box.
    
    Captions are usually just below the figure. We search in a 80px band
    below the image bounding box.
    """
    x0, y0, x1, y1 = img_bbox
    # Search area: same width, 80px below the image
    caption_rect = pymupdf.Rect(x0, y1, x1, min(y1 + 80, page_height))
    caption_text = page.get_text(clip=caption_rect).strip()

    # Check if it actually looks like a caption
    if re.match(r"(Figure|Fig\.?|FIGURE)\s*\d+", caption_text, re.IGNORECASE):
        return caption_text

    return ""


def extract_images_from_page(page: pymupdf.Page, page_num: int, doc: pymupdf.Document) -> list[ImageData]:
    """
    Extracts embedded images (figures, plots, diagrams) from a page.
    
    Filters out:
    - Tiny images (icons, bullets) under 50x50px
    - Images that are very wide but short (likely decorative lines)
    """
    images = []
    page_height = page.rect.height
    image_list = page.get_images(full=True)  # full=True gives us xref numbers

    for idx, img_info in enumerate(image_list):
        xref = img_info[0]
        width = img_info[2]
        height = img_info[3]

        # Filter out tiny/decorative images
        if width < 50 or height < 50:
            continue
        if width > 10 * height:  # very wide, very short = decorative line
            continue

        try:
            # Extract raw image bytes as PNG
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]

            # Get bounding box of image on the page
            img_rects = page.get_image_rects(xref)
            bbox = img_rects[0] if img_rects else (0, 0, width, height)

            # Try to find a caption
            caption = find_caption_near_image(page, bbox, page_height)

            images.append(ImageData(
                page_num=page_num,
                image_index=idx,
                width=width,
                height=height,
                image_bytes=image_bytes,
                bbox=tuple(bbox),
                caption=caption,
            ))

        except Exception as e:
            print(f"  [parser] Image extraction warning page {page_num}, img {idx}: {e}")

    return images


# ─── Main parser ─────────────────────────────────────────────────────────────

def parse_paper(pdf_path: str | Path) -> ParsedPaper:
    """
    Main entry point. Parses a PDF and returns a fully structured ParsedPaper.

    Args:
        pdf_path: Path to a PDF file (local)

    Returns:
        ParsedPaper with text, tables, images, and metadata
        
    Example:
        parsed = parse_paper("data/papers/2301.12345.pdf")
        print(parsed.title)
        print(parsed.full_text[:1000])
        for table in parsed.all_tables:
            print(f"Page {table.page_num}: {len(table.rows)} rows")
    """
    pdf_path = Path(pdf_path)
    paper_id = pdf_path.stem  # filename without extension = paper ID

    print(f"[parser] Parsing: {pdf_path.name}")
    
    # --- Text extraction via pymupdf4llm ---
    # Returns clean markdown preserving sections, headers, tables
    # Handles two-column layout correctly
    md_text = pymupdf4llm.to_markdown(str(pdf_path))
    
    # Strip references section (same as before)
    full_text = strip_references_section(md_text)
    
    # --- Still use PyMuPDF directly for tables + images ---
    doc = pymupdf.open(str(pdf_path))
    title, authors, abstract = extract_metadata(doc)

    # --- Page by page extraction ---
    pages = []
    for page_num_0 in range(doc.page_count):
        page = doc[page_num_0]
        page_num = page_num_0 + 1
        tables = extract_tables_from_page(page, page_num)
        images = extract_images_from_page(page, page_num, doc)
        pages.append(PageData(
            page_num=page_num,
            text="",  # text now lives in full_text as markdown
            tables=tables,
            images=images,
        ))
    
    doc.close()

    result = ParsedPaper(
        paper_id=paper_id,
        file_path=str(pdf_path),
        title=title,
        authors=authors,
        abstract=abstract,
        full_text=full_text,
        pages=pages,
    )

    print(f"[parser] Done — {result.num_pages} pages, "
          f"{len(result.all_tables)} tables, "
          f"{len(result.all_images)} images, "
          f"{len(result.full_text):,} chars")

    return result


def save_images_to_disk(parsed: ParsedPaper, output_dir: str | Path) -> list[Path]:
    """
    Saves all extracted images as PNG files.
    
    Useful later if you want to show figures alongside answers,
    or run a vision model on figures.
    
    Returns list of saved file paths.
    """
    output_dir = Path(output_dir) / parsed.paper_id
    output_dir.mkdir(parents=True, exist_ok=True)
    saved = []

    for img in parsed.all_images:
        filename = f"page{img.page_num:03d}_img{img.image_index:02d}.png"
        path = output_dir / filename
        with open(path, "wb") as f:
            f.write(img.image_bytes)
        saved.append(path)

    if saved:
        print(f"[parser] Saved {len(saved)} images to {output_dir}")

    return saved


# ─── Quick test ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import sys

    # Usage: python -m ingestion.parser data/papers/2301.12345.pdf
    # Or just run with a hardcoded test path
    if len(sys.argv) > 1:
        test_path = sys.argv[1]
    else:
        # Try to find any PDF in data/papers
        papers = list(Path("data/papers").glob("*.pdf"))
        if not papers:
            print("No PDFs found in data/papers/. Run fetcher.py first.")
            sys.exit(1)
        test_path = papers[0]
        print(f"Using: {test_path}\n")

    parsed = parse_paper(test_path)

    print("\n" + "="*60)
    print("METADATA")
    print("="*60)
    print(f"Title:   {parsed.title}")
    print(f"Authors: {parsed.authors}")
    print(f"Abstract (first 300 chars):\n{parsed.abstract[:300]}")

    print("\n" + "="*60)
    print("TEXT SAMPLE (first 500 chars of full text)")
    print("="*60)
    print(parsed.full_text[:500])

    print("\n" + "="*60)
    print("TABLES")
    print("="*60)
    for table in parsed.all_tables[:3]:  # show first 3 tables
        print(f"\nPage {table.page_num}, Table {table.table_index}:")
        for row in table.rows[:4]:  # show first 4 rows
            print("  ", " | ".join(row))
        if len(table.rows) > 4:
            print(f"  ... ({len(table.rows)} rows total)")

    print("\n" + "="*60)
    print("IMAGES")
    print("="*60)
    for img in parsed.all_images[:5]:  # show first 5 images
        print(f"  Page {img.page_num}: {img.width}x{img.height}px"
              + (f" | Caption: {img.caption[:60]}" if img.caption else ""))

    # Optionally save images
    # save_images_to_disk(parsed, "data/figures")