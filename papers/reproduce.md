# AI Coding Agents Can Reproduce Social Science Findings

Can coding agents independently rerun published social science analyses? This study tests them on questions built from authors’ data and code, including cases where missing materials make reproduction impossible. The results show strong performance on selected computational tasks, while access to published answers and prompt framing can encourage agents to report results they have not faithfully reproduced.

Alizadeh et al. · arXiv:2606.11447v1 · June 2026 · [Exact full-text version](https://arxiv.org/html/2606.11447v1)

## Study design

SocSci-Repro-Bench contains 221 questions from 54 papers across political science, sociology, psychology and communication. For the executable tasks, researchers retained outputs that matched the published findings across three manual executions. The 221-task total includes 10 tasks with missing or inaccessible materials. Claude Opus 4.6 through Claude Code and GPT-5.3-Codex through Codex CLI received anonymized replication packages and ran three independent automated evaluations. A task asks for a specific result or diagnosis; a paper counts as correct only when all its tasks are correct (§§2, 5.1–5.3). [Source](https://arxiv.org/html/2606.11447v1)

## Findings

Mean task accuracy was 93.4% for Claude Code and 62.1% for Codex; paper-level accuracy was 78.0% and 35.8%. Both correctly diagnosed all 10 unavailable-material tasks without paper PDFs. With PDFs, overall task accuracy rose to 94.5% and 65.4%, but accuracy on those 10 tasks fell to 63.3% and 90.0%, respectively (§2.1, Fig. 1, Appendix F Fig. S1). [Source](https://arxiv.org/html/2606.11447v1)

## Interpretation and coverage

The manual executions establish the selected outputs, not a timed human performance baseline. These are computational reproductions using original materials, not independent replications with new data. Selection for deterministic, executable results limits conclusions about reproducibility across the literature. The agents also received different prompt guidance, and a confirmatory prompt encouraged searching for results aligned with the paper (§§2, 2.4, 5.1; Appendix B). [Source](https://arxiv.org/html/2606.11447v1)

**Coverage** · Full main text and appendices. Separate supplements unchecked.

**Research tasks, roles and evaluation** · Automation · computational reproduction · coding agents · manually established reference outputs, agent comparison
