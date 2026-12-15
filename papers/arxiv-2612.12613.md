# Explicit Interaction Does Not Automatically Provide Predictive Value in LLM-Agent Social Simulation

**Takeaway.** The apparent benefit of simulating a discussion depends on what the simpler predictor does.

**Primary contribution** · Evaluation or benchmark · capability comparison

Wanying He, Zhentao Li, Chenying Lin, Shengxin Xiao, Min Peng

[arXiv v1 · 8 December 2026](https://arxiv.org/abs/2612.12613v1) · [Full text](https://arxiv.org/pdf/2612.12613v1)

## What did the researchers do?

In 50 DEBATE sessions, participants privately rated their views on a six-point scale before and after three rounds of conversation. The researchers excluded 15 sessions without another group on the same topic and reserved 199 sessions as a source of comparison messages. Each prediction concerned the same person who supplied the initial rating (§§4.1–4.2).

## What did they find?

Mean absolute error was 1.135 scale points for simulated discussions and 1.450 for private reflection with the same call budget. Replaying simulated messages from another group on the same topic yielded 1.145. The 95% interval for the replay minus simulation difference ran from −0.100 to 0.113 points, leaving either approach in contention (Table 2, §§5.2–5.3).

## What can we learn from it?

Retaining the starting rating gave an error of just 0.745 points because 111 of 200 people stayed put. Among the 89 who changed, simulation had lower error than carrying the rating forward (1.341 versus 1.674). Researchers can identify those changers only after seeing the outcome, so this split cannot tell a forecaster when to update (Appendix D, Table 4).
