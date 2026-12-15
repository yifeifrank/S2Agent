"""Search Google Scholar or arXiv and save a private receipt for the weekly reader."""
import argparse
import json
import os
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from tempfile import mkdtemp
from xml.etree import ElementTree

import requests
from bs4 import BeautifulSoup


def scholar(args, folder, report):
    checkout = Path(os.environ.get("LITERATURE_BACKEND", "/mnt/e/AI/political_experiment_evidence"))
    sys.path.insert(0, str(checkout))
    from src.effect_search.literature_tools import LiteratureTools

    backend = LiteratureTools(folder=folder / "acquisition", workspace=folder / "articles",
                              credential="", default_backend="scholar", blocked=[],
                              max_publication_year=date.today().year, hku_downloads=False)
    # The shared Boolean-field validator accepts literal phrases, not title punctuation.
    def literal(value):
        phrase = " ".join(re.findall(r"\w+", value))
        if not phrase:
            raise ValueError("Empty search phrase")
        return phrase

    query = dict(backend="scholar", must_include=list(map(literal, args.term)),
                 any_of=list(map(literal, args.any)), must_not_include=[], page=args.page)
    report["query"] = query
    report["results"] = backend.call("searchPapers", query)
    if args.article_id:
        if not any(hit["article_id"] == args.article_id for hit in report["results"]):
            raise ValueError("Assigned Scholar record is absent on this results page")
        report["article"] = backend.call("getArticle", dict(article_id=args.article_id, command=None))


def atom_search(args, fetch, report):
    terms = [f'all:"{v}"' for v in args.term]
    if args.any:
        terms.append("(" + " OR ".join(f'all:"{v}"' for v in args.any) + ")")
    terms.append(f"submittedDate:[{args.since:%Y%m%d}0000 TO {args.until:%Y%m%d}2359]")
    query = " AND ".join(terms)
    report["query"] = query
    start = 0
    while True:
        response = fetch("https://export.arxiv.org/api/query", dict(
            search_query=query, start=start, max_results=100,
            sortBy="submittedDate", sortOrder="descending"))
        root = ElementTree.fromstring(response.content)
        entries = root.findall("{*}entry")
        if any(e.findtext("{*}title", "").strip().lower() == "error" for e in entries):
            raise ValueError("arXiv returned an Atom error entry")
        total = int(root.findtext("{*}totalResults", ""))
        for entry in entries:
            url = entry.findtext("{*}id", "")
            title = " ".join(entry.findtext("{*}title", "").split())
            day = date.fromisoformat(entry.findtext("{*}published", "")[:10])
            if not url or not title or not args.since <= day <= args.until:
                raise ValueError("Unexpected record in date-filtered Atom feed")
            report["results"].append(dict(url=url.replace("http://", "https://", 1),
                                          title=title, submitted=day.isoformat()))
        start += len(entries)
        if start >= total:
            return
        if not entries:
            raise ValueError("Incomplete Atom pagination")


def monthly_listing(month, category, fetch, report):
    base = f"https://arxiv.org/list/{category}/{month:%Y-%m}"
    skip = 0
    while True:
        params = {"show": 250}
        if skip:
            params["skip"] = skip
        soup = BeautifulSoup(fetch(base, params).content, "html.parser")
        paging = soup.select_one(".paging")
        count = re.search(r"Total of\s+([\d,]+)\s+entr", paging.get_text(" ", strip=True) if paging else "")
        if not count:
            raise ValueError("Unrecognized arXiv monthly listing")
        total = int(count[1].replace(",", ""))
        entries = soup.select("dl dt")
        for dt in entries:
            link = dt.select_one('a[title="Abstract"][href^="/abs/"]')
            dd = dt.find_next_sibling("dd")
            title = dd.select_one(".list-title") if dd else None
            if link is None or title is None:
                raise ValueError("Incomplete arXiv listing record")
            report["results"].append(dict(url="https://arxiv.org" + link["href"],
                                          title=title.get_text(" ", strip=True).removeprefix("Title:").strip()))
        skip += len(entries)
        if skip >= total:
            return
        if not entries:
            raise ValueError("Incomplete listing pagination")


def arxiv(args, report):
    last = 0.0
    session = requests.Session()
    session.headers["User-Agent"] = "S2Agent weekly reader (https://github.com/yifeifrank/S2Agent)"

    def fetch(url, params):
        nonlocal last
        time.sleep(max(0, 3.1 - (time.monotonic() - last)))
        last = time.monotonic()
        attempt = dict(url=url, params=params)
        report["requests"].append(attempt)
        response = session.get(url, params=params, timeout=30)
        attempt["http_status"] = response.status_code
        if "Retry-After" in response.headers:
            attempt["retry_after"] = response.headers["Retry-After"]
        response.raise_for_status()
        return response

    if not args.listings_only:
        try:
            report["route"] = "arXiv Atom search"
            atom_search(args, fetch, report)
            return
        except (requests.RequestException, ElementTree.ParseError, ValueError) as exc:
            report["atom_error"] = str(exc)
    # Listings cover category/month slices, not the Atom query. Retain partial Atom hits.
    report["route"] = "arXiv monthly category listings"
    report["coverage"] = "Screen the listed titles and verify each v1 date; the Atom query remains pending."
    if args.listings_only:
        report["coverage"] = "Screen the listed titles and verify each v1 date."
    report["listing_errors"] = []
    month = args.since.replace(day=1)
    while month <= args.until:
        for category in dict.fromkeys(args.category or ["cs.CY", "cs.MA"]):
            try:
                monthly_listing(month, category, fetch, report)
            except (requests.RequestException, ValueError) as exc:
                report["listing_errors"].append(dict(month=str(month)[:7], category=category, error=str(exc)))
                # A provider's retry instruction applies to subsequent requests to that host.
                if isinstance(exc, requests.HTTPError) and exc.response.status_code in (429, 503):
                    raise
        month = (month.replace(day=28) + timedelta(days=4)).replace(day=1)
    if report["listing_errors"]:
        raise ValueError("Incomplete monthly listings")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="source", required=True)
    gs = subs.add_parser("scholar")
    ax = subs.add_parser("arxiv")
    for sub in (gs, ax):
        sub.add_argument("--term", action="append", default=[], help="Required phrase (repeat for AND)")
        sub.add_argument("--any", action="append", default=[], help="Alternative phrase (repeat for OR)")
    gs.add_argument("--page", type=int, default=1)
    gs.add_argument("--article-id", help="Retrieve a selected Scholar record on this page")
    ax.add_argument("--since", type=date.fromisoformat, required=True)
    ax.add_argument("--until", type=date.fromisoformat, required=True)
    ax.add_argument("--category", action="append", help="Listing category (default cs.CY and cs.MA)")
    ax.add_argument("--listings-only", action="store_true")
    args = parser.parse_args()
    if not (args.term or args.any or getattr(args, "listings_only", False)):
        parser.error("Supply a search phrase or select --listings-only")
    if args.source == "scholar" and args.page < 1:
        parser.error("--page must be positive")
    if args.source == "arxiv" and args.until < args.since:
        parser.error("--until precedes --since")
    root = Path(__file__).resolve().parents[1] / ".cache/weekly" / date.today().strftime("%G-W%V")
    root.mkdir(parents=True, exist_ok=True)
    folder = Path(mkdtemp(prefix=args.source + "-", dir=root))
    report = dict(source=args.source, started=datetime.now(timezone.utc).isoformat(),
                  arguments=vars(args), requests=[], results=[])
    try:
        if args.source == "scholar":
            scholar(args, folder, report)
        else:
            arxiv(args, report)
        report["status"] = "fallback" if "atom_error" in report else "ok"
    except (ImportError, OSError, ValueError, RuntimeError) as exc:
        report.update(status="failed", error=str(exc))
    finally:
        # A paper may appear in several categories or with a versioned Atom URL.
        if args.source == "arxiv":
            unique = {}
            for result in report["results"]:
                unique.setdefault(re.sub(r"v\d+$", "", result["url"]), result)
            report["results"] = list(unique.values())
        receipt = folder / "receipt.json"
        receipt.write_text(json.dumps(report, default=str, ensure_ascii=False, indent=2) + "\n")
        print(f"{report.get('status', 'failed')}: {len(report['results'])} records; {receipt}")
    return int(report["status"] == "failed")


if __name__ == "__main__":
    sys.exit(main())
