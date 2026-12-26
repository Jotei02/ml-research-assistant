# ingestion/chunker.py

import re
from dataclasses import dataclass


# ─── Data structure ──────────────────────────────────────────────────────────

@dataclass
class Chunk:
    """
    One chunk ready to be embedded and stored in ChromaDB.

    text         : the actual content that gets embedded
    paper_id     : e.g. "2301.07868"
    title        : paper title (for source attribution in answers)
    section      : e.g. "3. Method" or "abstract"
    chunk_index  : position within the paper (0-indexed)
    token_count  : rough token count (chars / 4)
    kind         : "text" | "table" (a table with its caption, see extract_tables)
    """
    text: str
    paper_id: str
    title: str
    section: str
    chunk_index: int
    token_count: int
    kind: str = "text"

    def to_chroma_dict(self) -> dict:
        """Returns the metadata dict for ChromaDB storage."""
        return {
            "paper_id": self.paper_id,
            "title": self.title,
            "section": self.section,
            "chunk_index": self.chunk_index,
            "token_count": self.token_count,
            "kind": self.kind,
        }


# ─── Constants ───────────────────────────────────────────────────────────────

# A chunk should be between 100 and 512 tokens (rough: 1 token ≈ 4 chars)
MIN_CHUNK_TOKENS = 100
MAX_CHUNK_TOKENS = 512

MIN_CHUNK_CHARS = MIN_CHUNK_TOKENS * 4   # 400
MAX_CHUNK_CHARS = MAX_CHUNK_TOKENS * 4   # 2048

# Sections we don't want in RAG — pure noise for Q&A
SKIP_SECTIONS = {
    "references", "bibliography", "acknowledgements", "acknowledgments",
    "appendix", "supplementary", "about the authors", "author contributions",
    "funding", "declaration of competing interest",
}

PICTURE_RE = re.compile(
    r"<!--\s*Start\s*of\s*picture\s*text\s*-->.*?<!--\s*End\s*of\s*picture\s*text\s*-->",
    re.S | re.I,
)


# ─── Helpers ─────────────────────────────────────────────────────────────────

def estimate_tokens(text: str) -> int:
    """Rough token estimate: 1 token ≈ 4 characters."""
    return len(text) // 4


def clean_chunk_text(text: str) -> str:
    """
    Light cleaning on a chunk's text before embedding.
    Don't over-clean — the markdown structure (bold, headers) 
    actually helps the embedding model understand context.
    """

    text = PICTURE_RE.sub("", text)

    # Remove excessive blank lines inside chunk
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Remove markdown image tags — ![...](...) — not useful in text chunks
    text = re.sub(r"!\[.*?\]\(.*?\)", "", text)
    # Remove bare URLs that aren't part of meaningful text
    text = re.sub(r"https?://\S+\s", " ", text)
    return text.strip()


def should_skip_section(section_name: str) -> bool:
    """Returns True for sections that add noise, not signal."""
    normalized = section_name.lower().strip()
    # Strip leading numbers: "6. References" → "references"
    normalized = re.sub(r"^\d+[\.\s]+", "", normalized)
    return any(skip in normalized for skip in SKIP_SECTIONS)


# ─── Tables and page furniture ───────────────────────────────────────────────
# Measured on the 28-paper index (2026-12-23): of 145 table blocks, 34% had no caption
# anywhere near them and 23 chunks ended in a table caption whose rows sat in the next
# chunk, so "which PulseDB subset ..." could not match the chunk holding the numbers.
# Fix: every table becomes its own chunk, carrying its caption; a table too long for one
# chunk is split by rows and every part repeats the caption and header rows.

TABLE_LABEL_RE = re.compile(r"(?:TABLE|Table)\s+([IVXLC\d]+)")
# A caption, not prose that mentions a table: "TABLE III" (IEEE capitals) or "Table 2:" /
# "Table 2." / a bare "Table 2" line. "Table I makes the scope explicit ..." is prose
# (matching it dropped a paragraph of gold evidence, 2026-12-23).
TABLE_CAPTION_RE = re.compile(
    r"^\s*(?:\*\*)?\s*(?:TABLE\s+[IVXLC\d]+\b|Table\s+[IVXLC\d]+\s*(?:[:.]|\*\*|$))")
_TABLE_BLOCK_RE = re.compile(r"(?:^[ \t]*\|.*\|[ \t]*\n?){3,}", re.M)
_SEPARATOR_RE = re.compile(r"^\s*\|?\s*:?-{3,}")


def _header_rows(rows: list[str]) -> list[str]:
    """Rows up to and including the |---| separator; the first row if there is none."""
    for i, r in enumerate(rows[:4]):
        if _SEPARATOR_RE.match(r):
            return rows[:i + 1]
    return rows[:1]


def _split_table(caption: str, table: str) -> list[str]:
    rows = [r for r in table.strip().splitlines() if r.strip()]
    head = _header_rows(rows)
    body = rows[len(head):]
    prefix = (caption + "\n\n" if caption else "") + "\n".join(head)
    if len(prefix) + len(table) <= MAX_CHUNK_CHARS or not body:
        return [(caption + "\n\n" if caption else "") + table.strip()]
    parts, cur = [], []
    for r in body:
        if cur and len(prefix) + sum(len(x) + 1 for x in cur) + len(r) > MAX_CHUNK_CHARS:
            parts.append(cur)
            cur = []
        cur.append(r)
    if cur:
        parts.append(cur)
    return [prefix + "\n" + "\n".join(p) for p in parts]


def extract_tables(text: str, carry_caption: str = "") -> tuple[str, list[str], str]:
    """Pull markdown tables out of a section.

    Returns (text without the tables and their captions, table chunk texts,
    dangling caption). The caption is the last TABLE/Table line within 12 lines before
    the table (plus the lines up to the table, for multi-line IEEE captions), else the
    first such line after it. A caption at the very
    end of the section with no table after it is returned as `dangling`, to be
    attached to the first table of the next section (pymupdf4llm sometimes puts the
    caption before a header/page break)."""
    tables, spans = [], []
    prev_end, last_caption = 0, ""
    for m in _TABLE_BLOCK_RE.finditer(text):
        cap_line, cap_span = "", None
        # Before the table: the last caption line within 12 lines (footnotes can sit in
        # between). IEEE captions span lines ("TABLE III" / "HEART RATE ... RESULTS"), so
        # the caption runs from that line up to the table, if that is short.
        window = text[prev_end:m.start()]
        lines = window.splitlines(keepends=True)
        start_of = len(window) - sum(len(l) for l in lines[-12:])
        pos = start_of
        for line in lines[-12:]:
            if TABLE_CAPTION_RE.match(line):
                tail = window[pos:].strip()
                cap_line = tail if len(tail) <= 400 else line.strip()
                end = prev_end + (len(window) if len(tail) <= 400 else pos + len(line))
                cap_span = (prev_end + pos, end)
            pos += len(line)
        if not cap_line:   # else: the first caption line just after the table
            after = text[m.end():].lstrip("\n").splitlines()[:2]
            for line in after:
                if TABLE_CAPTION_RE.match(line):
                    i = text.find(line, m.end())
                    cap_line, cap_span = line.strip(), (i, i + len(line))
                    break
        if not cap_line and carry_caption and not tables:
            cap_line, carry_caption = carry_caption, ""
        # A table broken by a page comes out as two blocks; only the first has a caption.
        # A captionless block right after a captioned one (little text between) continues it.
        if not cap_line and last_caption and len(text[prev_end:m.start()].strip()) < 300:
            cap_line = last_caption if last_caption.endswith("(continued)") else last_caption + " (continued)"
        cap_line = re.sub(r"\s*\n\s*", " ", cap_line)
        tables.extend(_split_table(cap_line, m.group(0)))
        spans.append((m.start(), m.end()))
        if cap_span:
            spans.append(cap_span)
        prev_end = m.end()
        last_caption = cap_line
    # remove tables and their captions from the running text
    keep, pos = [], 0
    for a, b in sorted(spans):
        if a >= pos:
            keep.append(text[pos:a])
            pos = b
    keep.append(text[pos:])
    rest = "".join(keep)
    lines = rest.rstrip().splitlines()
    dangling = ""
    if lines and TABLE_CAPTION_RE.match(lines[-1]):
        dangling = lines[-1].strip()
        rest = "\n".join(lines[:-1])
    return rest, tables, dangling


def strip_page_furniture(text: str) -> str:
    """Drop standalone page numbers and short running headers/footers (lines of < 40
    chars repeated 3+ times, e.g. "PREPRINT"), but never table rows or headers."""
    lines = text.splitlines()
    counts = {}
    for l in lines:
        k = l.strip()
        if k and len(k) < 40 and not k.startswith(("|", "#")):
            counts[k] = counts.get(k, 0) + 1
    out = []
    for l in lines:
        k = l.strip()
        if re.fullmatch(r"\d{1,3}", k) or (counts.get(k, 0) >= 3 and not re.search(r"[.:]$", k)):
            continue
        out.append(l)
    return "\n".join(out)


# ─── Section splitting ───────────────────────────────────────────────────────

def split_into_sections(markdown_text: str) -> list[tuple[str, str]]:
    """
    Splits markdown text into (section_name, section_text) pairs.

    Splits on markdown headers: # / ## / ###
    The section name is the header text, section content is everything
    until the next header of the same or higher level.

    Returns list of (section_name, content) tuples.
    The first item is always ("abstract", <text before first header>)
    if there's content before the first header.
    """
    # Match markdown headers: # Title, ## Section, ### Subsection
    header_pattern = re.compile(r"^(#{1,3})\s+(.+)$", re.MULTILINE)

    sections = []
    matches = list(header_pattern.finditer(markdown_text))

    # Content before the first header (usually title + abstract)
    if matches:
        preamble = markdown_text[:matches[0].start()].strip()
    else:
        preamble = markdown_text.strip()

    if preamble:
        sections.append(("preamble", preamble))

    # Split on each header
    for i, match in enumerate(matches):
        header_level = len(match.group(1))   # number of # symbols
        header_text = match.group(2).strip()

        # Content: from end of this header to start of next header
        content_start = match.end()
        content_end = matches[i + 1].start() if i + 1 < len(matches) else len(markdown_text)
        content = markdown_text[content_start:content_end].strip()

        sections.append((header_text, content))

    return sections


# ─── Splitting oversized sections ────────────────────────────────────────────

def split_large_section(section_name: str, text: str, keep_short: bool = False) -> list[tuple[str, str]]:
    """
    If a section is too large (e.g. a long Methods section), split it further.

    Strategy:
    1. First try to split on ### sub-headers within the section text
    2. If still too large, split on paragraph boundaries
    3. Last resort: hard split at MAX_CHUNK_CHARS

    keep_short: a paragraph run shorter than MIN_CHUNK_TOKENS is merged into its
    neighbour instead of being dropped. The old behaviour (False) silently lost text,
    e.g. a figure caption between a table and the next paragraph (2026-12-23).

    Returns list of (sub_section_name, text) tuples.
    """
    if estimate_tokens(text) <= MAX_CHUNK_TOKENS:
        return [(section_name, text)]

    results = []

    # --- Try splitting on ### sub-headers first ---
    subheader_pattern = re.compile(r"^#{3,4}\s+(.+)$", re.MULTILINE)
    sub_matches = list(subheader_pattern.finditer(text))

    if sub_matches:
        # Preamble before first sub-header
        preamble = text[:sub_matches[0].start()].strip()
        if preamble and estimate_tokens(preamble) >= MIN_CHUNK_TOKENS:
            results.append((section_name, preamble))

        for i, match in enumerate(sub_matches):
            sub_name = f"{section_name} > {match.group(1).strip()}"
            content_start = match.end()
            content_end = sub_matches[i + 1].start() if i + 1 < len(sub_matches) else len(text)
            content = text[content_start:content_end].strip()

            if not content:
                continue

            # Recursively handle oversized subsections
            sub_chunks = split_large_section(sub_name, content, keep_short)
            results.extend(sub_chunks)

        if results:
            return results

    # --- Split on paragraph boundaries ---
    paragraphs = re.split(r"\n\n+", text)
    current_text = ""
    part_index = 1

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue

        too_big = estimate_tokens(current_text + "\n\n" + para) > MAX_CHUNK_TOKENS
        if too_big and current_text and (estimate_tokens(current_text) >= MIN_CHUNK_TOKENS or not keep_short):
            # Save current chunk if it meets minimum size
            if estimate_tokens(current_text) >= MIN_CHUNK_TOKENS:
                results.append((f"{section_name} (part {part_index})", current_text.strip()))
                part_index += 1
            current_text = para
        else:
            current_text = (current_text + "\n\n" + para).strip() if current_text else para

    # Don't forget the last piece
    if current_text and estimate_tokens(current_text) >= MIN_CHUNK_TOKENS:
        results.append((f"{section_name} (part {part_index})", current_text.strip()))
    elif current_text and keep_short and results:
        name, prev = results[-1]
        results[-1] = (name, prev + "\n\n" + current_text.strip())

    # If we still got nothing (e.g. one giant paragraph), hard split
    if not results:
        for i in range(0, len(text), MAX_CHUNK_CHARS):
            chunk_text = text[i:i + MAX_CHUNK_CHARS].strip()
            if estimate_tokens(chunk_text) >= MIN_CHUNK_TOKENS:
                results.append((f"{section_name} (part {part_index})", chunk_text))
                part_index += 1

    return results


# ─── Main chunker ────────────────────────────────────────────────────────────

def chunk_paper(
    full_text: str,
    paper_id: str,
    title: str,
    abstract: str,
    tables: bool = True,
) -> list[Chunk]:
    """
    Main entry point. Takes the parsed paper's markdown text and returns
    a list of Chunk objects ready to embed and store in ChromaDB.

    Strategy:
    1. Split markdown on section headers (## 1. Introduction etc.)
    2. Skip noise sections (References, Acknowledgements)
    3. Split oversized sections by paragraphs
    4. Drop undersized chunks (too short to be meaningful)
    5. Prepend section name to each chunk text for better embedding context

    Args:
        full_text : markdown text from pymupdf4llm (references already stripped)
        paper_id  : e.g. "2301.07868"
        title     : paper title for metadata
        abstract  : extracted abstract — prepended to preamble chunk
        tables    : chunker v2 = table-aware chunking + page-furniture removal + no
                    silent loss of short paragraphs (False = the Nov-2026 behaviour,
                    kept as the control for the ablation)

    Returns:
        list[Chunk] ordered by position in paper
    """
    chunks: list[Chunk] = []
    chunk_index = 0
    full_text = PICTURE_RE.sub("", full_text)
    if tables:
        full_text = strip_page_furniture(full_text)
    carry = ""   # a table caption left dangling at the end of the previous section

    # Always add abstract as its own chunk — high information density
    # and almost every question about the paper touches it
    if abstract and estimate_tokens(abstract) >= MIN_CHUNK_TOKENS:
        abstract_text = f"Abstract\n\n{abstract}"
        chunks.append(Chunk(
            text=clean_chunk_text(abstract_text),
            paper_id=paper_id,
            title=title,
            section="abstract",
            chunk_index=chunk_index,
            token_count=estimate_tokens(abstract_text),
        ))
        chunk_index += 1

    # Split full text into sections
    sections = split_into_sections(full_text)

    for section_name, section_text in sections:

        # Skip the preamble — it's mostly title/author/abstract
        # which we've already handled above
        if section_name == "preamble":
            continue

        # Skip noise sections
        if should_skip_section(section_name):
            continue

        if not section_text.strip():
            continue

        # Tables become their own chunks, each carrying its caption (see extract_tables)
        table_texts = []
        if tables:
            section_text, table_texts, carry = extract_tables(section_text, carry)
        table_chunks = []
        for t_text in table_texts:
            label = TABLE_LABEL_RE.search(t_text.split("\n", 1)[0])
            table_chunks.append(Chunk(
                text=f"{section_name}\n\n{t_text}", paper_id=paper_id, title=title,
                section=f"{section_name} > {'Table ' + label.group(1) if label else 'table'}",
                chunk_index=-1, token_count=0, kind="table"))

        # Split large sections further
        sub_sections = (split_large_section(section_name, section_text, keep_short=tables)
                        if section_text.strip() else [])

        text_chunks = []
        for sub_name, sub_text in sub_sections:
            sub_text = clean_chunk_text(sub_text)

            # Too short to stand alone. Without tables this was always dropped; with
            # tables pulled out, a section can shrink to a short note that belongs to its
            # table (e.g. "wac means wavelet approximation coefficients"), so keep it there.
            if estimate_tokens(sub_text) < MIN_CHUNK_TOKENS:
                if table_chunks and sub_text:
                    table_chunks[-1].text += "\n\n" + sub_text
                continue

            # Prepend section context to the chunk text.
            # This is important: embedding "PTT was calculated as..."
            # vs "3. Methodology\n\nPTT was calculated as..." gives
            # very different vectors. The section context anchors the embedding.
            text_chunks.append(Chunk(
                text=f"{sub_name}\n\n{sub_text}", paper_id=paper_id, title=title,
                section=sub_name, chunk_index=-1, token_count=0))

        for c in table_chunks + text_chunks:
            c.chunk_index = chunk_index
            c.token_count = estimate_tokens(c.text)
            chunks.append(c)
            chunk_index += 1

    return chunks


# ─── Quick test ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import sys
    from pathlib import Path
    import pymupdf4llm
    import pymupdf

    # Re-use parser's helpers
    sys.path.insert(0, str(Path(__file__).parent.parent))
    from ingestion.parser import extract_metadata, strip_references_section, clean_text

    if len(sys.argv) > 1:
        pdf_path = Path(sys.argv[1])
    else:
        papers = list(Path("data/papers").glob("*.pdf"))
        if not papers:
            print("No PDFs in data/papers/. Run fetcher first.")
            sys.exit(1)
        pdf_path = papers[0]

    print(f"Chunking: {pdf_path.name}\n")

    # Get text and metadata
    md_text = pymupdf4llm.to_markdown(str(pdf_path))
    full_text = strip_references_section(md_text)

    doc = pymupdf.open(str(pdf_path))
    title, authors, abstract = extract_metadata(doc)
    doc.close()

    paper_id = pdf_path.stem

    # Chunk it
    chunks = chunk_paper(full_text, paper_id, title, abstract)

    # Print summary
    print(f"{'='*60}")
    print(f"CHUNKING SUMMARY")
    print(f"{'='*60}")
    print(f"Paper   : {title[:70]}")
    print(f"Chunks  : {len(chunks)}")
    print(f"Avg tokens: {sum(c.token_count for c in chunks) // len(chunks)}")
    print(f"Min tokens: {min(c.token_count for c in chunks)}")
    print(f"Max tokens: {max(c.token_count for c in chunks)}")

    print(f"\n{'='*60}")
    print(f"ALL CHUNKS")
    print(f"{'='*60}")
    for chunk in chunks:
        print(f"\n[{chunk.chunk_index}] Section: '{chunk.section}' | {chunk.token_count} tokens")
        print(f"    Preview: {chunk.text[:120].replace(chr(10), ' ')}...")

    print(f"\n{'='*60}")
    print(f"SAMPLE CHUNK (index 2 — usually Introduction)")
    print(f"{'='*60}")
    if len(chunks) > 2:
        print(chunks[2].text)