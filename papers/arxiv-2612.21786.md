# What Should Agents Disclose? A Controlled Study of Cost-Aware Multi-Agent LLM Coordination

**Takeaway.** Telling scheduling agents to share coarse disruption levels helped them choose less costly meeting slots, but fewer completed meetings can make the cost comparison look better.

**Primary contribution** · Evaluation or benchmark · controlled simulation comparison

Yinghao Li, Shaojuan Wu, Yanyan Wang, Shike Li, Chenchen Zhang, Yang Gao

[arXiv v1 · 14 December 2026](https://arxiv.org/abs/2612.21786v1) · [Full text](https://arxiv.org/pdf/2612.21786v1)

## What did the researchers do?

The team tested agents scheduling meetings for five people in CalBench. Each agent saw its own calendar and the cost of moving its events. Across 45 simulated tasks and three matched seed schedules, they compared the usual privacy instruction with reports of slot availability, free-form descriptions of disruption, and a guided card marking slots free, low, high or blocked. Five models completed all four conditions (§§2–3, Figures 1–2).

## What did they find?

For DeepSeek-V4-Flash, the guided card reduced completed-meeting regret from 27.5 to 17.7 relative to the baseline, while mean meetings scheduled rose from 3.44 to 3.59 out of five. Regret measures cost above a full-information optimum for the meetings actually completed. With DeepSeek-V4-Pro, regret fell from 41.1 to 12.0, but meetings also fell from 4.22 to 3.70 (Table 2).

## What can we learn from it?

Coarse descriptions can help agents coordinate without sharing exact costs, but they still reveal information and provide no formal privacy guarantee. The card did not show a clear regret advantage over free-form descriptions across the five models. Since regret excludes unscheduled meetings, assess completion alongside cost. When the researchers added a moderate penalty for missed meetings, the card still improved the combined measure for four of five models. The experiment used synthetic cooperative calendars, so results may differ with real users or self-interested agents (§§4–5, Appendix C).
