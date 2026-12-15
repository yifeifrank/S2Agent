# QuantModelBench: Can AI Agents Build Financial Models That Generalize?

**Takeaway.** Agents produced working financial models in most trials, but their average financial scores fell below established reference methods in both benchmark tasks.

**Primary contribution** · Evaluation or benchmark · reusable benchmark

Jincen Luo, Rui Gao, Hao Liang, Wentao Zhang

[arXiv v1 · 14 December 2026](https://arxiv.org/abs/2612.22068v1) · [Full text](https://arxiv.org/pdf/2612.22068v1)

## What did the researchers do?

Five agent–model systems each attempted 213 cases five times. Given anonymized historical data, they built code to forecast factor returns or rank stocks by next-month returns. The researchers froze each submission and refit it each month for 12 months using only data available at that point, then assessed predictions and fixed portfolios after transaction costs (§§3–5, Figure 1).

## What did they find?

All five systems had lower mean composite financial scores than the selected 12-month return t-statistic reference for factor timing and the rolling rank-based neural network for stock selection. For stock selection, GPT’s 95% case-bootstrap interval included the reference score. All five systems exceeded the reference on rank correlation while falling below it on net annual return (§5.2, Figure 3). Across both tasks, 422 of 5,325 attempts did not complete (§5.3).

## What can we learn from it?

An executable research pipeline and stronger ranking predictions do not by themselves establish a better portfolio. The separate process audit found frequent omissions in resource and reproducibility checks, though it used a language-model judge. Two different judges agreed on 78% of item scores in a 50-case sample. The benchmark covers monthly U.S. equity data and a limited set of modeling tasks, so results need not extend to other markets or research settings (§§4.3, 5.4, 6).
