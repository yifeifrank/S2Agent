# Accelerating Social Science Research via Agentic Hypothesization and Experimentation

ExperiGen pairs language-model agents to propose and test hypotheses against observational data. The authors compare its predictions and statistically significant findings with earlier hypothesis-generation systems, seek researchers’ assessments, and test one website design in a live experiment. The study offers evidence across several stages of research, though each evaluation addresses a different aspect of scientific usefulness.

Sengupta et al. · arXiv:2602.07983v1 · February 2026 · [Exact full-text version](https://arxiv.org/pdf/2602.07983v1)

## Study design

A Generator proposes and revises hypotheses in response to an Experimenter that constructs features, selects covariates and runs statistical tests. The default agents use Qwen3-32B. The authors compare ExperiGen with HypoGenic, HypotheSAEs and language-model prompting on HypoBench and five additional text, image and relational tasks, using held-out prediction and Bonferroni-corrected regression tests (§§2–3). [Source](https://arxiv.org/pdf/2602.07983v1)

## Findings

ExperiGen achieved the highest accuracy in 9 of 10 HypoBench task–split combinations and produced 2–4 times as many significant hypotheses as the hypothesis-generation baselines (§4.1, Table 1; §4.2, Appendix Table 7). Five faculty members each reviewed five hypotheses from a pool of ten randomly sampled Change My View hypotheses. Of the 25 assessments, 88% rated the hypothesis moderately or strongly novel (§4.2, Fig. 3, Appendix §7). In a 50/50 traffic-randomized website test, a challenger implementing a centered form with a soft shadow received 15.1k sign-ups versus 3.4k for control, a reported 344% uplift (p < 10⁻⁶; §4.3). [Source](https://arxiv.org/pdf/2602.07983v1)

## Interpretation and coverage

Prediction, statistical association, expert judgment and a single deployed intervention provide complementary evidence, but do not establish that every generated hypothesis is causal or generalizes to other settings. The A/B report gives sign-up counts but not the traffic denominators or a breakdown of the challenger’s individual design changes. The abstract reports 70% of expert assessments as impactful and worth pursuing, while §4.2 reports 76% as research-worthy; the paper does not reconcile those figures (§§4.2–4.3, Appendix §7). [Source](https://arxiv.org/pdf/2602.07983v1)

**Coverage** · Full main text and appendices. Separate supplements unchecked.

**Research tasks, roles and evaluation** · Automation · hypothesis generation · statistical analysis · model or rule-based baseline · expert review · randomized field experiment
