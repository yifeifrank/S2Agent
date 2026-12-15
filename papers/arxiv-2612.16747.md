# Adaptive Digital Twins of Social Media Users: A Reflective LLM Framework for Long-Horizon Behavior Modeling

**Takeaway.** Updating a user profile after each observed repost improves the next comment prediction beyond an expanding memory alone, but the experiment does not establish that unsupervised social simulations remain accurate over time.

**Primary contribution** · Method or system · adaptive user modeling

Wenyao Sun, Kai Qiao, Zhengyan Wang, Yongmao Zhang, Dekui Ma, Jian Chen, Bin Yan

[arXiv v1 · 10 December 2026](https://arxiv.org/abs/2612.16747v1) · [Full text](https://arxiv.org/pdf/2612.16747v1)

## What did the researchers do?

The team used reposts from 256 Weibo users collected in May–October 2025. For each user, they used the first 10 chronological reposts to initialize a profile and memory, then predicted comments on the next 90 original posts. After each prediction the real comment was revealed, allowing the model to retrieve it later and revise its natural-language profile (§§III–V, Table II).

## What did they find?

In the ablation, a profile that updated alongside memory achieved ROUGE-L of 0.145 versus 0.137 for a frozen profile with growing memory. The difference was significant after Bonferroni correction. Five of the nine reported metrics in this comparison did not meet that correction (§V-D, Tables V and XIV). The method also led four adapted external baselines across all nine reported metrics, including an average LLM score, although those adaptations were not exact reproductions (§V-C, Table III).

## What can we learn from it?

An editable profile can add a small gain to retrieval when actual user responses keep arriving. The study tests Chinese repost comments on one platform, and uses the same model for generation and evaluation by default. Five annotators rated 100 examples, with moderate agreement among themselves (§§V-E, VI; Appendix B). These results do not test open-loop multi-step or population-level simulation.
