# Personalizing Synthetic Respondents through External Matching: Evidence from Cross-Topic Response Generation

**Takeaway.** A survey prediction can track differences between respondents more closely while missing their actual answers by more.

**Primary contribution** · Method or system · end-to-end workflow

Kuo Lin, Tangying Chen, Yujie Li

[arXiv v1 · 10 December 2026](https://arxiv.org/abs/2612.16281v1) · [Full text](https://arxiv.org/pdf/2612.16281v1)

## What did the researchers do?

The researchers sampled 299 respondents from the 2018 China World Values Survey. They gave DeepSeek three known answers directly or used those answers to select from 20 simulated questionnaires per person. For matching, they kept the three closest candidates plus ties and rounded the median answer. The five personal-life questions each had 286 or 287 complete cases (§§3.3–4, Table 3).

## What did they find?

Across the five questions, the mean Pearson correlation with human answers rose from 0.148 for a single direct response to 0.234 for matching. Mean absolute error, divided by each scale’s width and averaged across questions, rose from 0.186 to 0.220. Matching shifted all five means toward less favorable ratings (Figure 2, Table 3).

## What can we learn from it?

The direction of prediction matters. When personal answers supplied clues for six public and social judgments, mean correlation was 0.052 for matching and 0.147 for direct prompting (Figure 3). The authors describe a replication package in Appendix A.4. We could not locate it to check the exact Chinese prompts or code.
