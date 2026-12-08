# REPRO-Bench: Can Agentic AI Systems Assess the Reproducibility of Social Science Research?

REPRO-Bench asks agents to examine a social-science paper, run or inspect its analysis package and score how well its major findings reproduce. The benchmark compares the agents’ judgments with scores derived from prior human reports. The best agent improved substantially on the starting system and still disagreed with the reference score on most papers.

Hu et al. · Findings of ACL 2025 · pp. 23616–23626 · [Exact full-text version](https://aclanthology.org/2025.findings-acl.1210.pdf)

## Study design

The 112 tasks provide the original paper, its reproduction materials and a human-annotated list of findings. The agent must submit one of four scores. The reported comparison used GPT-4o dated 2024-05-13 under a $4 API budget per paper (§§2–4). [Source](https://aclanthology.org/2025.findings-acl.1210.pdf)

## Findings

The best adapted baseline, CORE-Agent, matched the report-derived score on 21.4% of tasks. REPRO-Agent added workflow, fallback and failure-mode instructions and reached 36.6%, a gain of 15.2 percentage points. Missing or invalid outputs count against exact agreement (§§4–5). [Source](https://aclanthology.org/2025.findings-acl.1210.pdf)

## Interpretation and coverage

The benchmark selects papers with accessible packages and credible public reports and includes cases chosen because of known data or code problems. The measured outcome is agreement with the human-derived score, including failures to return a valid score (§§3, 5). [Source](https://aclanthology.org/2025.findings-acl.1210.pdf)

**Coverage** · Full 11-page proceedings paper.

**Research tasks, roles and evaluation** · Automation · computational reproduction and evaluation · research assistant and evaluator · published result reproduction
