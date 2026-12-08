# test_pipeline.py
import argparse
import logging
import traceback

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
for _name in ("httpx", "httpcore", "urllib3", "arxiv", "sentence_transformers",
              "chromadb", "filelock", "huggingface_hub"):
    logging.getLogger(_name).setLevel(logging.WARNING)

from agent.agent import ask  # noqa: E402  (import after logging config)

# (query, tools that must be used, tools that must NOT be used, mutates the DB?)
CASES = [
    # Answerable locally: no ArXiv call expected.
    ("difference between PAT and PTT",
     {"search_local_papers"}, {"search_arxiv", "add_paper_to_db"}, False),

    # In-corpus since the 28-paper corpus (BCG transformer / BCG-FM papers): answer locally.
    ("BCG heartbeat detection with deep learning",
     {"search_local_papers"}, {"add_paper_to_db"}, False),

    # Off-topic: local gate blocks it, so the agent must fall back to ArXiv.
    ("EEG seizure detection with deep learning",
     {"search_local_papers", "search_arxiv"}, {"add_paper_to_db"}, False),

    # On-topic locally but doesn't cover "deep learning": must still go to ArXiv.
    ("cuffless blood pressure estimation with deep learning",
     {"search_local_papers", "search_arxiv"}, {"add_paper_to_db"}, False),

    # Find AND add: BCG has a clearly relevant ArXiv paper (score ~7.8).
    ("find a paper on ballistocardiogram heartbeat detection and add it",
     {"search_arxiv", "add_paper_to_db"}, set(), True),

    # Honest negative: nothing relevant on ArXiv, so nothing must be added.
    ("find a paper on PEP estimation and add it",
     {"search_arxiv"}, {"add_paper_to_db"}, True),
]


def run_case(query: str, must: set | None = None, must_not: set | None = None) -> bool:
    print("\n" + "=" * 80)
    print(f"QUERY: {query}")
    print("=" * 80)

    result = ask(query)
    tools = result["tools_used"]

    print("\n" + "-" * 80)
    print("FINAL ANSWER:\n" + result["answer"])
    print(f"\nTOOLS USED: {tools}")
    print(f"SOURCES ({len(result['sources'])}):")
    for s in result["sources"]:
        print(f"  - {s['title'][:70]} | {s['section']}")

    if must is None:
        return True
    used = set(tools)
    ok = must <= used and not (must_not & used)
    print(f"ROUTING: {'OK' if ok else 'MISMATCH'} "
          f"(expected {sorted(must)}, forbidden {sorted(must_not)})")
    return ok


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("query", nargs="?", help="run a single free-form query instead of the suite")
    parser.add_argument("--with-add", action="store_true",
                        help="include the case that ingests a paper into the DB")
    args = parser.parse_args()

    if args.query:
        run_case(args.query)
        return 0

    results = []
    for query, must, must_not, mutates in CASES:
        if mutates and not args.with_add:
            print(f"\n[skipped, modifies the DB, use --with-add] {query}")
            continue
        try:
            ok = run_case(query, must, must_not)
        except Exception:
            traceback.print_exc()
            ok = False
        results.append((query, ok))

    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    for query, ok in results:
        print(f"{'PASS' if ok else 'FAIL'}  {query}")
    return 0 if all(ok for _, ok in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())