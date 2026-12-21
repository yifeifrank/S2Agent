# How Many Human Survey Respondents is a Large Language Model Worth? An Uncertainty Quantification Perspective

**Takeaway.** Human answers to earlier questions can help researchers decide how many simulated answers to use when estimating uncertainty on a new question.

**Primary contribution** · Method or system · uncertainty quantification

Chengpiao Huang, Yuhang Wu and Kaizheng Wang, [arXiv v7, 6 December 2026](https://arxiv.org/pdf/2502.17773v7) · [First posted 25 February 2025](https://arxiv.org/abs/2502.17773)

## What did the researchers do?

The researchers gave eight language models synthetic profiles. They used human answers on one set of questions to choose a simulation sample size, then checked the resulting confidence intervals on held-out questions. The experiments included 385 OpinionQA questions about public attitudes and 412 EEDI mathematics questions. For the latter, they excluded items with diagrams or graphs and required at least 100 student responses (§§5.1–5.2).

## What did they find?

For GPT-4o, the authors estimated an effective sample size of about 58 people for average opinion scores and about 20 for the probability of answering a mathematics question correctly. These estimates average over 100 splits of the questions at a target coverage of 95% (§5.3, Figure 9).

## What can we learn from it?

Generating more answers can narrow an interval while leaving a systematic error in place. Calibration aims for coverage on average across questions drawn under similar conditions. It gives no guarantee for a particular question. The interpretation in terms of people depends on the authors’ model of how simulated answers relate to human responses (§§3–4, 6).
