# PaperRepro: Automated Computational Reproducibility Assessment for Social Science Papers

Linhao Zhang, Tong Xia, Jinghua Piao, Lizhen Cui and Yong Li · February 2026 preprint · [arXiv v1 HTML](https://arxiv.org/html/2603.00058v1)

## Study design

PaperRepro separates preparing and running a reproduction package from scoring the resulting evidence. Agents find the scripts and dependencies, run the analysis, modify copies of scripts to capture outputs, and compare the resulting figures or tables with the paper. Researchers supply the package and target findings. An evaluator agent assigns a four-level score, and the benchmark compares that score with a human-derived reference for each paper and package (§§3–4.1).

## Findings and limits

- PaperRepro matched the reference score on 44.6% of 112 REPRO-Bench packages. The strongest previously reported baseline scored 36.6%. PaperRepro's reported 65.2% executability measures how often it gave a score of 2–4 to packages whose reference scores fell in that range. The measure uses scores as a proxy for execution (§4.1.3, Table 1).
- The authors revised 13 benchmark instances and grouped all 112 by execution difficulty. Score agreement on the revised benchmark was 75.0% for 28 easy packages and 33.3% for 48 hard packages (§5, Tables 4–6).

The authors used two runs per experiment and describe a result selection rule that considers correctness (Appendix A.1). This complicates interpretation as a single-run success rate. The comparisons concern computational reproducibility with supplied artifacts. Full main text and appendices A–B were reviewed. The external code repository and benchmark packages were unverified.

**Tasks and evidence** · Automation · computational reproduction and computational reproducibility assessment · research assistant and evaluator · agreement with human-derived package scores
