# SCOPE: LLM-Driven Scenario Simulation for AI Impact Assessment

**Takeaway.** A scenario-simulation pipeline broadened the impact types generated for four AI systems and was preferred to a direct report in a small evaluator study, but its scenarios remain hypotheses for human assessment.

**Primary contribution** · Method or system · end-to-end workflow

Yuna Park, Seunggeun Lee, and Heejin Kim. [arXiv:2612.21973v1](https://arxiv.org/html/2612.21973v1), submitted 14 December 2026; the [arXiv record](https://arxiv.org/abs/2612.21973) describes it as an extended version accepted to AAAI 2027.

## What did the researchers do?

The authors built SCOPE to explore social and ethical consequences of AI systems from descriptions of their operation. It extracts workflows and stakeholders, generates events based on error taxonomies, simulates how events propagate among actors and objects, and creates reports against ten ethical criteria. An LLM validator determines whether proposed scenario steps continue; the intended assessor can inspect and revise outputs and makes the final ethical judgment (Sections 3.1–3.5; Appendix A.1).

For example, one generated child-welfare scenario starts with incorrectly merged records and traces an unnecessary home investigation and a missed child to possible privacy and safety harms. It is an illustrative conditional pathway, not an observed incident (Appendix A.1).

## What did they find?

Across ten runs on each of four systems, SCOPE covered more distinct impact groups than direct report generation and direct scenario generation. In child welfare, it covered 90.0% of the pooled impact groups at least once, compared with 76.7% for direct scenarios and 70.3% for direct reports. The denominator is the groups pooled from the methods' outputs and reviewed by researchers, not all impacts that could occur (Section 4.2, Table 1).

In a separate comparison, 28 people trained in AI ethics, split equally between child welfare and industrial safety, evaluated anonymized reports. SCOPE was preferred to direct reports in 86% of thoroughness and 82% of practical-usefulness judgments; participants could also select no preference (Section 4.1, Figure 3; Appendix D). Agreement between SCOPE and human impact ratings was only 30–47% across domains and rating dimensions, and human inter-rater agreement was also low (Section 4.1, Figure 2C).

## What can we learn from it?

The workflow may help assessors generate candidate downstream effects and locate potentially affected groups that merit investigation. A paired ablation found greater average stakeholder coverage per run with simulation than without it in all four cases, although both methods eventually covered the same pooled stakeholder groups in business support (Section 4.3, Table 2). Coverage against generated outputs and evaluator preferences do not establish that the scenarios happen or that actual harms are correctly predicted. The evaluator pool was trained students, rather than an independent sample of affected people or deployment practitioners, and further field validation and human judgment are needed (Section 4.1; Limitations).
