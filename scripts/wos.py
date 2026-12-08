"""Search WoS and optionally acquire one verified match using the shared review backend."""
import argparse
from datetime import date
import json
import os
from pathlib import Path
import sys
from tempfile import mkdtemp


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--term", action="append", required=True, help="Required literal phrase; repeat for AND")
    parser.add_argument("--any", action="append", default=[], help="Alternative literal phrase; repeat for OR")
    parser.add_argument("--page", type=int, default=1)
    parser.add_argument("--article-id", help="Acquire this exact WoS ID if present on the returned page")
    args = parser.parse_args()
    checkout = Path(os.environ.get("LITERATURE_BACKEND", "/mnt/e/AI/political_experiment_evidence")).resolve()
    if not (checkout / "src/effect_search/live_wos.py").is_file():
        parser.exit(1, "Set LITERATURE_BACKEND to the political_experiment_evidence checkout.\n")
    sys.path.insert(0, str(checkout))
    from src.effect_search.discover import get_wos_credential
    from src.effect_search.live_wos import LiveWosTools

    credential = get_wos_credential()
    if not credential:
        parser.exit(1, "WoS credential unavailable.\n")
    cache = Path(__file__).resolve().parents[1] / ".cache" / "wos"
    cache.mkdir(parents=True, exist_ok=True)
    session = Path(mkdtemp(dir=cache))
    print(f"Session receipts: {session}", file=sys.stderr)
    backend = LiveWosTools(session / "acquisition", session / "articles", credential, [],
                           max_publication_year=date.today().year, openalex_fallback=True,
                           hku_downloads=False)
    hits = backend.call("searchPapers", {"must_include": args.term, "any_of": args.any,
                                         "must_not_include": [], "page": args.page})
    if args.article_id:
        if not any(hit["article_id"] == args.article_id for hit in hits):
            parser.exit(1, "Assigned identity absent on this page. Try a narrower query or another verified source.\n")
        result = backend.call("getArticle", {"article_id": args.article_id, "command": None})
    else:
        result = hits
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
