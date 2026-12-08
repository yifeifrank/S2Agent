# How AI Coders Discuss, Disagree, and Reach Consensus

Jeongyeon Kim and John Mitchell · September 2026 preprint · [arXiv v1 PDF](https://arxiv.org/pdf/2609.11109v1)

## Study design

The researchers asked whether a pair of LLM coders could apply existing qualitative labels and whether discussion predicted gains in agreement with human reference labels. They selected five labels in each of four corpora and sampled 500 instances per label, from sources including classroom dialogue and legal cases. The system extracted excerpts it deemed relevant. Two GPT-4o-mini instances coded them independently, discussed discrepancies for up to three rounds, generated rules on reaching agreement and recoded. The researchers selected the corpora and defined the protocol. Existing human labels or expert consensus provided the reference for text–label decisions (§§4.1–4.4).

## Findings and limits

- Cohen’s kappa between the two LLM coders exceeded 0.85 across the reported dataset and label results. Against the human references, F1 ranged from 0.31 to 0.89, with a mean of 0.68 (§4.4).
- Longer discussions and a lower proportion of conflicts resolved during discussion were associated with better subsequent coding. The authors observed these patterns within the pipeline, so the results leave open whether deliberately prolonging debate would improve coding (Table 5).

The same model produced both sets of labels, leaving room for shared errors. The study gives limited information about excerpts missed by the selection step. The discussion analysis uses published human discourse frameworks as a reference (§4.5, Appendix A). Full main text and in-paper Appendix A were reviewed. The linked repository and separate supplemental analyses were unverified.

**Task and evidence** · Automation · qualitative coding · research assistant · comparison with human reference labels on existing text
