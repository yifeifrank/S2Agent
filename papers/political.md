# Agent-Enhanced Large Language Models for Researching Political Institutions

CongressRA assembles news stories, bill summaries and legislative records for researchers studying Congress. Its authors demonstrate an estimate of gridlock that depends on which issues make the news and which bills address them. The example shows how an assistant can assemble evidence that people can inspect, and where researchers still have to decide whether sources belong together.

Loffredo and Yun · arXiv:2503.13524v1 · March 2025 · [Exact full-text version](https://arxiv.org/html/2503.13524v1)

## Study design

The system searches news, congressional records, SQL tables and vector databases. In the gridlock example it clusters prominent issues, retrieves potentially relevant bills and checks enactment status. The authors reviewed bill matches and selected appropriate thresholds (Figs. 3–4, Appendices A–B). [Source](https://arxiv.org/html/2503.13524v1)

## Findings

For the 116th Congress, the authors report at least one relevant enacted bill for six of ten issues. That yields a gridlock share of 0.40 across issues. Three comparison systems produced shares between 0.55 and 0.67 for that Congress (Fig. 5, Table C-1). [Source](https://arxiv.org/html/2503.13524v1)

## Interpretation and coverage

The demonstration uses a different news corpus and period from the earlier Binder measure. The reported values depend on topic retrieval, grouping and the bill-matching threshold. The paper compares outputs without an independent set of confirmed bill–issue matches (“Reflecting on the Performance of CongressRA”, Appendix C). [Source](https://arxiv.org/html/2503.13524v1)

**Coverage** · Full main text and Appendices A–C.

**Research tasks, roles and evaluation** · Automation · source retrieval · research assistant. Augmentation · analysis · research assistant · demonstration and model baseline
