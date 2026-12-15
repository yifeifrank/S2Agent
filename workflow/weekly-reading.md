# Weekly full-paper workflow

At the start of a run, synchronize the checkout with the published main branch using a fast-forward when possible. Preserve any unpublished local commits. Run discovery weekly. Search from the previous successful search with an overlapping window for indexing delays. Keep a durable record of selected identifiers and pending retrievals. Group preprints and journal versions by identifier relationships, then title and authors. Record the version actually read.

1. The main agent runs discovery. Run the Google Scholar and arXiv commands below. Check publisher, conference or working-paper records to verify identities and release dates. Pair agent terms with social-science tasks such as interviewing, behavioral simulation and qualitative coding. Keep the search date, actual queries, pages checked and any source failures in the run ledger under `.cache/weekly/`. Use a 14-day first window, then resume each source from its last successful search with seven days of overlap. Verify dates at the source. Google Scholar ranks by relevance, so check the first public release date separately. Screen for a concrete social-science question or research task and enough methodological information to warrant a full read. Before dispatching readers or retrying a pending retrieval, check the dataset, including paper pages, examples and earlier issues. Match DOI aliases and arXiv IDs across versions, then check title and authors for renamed or published manuscripts. Skip works already represented, including revised preprints and subsequent journal editions. Consolidate pending requests for the same unseen work.
2. The main agent delegates acquisition and reading together. Launch one Terra worker per distinct selected paper with `spawn_agent`, model `gpt-6.1-terra`, and `fork_turns: none`. Supply title, authors, identifiers, discovery URLs, the search receipt and Scholar query/page where applicable, the absolute repository path and a unique output path under `.cache/weekly/`. Start with the identity even if no full text has been located. Workers may run concurrently.
   - For a Google Scholar hit, use the source links in the receipt. The reader can rerun the same query and page with `--article-id` to invoke the shared full-text acquisition code on the selected result.
   - For arXiv, retrieve the versioned HTML or PDF. Verify identity and version before substituting a publisher or author copy. Locate linked supplements, record which edition each supports, and save source URLs, access outcomes and checksums.
3. Give the reader this assignment: Read the full main text in order. Inspect relevant figures, tables, notes and supplementary methods. For scanned or image-only evidence, inspect the rendered page. Complete the template. Cite a section, figure, table or printed page for every empirical claim. Record exclusions and denominators. Explain who made each consequential research decision. Mark unresolved details explicitly. Return the record and coverage status to the coordinator.
4. The coordinator independently opens the source at each locator used in the newsletter, checks units and comparison groups, and reconciles discrepancies. A second reader can resolve an ambiguous exhibit. A missing full text remains in the weekly retry queue. A missing supplement is identified by name with the claims it prevents checking.
5. Write a two-sentence description for the weekly issue and a longer paper page from the verified record. Give the longer brief enough space for the research question, design, results, human decisions, and implications. Link the source and the record. Format each issue entry as shown below. Publish each work once. Recheck membership immediately before creating its paper page. If another run has already added the work, skip it.

## Weekly issue entry

Use the full title as the link to the HTML or PDF of the edition the reader checked. List every author in source order. Link the named journal, conference proceedings, working-paper series (such as NBER or CEPR), or preprint server and give the publication or posting date. If the title opens an arXiv preprint and a conference or journal version is confirmed, identify both. Link the repository’s longer brief separately.

Keep exactly two short sentences visible. The first says what the researchers did, naming the participants, data or comparison when it matters. The second gives the clearest supported finding, or the scope of the demonstration when no outcome was tested. Put the authors’ abstract from the linked edition in a collapsed disclosure. Preserve its wording and check PDF line breaks against the original. If the source supplies no abstract, state that in the disclosure and link to the source.

```markdown
### [Full article title](FULL_TEXT_URL)

First Author, Second Author

[Publication or series · date](SOURCE_RECORD_URL) · [Paper brief](../papers/PAPER.md)

Sentence about what the researchers did. Sentence about what they found or demonstrated.

<details>
<summary>Show abstract</summary>

Authors’ abstract from the linked edition.

</details>
```

## Historical candidates

The [historical bibliography](../bibliography/candidates.tsv) contains discovery records. A candidate can still qualify for its first brief. Check existing paper pages, examples, and issues by work identity before assigning it. During the weekly run, cover new publications first, then advance outstanding historical candidates in a separately labeled retrospective section. Prefer candidates that add an unrepresented task, role, comparator or contrary result. Use the [label guide](../taxonomy.md) for all newly read works.

Look up the work in the [full-text index](../bibliography/full-text.tsv). On the backfill host, the acquisition receipts under `.cache/backfill/` identify local files by checksum. Reuse locally retrieved full text when its identity and version match. Record unsuccessful attempts and the reason for exclusions so later runs can distinguish a temporary access failure from an out-of-scope work. At publication, link the first brief from the candidate index, append its task labels, and preserve earlier paper pages. If another run publishes first, refresh the work identities and integrate only the remaining new contributions before a normal push. In the issue, distinguish the original publication date from the week a brief first appeared.

## Google Scholar and arXiv access

Run both sources separately. Replace the example arXiv dates with the run's search window. For Google Scholar, repeat the query with the next page as needed. The adapter uses the shared literature-review checkout (`LITERATURE_BACKEND` can override its location) and its configured Serper access to Google Scholar. A new private session for each invocation keeps retries independent.

```bash
python3 scripts/weekly_search.py scholar --term "language model" --any "social simulation" --any "qualitative coding" --page 1
python3 scripts/weekly_search.py arxiv --since 2026-12-14 --until 2026-12-15 --term "language model" --any "social science" --any "survey respondents"
python3 scripts/weekly_search.py arxiv --since 2026-12-14 --until 2026-12-15 --listings-only --category cs.CY --category cs.MA
```

Screen the dated Atom keyword results and independently check the category listings for relevant papers using different terminology. Each invocation prints its receipt path under `.cache/weekly/`. The receipt contains the query and results. Check a Scholar result's source date even when the title matches exactly. A currently unindexed title may appear on arXiv first.

If the Atom endpoint fails or rate-limits the query, the adapter switches to official arXiv category listings for every calendar month that intersects the window. The default categories are cs.CY and cs.MA. Repeat `--category` for other fields. The lists contain titles from the **whole month**, so screen relevant entries and verify v1 dates before counting them. Reuse those listings for subsequent queries during a throttle and honor the recorded Retry-After. Record keyword search and category coverage separately. Keep a failed or partial route pending at its previous checkpoint. A provider failure is never evidence of zero eligible papers.

## Weekly publication

Save verified pages under `papers/` and the issue under `weekly/YYYY-Www.md`. Link the latest issue and paper archive from the README. On a same-week rerun, append only newly admitted works. Preserve existing paper pages and newsletter entries. Preserve outstanding access failures for retry and report provider failures separately from zero eligible papers. After updating the bibliography tables, run `python3 scripts/render_catalog.py` from the repository root to refresh the Markdown paper catalog. Commit and push the reader-facing changes to the S2Agent repository. If a push fails, retain the local commit for retry.

The scheduled runner needs access to a runtime that can launch Terra workers. A cron trigger can start the coordinator. A shell-only job needs a separate agent integration to delegate the reading.
