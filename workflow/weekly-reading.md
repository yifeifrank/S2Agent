# Weekly full-paper workflow

Run discovery weekly. Search from the previous successful search with an overlapping window for indexing delays. Keep a durable record of selected identifiers and pending retrievals. Group preprints and journal versions by identifier relationships, then title and authors. Record the version actually read.

1. The main agent runs discovery. Search Web of Science with `scripts/wos.py`, native web search for publisher and working-paper announcements, and arXiv for relevant and recent submissions. Pair agent terms with social-science tasks such as interviewing, behavioral simulation and qualitative coding. Keep the search date, actual queries, pages checked and any source failures in the run ledger under `.cache/weekly/`. Use a 14-day first window, then resume each source from its last successful search with seven days of overlap. Verify dates at the source. WoS results are paginated by relevance and span many years, so check dates explicitly. Screen for a concrete social-science question or research task and enough methodological information to warrant a full read. Compare against earlier issues and pending records, preserving substantive version updates.
2. The main agent delegates acquisition and reading together. Launch one Terra worker per distinct selected paper with `spawn_agent`, model `gpt-6.1-terra`, and `fork_turns: none`. Supply title, authors, identifiers, discovery URLs, WoS search arguments/page if applicable, the absolute repository path and a unique output path under `.cache/weekly/`. Start with the identity even if no full text has been located. Workers may run concurrently.
   - The worker first locates the paper. For a WoS hit it reruns the query with the assigned ID using the adapter below. The adapter calls the shared literature-review implementation's `searchPapers` and `getArticle` in one backend session. Inspect the acquisition receipts, metadata, and actual files produced.
   - For an arXiv or web hit, verify the exact work and retrieve the versioned HTML/PDF or author manuscript. A matching WoS record can also be used. Verify identity and version before substituting a source. Locate linked supplementary material, and record which version each file supports. Save source URLs, access outcomes and local checksums. Use the same fallback routes if WoS retrieval fails.
3. Give the reader this assignment: Read the full main text in order. Inspect relevant figures, tables, notes and supplementary methods. For scanned or image-only evidence, inspect the rendered page. Complete the template. Cite a section, figure, table or printed page for every empirical claim. Record exclusions and denominators. Explain who made each consequential research decision. Mark unresolved details explicitly. Return the record and coverage status to the coordinator.
4. The coordinator independently opens the source at each locator used in the newsletter, checks units and comparison groups, and reconciles discrepancies. A second reader can resolve an ambiguous exhibit. A missing full text remains in the weekly retry queue. A missing supplement is identified by name with the claims it prevents checking.
5. Generate a 45–70 word introduction and a longer paper page from the verified record. Give the longer brief enough space for the research question, design, results, human decisions, and implications. Link the source and the record. Gather these introductions into the weekly issue. Publish each version once and preserve correction history.

## Using the shared acquisition code

The adapter imports the existing implementation from the political_experiment_evidence checkout. Set `LITERATURE_BACKEND` if that checkout is elsewhere. Run the following from S2Agent. The second command takes an ID returned by the first. Each invocation prints its own session directory, which contains the acquisition receipts and article workspace.

```bash
python3 scripts/wos.py --term "generative agents" --any "social simulation" --page 1
python3 scripts/wos.py --term "generative agents" --any "social simulation" --page 1 --article-id "<returned WoS ID>"
```

## Weekly publication

Save verified pages under `papers/` and the issue under `weekly/YYYY-Www.md`. Link the latest issue and paper archive from the README. Update an existing issue when rerunning the same week. Preserve outstanding access failures for retry and report provider failures separately from zero eligible papers. Commit and push the reader-facing changes to the S2Agent repository. If a push fails, retain the local commit for retry.

The scheduled runner needs access to a runtime that can launch Terra workers. A cron trigger can start the coordinator. A shell-only job needs a separate agent integration to delegate the reading.
