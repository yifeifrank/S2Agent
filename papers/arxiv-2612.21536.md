# ENCOUNTER: Simulating Situated Social Interaction for VLM Agents

**Takeaway.** In a simulated social-interaction environment, model rankings depend on whether the test measures recognizing cues, influencing counterpart agents, or achieving goals.

**Primary contribution** · Resource or infrastructure · simulator

Yue Xu, Xiaoyu Qin, Sihan Zhao, Haoyu Wang, Ze-en Xiong, Haibo Liu, Fan Zhang, Jia Jia. [arXiv:2612.21536v1 · 14 December 2026](https://arxiv.org/html/2612.21536v1) · Accepted at AAAI 2027.

## What did the researchers do?

The authors built ENCOUNTER to generate embodied social encounters such as negotiations and roommate rule setting. Agents see timed first-person views and use speech, movement, gaze and expression; counterpart agents update simulated affective and cognitive states and respond. Researchers set social-structure axes, scenarios and metrics, while language models generate situation details and play the roles (Figs. 1–3; Evaluation Setup).

They evaluated five vision-language models in 80 scenarios across four social structures. They also trained a social policy using teacher demonstrations and simulator-verified revisions, holding out one social structure and ten counterpart personas (Evaluation Setup; Improving VLM Social Competence, Experimental Setup).

## What did they find?

GPT-5.5 had the highest mean perception, understanding and influence scores, while Claude-Opus-4.7 had the highest mean outcome score; their outcome confidence intervals overlap (Table 1; Appendix E.4, Table S12). On 20 jointly held-out scenarios, the trained policy's mean outcome score was 0.498 after verified revision versus 0.452 after behavior cloning; the authors describe the outcome gains rather than claiming statistical support for them (Table 3; Results and Analysis). Outcome is graded task-specific goal attainment, not a binary success rate (Appendix E.2).

## What can we learn from it?

The environment provides a way to examine whether social cue recognition and effective action move together across structured interactions. Ten raters' judgments of simulated counterpart attitudes and acceptance correlated with the simulator's state scores across 12 trajectories, but those raters did not establish that simulated counterparts behave like actual people (Evaluation Setup). The results concern the designed scenarios and model-driven counterparts; independent tests against human interactions would be needed to assess real-world behavioral fidelity.
