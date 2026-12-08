# Agent-as-Peer-Debriefer: A Multi-Agent Framework with Perspective-Based Refinement for Qualitative Analysis

Agent-as-Peer-Debriefer uses language model agents to revisit qualitative interview codes from theoretical, data-driven and practical perspectives. The authors compare the resulting labels with published human codebooks and find that the best perspective improves alignment in each tested model and dataset setting. The study examines whether structured automated review can support coding, while leaving the usefulness of its interpretations for human researchers to further evaluation.

Lin et al. · arXiv:2605.24600v1 · May 2026 · [Exact full-text version](https://arxiv.org/pdf/2605.24600v1)

## Study design

A hierarchical coding agent generates codes, sub-themes and themes with explanations and reflection memos; three peer agents independently refine each stage using theory-driven, data-driven or applied instructions. Researchers may select outputs, but the experiment tests each perspective separately. The study uses two public interview datasets: 39 software professionals, evaluated against two research questions, and 10 university instructors. It tests GPT-5, DeepSeek-V3.2 and Qwen3.5-Plus against no refinement; a GPT-5 ablation adds refinement without a perspective (§§3–4.1, 4.4; Fig. 2). [Source](https://arxiv.org/pdf/2605.24600v1)

## Findings

For every model and dataset setting, the best-performing perspective improved match rate against human codes. On ScrumRQ1, GPT-5 rose from 23.6% without refinement to 46.9% with the applied perspective; undirected self-refinement reached 32.3%. Data-driven refinement raised recall from 70.6% to 88.2% in that setting. Results vary by perspective: not every perspective improves on the baseline in every setting (§§4.3–4.4, Fig. 3, Tables 2–3 and 8). [Source](https://arxiv.org/pdf/2605.24600v1)

## Interpretation and coverage

Match rate and recall use nearest human-code matches from a sentence encoder and a normalized similarity threshold of 0.7; they measure alignment with a reference, not independent correctness. Selecting the best perspective after comparing outcomes limits the finding's guidance for choosing one in advance. The ablation covers GPT-5 at code level only. Initial coding constrains refinement, and human assessment of the resulting schemes' meaning and utility remains future work (§§4.2–4.4, Limitations). [Source](https://arxiv.org/pdf/2605.24600v1)

**Coverage** · Full main text and appendices, including prompt templates. Separate supplements unchecked.

**Research tasks, roles and evaluation** · Analysis · qualitative coding and theme synthesis · coding agent and perspective-based reviewer agents · human reference codes, no-refinement baseline, self-refinement ablation
