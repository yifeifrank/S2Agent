# Large language models replicate and predict human cooperation across experiments in game theory

**Takeaway.** Llama tracked how cooperation varied across games, leaving open how well it would predict behavior under new payoffs.

**Primary contribution** · Evaluation or benchmark · validity audit

Andrea Cera Palatsi, Samuel Martin-Gutierrez, Ana S. Cardenal, Max Pellert

[arXiv v3 · 30 June 2026](https://arxiv.org/abs/2511.04500v3) · [First posted 6 November 2025](https://arxiv.org/abs/2511.04500v1) · [Full text](https://arxiv.org/pdf/2511.04500v3)

## What did the researchers do?

More than 500 people at a Barcelona games festival chose between two actions against randomly assigned opponents. The researchers presented each payoff configuration independently to Llama, Qwen and Mistral. They used Qwen to extract choices from explanations and check reasoning. The comparison concerns cooperation rates for games (pp. 3–4, §3.4).

## What did they find?

Across the 121 payoff configurations, the Pearson correlation with human cooperation rates was 0.84 for Llama, 0.77 for Qwen, 0.67 for Mistral and 0.78 for Nash equilibrium predictions. Mean squared displacement from human rates was 0.020 for Llama and 0.095 for Nash predictions (§1.2, Table 2).

## What can we learn from it?

The authors selected prompts for reasoning and verification using part of the same payoff grid (§§3.4.3–3.4.4). The full-grid comparison therefore includes games used during development. Figure 6 extends the grid to new payoffs, where the simulated choices offer predictions for a future human experiment.
