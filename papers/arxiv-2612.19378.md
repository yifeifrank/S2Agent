# Large Language Model Disagreement Reflects Code Definition Complexity and Human Coding Difficulty

**Takeaway.** Two models can help a team decide which definitions to discuss first, but their disagreement rates depend on the corpus.

**Primary contribution** · Evaluation or benchmark · validity audit

Vedant Khatri, Elham Tajik, Bahar Shahrokhian, Conrad Borchers

[arXiv v1 · 11 December 2026](https://arxiv.org/abs/2612.19378v1) · [Full text](https://arxiv.org/pdf/2612.19378v1)

## What did the researchers do?

The team used four codes for students thinking aloud about chemistry and eight for tutors teaching algebra. The two models made independent yes-or-no decisions for each code. Researchers matched each code’s disagreement rate to published human reliability estimates based on 162 double-coded student utterances or a 150-line tutoring transcript. Two tutor codes came from an earlier model run (§§2.1–2.2).

## What did they find?

Across the 12 codes, the rank correlation between model disagreement and human agreement was −0.68 after the researchers standardized both measures within each dataset. Pooling the raw values gave a correlation of 0.10 (§3.1, Table 1).

## What can we learn from it?

Use disagreement to rank codes within a project. An automatic rewrite can still make matters worse. In three runs starting with six code names, the GPT-5.5 and Claude Haiku setup saw mean agreement between the first coder and human labels fall from κ = 0.50 to 0.43 after one revision. The original labels also reflect the original definitions, so a fresh human coding round would help assess the revisions (§§3.3–4, Figure 2).
