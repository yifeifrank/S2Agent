"""Render the GitHub reading catalog from the maintained bibliography tables."""
import csv
import re
from collections import defaultdict
from itertools import groupby
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
BIB = ROOT / "bibliography"


def rows(filename):
    with (BIB / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def label(value):
    return re.sub(r"([\\|\[\]*_`<>])", r"\\\1", value)


def link(title, url):
    target = quote(url, safe=":/?#=&%+;@,~$!-._")
    return f"[{label(title)}]({target})"


def initial(row):
    first = row["title"][0].upper()
    return first if first in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" else "Other"


def render():
    catalog = sorted(rows("candidates.tsv"), key=lambda r: r["title"].casefold())
    full_texts = {r["canonical_url"]: r["retrieved_full_text"] for r in rows("full-text.tsv")}
    tasks = defaultdict(list)
    for r in rows("task-labels.tsv"):
        task = f'{r["task"]} ({r["division_of_labor"]})'
        if task not in tasks[r["paper_page"]]:
            tasks[r["paper_page"]].append(task)

    featured = [r for r in catalog if r["paper_page"]]
    candidates = [r for r in catalog if not r["paper_page"]]
    lines = [
        "# Paper catalog", "",
        f"The search catalog contains **{len(catalog)} works**. "
        f"Read a research brief for {len(featured)} papers or browse the "
        f"{len(candidates)} candidates awaiting review. Each title links to its source record. "
        "Full-text links identify copies retrieved for this collection.", "",
        "[Research briefs](#research-briefs) · [Candidates](#candidates) · "
        "[BibTeX](bibliography.bib) · [Discovery sources](candidates.tsv) · "
        "[Search coverage](coverage.md)", "",
        "## Research briefs", "",
        "| Paper | Research task and division of labor | Reading |",
        "|---|---|---|",
    ]
    for r in featured:
        page = r["paper_page"]
        if not (ROOT / page).is_file():
            raise FileNotFoundError(page)
        reading = [link("Brief", "../" + page)]
        url = r["canonical_url"]
        if url in full_texts:
            reading.append(link("Full text", full_texts[url]))
        task = label(", ".join(tasks[page])) or "—"
        lines.append(f'| {link(r["title"], url)} | {task} | {" · ".join(reading)} |')

    groups = groupby(sorted(candidates, key=initial), key=initial)
    sections = [(key, list(items)) for key, items in groups]
    lines.extend(["", "## Candidates", "",
                  " · ".join(f"[{key}](#titles-{key.lower()})" for key, _ in sections)])
    for key, items in sections:
        lines.extend(["", f"### Titles {key}", "", "| Paper | Retrieved copy |", "|---|---|"])
        for r in items:
            url = r["canonical_url"]
            access = link("Full text", full_texts[url]) if url in full_texts else "—"
            lines.append(f'| {link(r["title"], url)} | {access} |')
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    (BIB / "README.md").write_text(render(), encoding="utf-8")
