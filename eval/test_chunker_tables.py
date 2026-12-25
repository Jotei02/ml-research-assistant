# eval/test_chunker_tables.py  -- no models: python -m pytest eval/test_chunker_tables.py
"""Table-aware chunking: captions travel with their tables, long tables repeat headers."""
from ingestion.chunker import chunk_paper, extract_tables, strip_page_furniture, MAX_CHUNK_CHARS

HEAD = "|Model|MAE|Params|\n|---|---|---|\n"
ROWS = "".join(f"|model-{i}|{i}.5|{i}M|\n" for i in range(3))


def test_caption_before_table_is_attached_and_removed_from_text():
    text = f"Some intro text.\n\nTABLE II: Results on PulseDB.\n\n{HEAD}{ROWS}\nAfter the table."
    rest, tables, dangling = extract_tables(text)
    assert len(tables) == 1 and tables[0].startswith("TABLE II: Results on PulseDB.")
    assert "|model-1|" in tables[0] and "|" not in rest and "TABLE II" not in rest
    assert "Some intro text." in rest and "After the table." in rest and dangling == ""


def test_caption_after_table_is_attached():
    _, tables, _ = extract_tables(f"{HEAD}{ROWS}\nTable 3: Ablation.\n")
    assert tables[0].startswith("Table 3: Ablation.")


def test_dangling_caption_carries_to_next_section():
    _, tables, dangling = extract_tables("Text.\n\nTABLE I: Summary of subsets")
    assert tables == [] and dangling == "TABLE I: Summary of subsets"
    _, tables, _ = extract_tables(f"{HEAD}{ROWS}", carry_caption=dangling)
    assert tables[0].startswith("TABLE I: Summary of subsets")


def test_long_table_is_split_with_caption_and_header_in_every_part():
    rows = "".join(f"|model-{i}|{i}.5|{'x' * 60}|\n" for i in range(80))
    _, tables, _ = extract_tables(f"TABLE IV: Big.\n\n{HEAD}{rows}")
    assert len(tables) > 1
    for t in tables:
        assert t.startswith("TABLE IV: Big.") and "|Model|MAE|Params|" in t and "|---|" in t
        assert len(t) <= MAX_CHUNK_CHARS + 200
    body = "".join(tables)
    assert all(f"|model-{i}|" in body for i in range(80))      # no row lost


def test_page_furniture_removed_but_tables_kept():
    page = "PREPRINT\n\n4\n\nReal sentence one.\n|a|b|\n"
    text = strip_page_furniture(page * 3)
    assert "PREPRINT" not in text and "\n4\n" not in text
    assert text.count("Real sentence one.") == 3 and text.count("|a|b|") == 3


def test_chunk_paper_emits_labelled_table_chunks():
    md = ("## 2. Methods\n\n" + "Method text. " * 60 + "\n\nTABLE II: Results.\n\n" + HEAD + ROWS
          + "\n" + "More text. " * 60 + "\n")
    chunks = chunk_paper(md, "1234.5678", "T", abstract="")
    tables = [c for c in chunks if c.kind == "table"]
    assert len(tables) == 1 and tables[0].section == "2. Methods > Table II"
    assert tables[0].to_chroma_dict()["kind"] == "table"
    assert all("|model-0|" not in c.text for c in chunks if c.kind == "text")


def test_multiline_ieee_caption_is_taken_whole():
    text = f"Intro.\n\nTABLE III\n\nHEART RATE RESULTS ON MTHS\n\nMAES ARE REPORTED.\n\n{HEAD}{ROWS}"
    rest, tables, _ = extract_tables(text)
    assert tables[0].startswith("TABLE III HEART RATE RESULTS ON MTHS MAES ARE REPORTED.")
    assert "HEART RATE" not in rest and "Intro." in rest


def test_caption_found_past_footnotes():
    notes = "".join(f"> {i}Code available at somewhere\n\n" for i in range(4))
    _, tables, _ = extract_tables(f"TABLE II: Evaluation on CPSC\n\n{notes}{HEAD}{ROWS}")
    assert tables[0].startswith("TABLE II: Evaluation on CPSC")


def test_table_continued_after_page_break_keeps_caption():
    text = f"Table 2: Public datasets.\n\n{HEAD}{ROWS}\n\n12\n\n{HEAD}|model-9|9.5|9M|\n|x|y|z|\n"
    _, tables, _ = extract_tables(text)
    assert len(tables) == 2
    assert tables[1].startswith("Table 2: Public datasets. (continued)")


def test_unrelated_table_far_away_gets_no_borrowed_caption():
    far = "Long discussion. " * 40
    _, tables, _ = extract_tables(f"Table 2: Public datasets.\n\n{HEAD}{ROWS}\n\n{far}\n\n{HEAD}{ROWS}")
    assert not tables[1].startswith("Table 2")


def test_prose_starting_with_table_is_not_a_caption():
    from ingestion.chunker import TABLE_CAPTION_RE
    assert TABLE_CAPTION_RE.match("TABLE III")
    assert TABLE_CAPTION_RE.match("Table 2: Public datasets.")
    assert TABLE_CAPTION_RE.match("**Table 4.** Summary")
    assert not TABLE_CAPTION_RE.match("Table I makes the scope explicit: queries are established.")
    rest, _, dangling = extract_tables("Intro.\n\nTable I makes the scope explicit, see above.")
    assert dangling == "" and "Table I makes the scope explicit" in rest
