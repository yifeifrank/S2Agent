# Automated Social Science: Language Models as Scientist and Subjects

Benjamin S. Manning, Kehang Zhu and John J. Horton. Working paper. Reading based on arXiv:2404.11794v1 (April 2024), retrieved 8 December 2026. [Version read](https://arxiv.org/html/2404.11794v1) · [Related NBER record](https://doi.org/10.3386/w32381)

**Coverage.** Terra read sections 1–6 and appendices A–C in the HTML. Figure captions and textual results were available. Graphical elements were not independently inspected. The coordinator checked the auction estimates, exclusions and prediction comparisons against sections 3.4 and 4.1–4.3. Local HTML checksum (SHA-256) is `aa1835b7fbd30342acec11b2f5d8866f78a238597285ef8b36ad8a6ba10b0bf8`.

## Research question and design

Can a language model design and run experiments with simulated participants? Does running the interaction yield information the same model struggles to predict directly? The authors study negotiation, bail, hiring and an auction. Their system represents hypotheses as structural causal models, varies agent attributes, runs conversations, measures the outcomes and estimates relationships across runs. Appendix A describes how turn order, stopping rules and outcome coding shape the observations.

| Research task | Role of researchers and agents | Classification | Source |
|---|---|---|---|
| Mug negotiation and bail experiment design | Researchers supplied scenarios. The system generated the experimental design and executed it. | Automation after scenario selection | Sections 2–3 |
| Interview and auction design | Researchers selected hypotheses and edited agent specifications. The system helped turn these choices into experiments. | Augmentation | Sections 3.3–3.4 |
| Auction execution | Simulated bidders and an auctioneer interacted for each budget combination. | Automation | Section 3.4, Figure 5 |

## Findings and limits

| Evidence | Interpretation | Locator |
|---|---|---|
| Three bidders each had seven possible budgets, producing 343 combinations. The estimated final-price changes per dollar of additional budget were $0.35, $0.29 and $0.31 for the respective bidders. | Fitted effects describe the simulated auction. | Section 3.4, Figure 5 |
| For predicting simulated clearing prices, mean squared error in dollars squared was 8,628 for direct model predictions, 1,505 for model predictions given a leave-one-out fitted causal model, and 128 for auction theory. | All three methods predicted the same target. The authors excluded 80 runs that reached the conversation cap, leaving 263 for the comparison. | Sections 4.1 and 4.3, Figure 6, footnotes 11 and 14 |
| In the four experiments, the model predicted the direction of 10 of 12 estimated paths correctly and overestimated the magnitude of 10 of 12. | Agreement on direction can coexist with poor quantitative prediction. | Section 4.2 and Table A.1 |

The authors identify generalization to humans as an open question in section 6. The auction comparison uses a theoretical benchmark. No observed human bids enter that comparison. Appendix A documents the interaction protocol, and Appendix C supplies additional results and prompts. This reading did not reproduce the experiments.

## Weekly introduction

Can an AI predict the outcome of an auction as well as it can participate in one? Manning, Zhu and Horton assigned private budgets to simulated bidders and let them bid. Auction theory predicted the resulting prices more accurately than direct forecasts from the language model. The comparison covered the 263 auctions that ended before the conversation limit.

## AI-written newsletter brief

The researchers gave three simulated bidders private budgets and asked a fourth agent to run an art auction. They could then ask two different questions about the same setting. What price emerges when the bidders interact? How close can a model get to that price if it knows the experimental design and simply forecasts the outcome?

The distinction mattered. In auction theory, the second-highest private valuation predicts the clearing price in this setting. That rule tracked the simulated outcomes closely. The language model made much larger prediction errors when asked for prices directly. Giving it a causal model fitted on the other auctions improved its forecasts, though the theoretical rule still performed best. The comparison excluded 80 auctions that reached the system’s limit of 20 statements, so it leaves open how unfinished auctions would have ended.

For researchers adapting this approach, two design choices matter. The authors selected the bidder-budget hypotheses and standardized how budgets were described. The agents then conducted the auctions. That division of labor makes the paper an example of both augmented experimental design and automated execution. Its evidence concerns how simulated bidders behave under a specified protocol. Assessing how closely that behavior resembles human bidding would require a human benchmark. [Full paper, sections 3.4 and 4](https://arxiv.org/html/2404.11794v1)
