# HLER: Human-in-the-Loop Economic Research via Multi-Agent Pipelines for Empirical Discovery

Chen Zhu and Xiaolu Wang

[arXiv v1, 2026](https://arxiv.org/abs/2603.07444v1)

HLER gives research agents a dataset inventory and statistical profile before they propose questions. In the authors’ evaluation across three datasets, researchers rated 69 of 79 candidates generated with this information as feasible, compared with 34 of 82 generated with only a dataset name and domain. The pipeline finished 12 of 14 runs, with researchers choosing the questions and retaining publication approval.

## How the workflow divides the work

Agents inventory variables and summarize coverage, missingness and correlations. A question agent uses this information to propose studies, and a screening stage ranks candidates for feasibility. The researcher picks a question or requests a new set. Once a question is chosen, specialized agents prepare data, plan and run analyses, draft a manuscript, and request revisions. The implementation uses Claude Sonnet 4.6 for the language-model tasks and Python libraries for estimation. It supports ordinary least squares, panel fixed effects, difference-in-differences and event studies. The final decision to approve a manuscript belongs to the researcher. (§§3.1–3.5 and Fig. 1.)

## What the evaluation found

The evaluation covered the China Health and Nutrition Survey, the China Multi-Generational Panel Dataset–Liaoning, and UK Biobank. Two researchers independently checked whether each candidate could be answered with available variables, the dataset structure and the supported methods, then discussed disagreements. Dataset-aware questions passed all three checks in 69 of 79 cases (87%), compared with 34 of 82 (41%) for the same model given a dataset name and broad domain. These figures count individual candidate questions generated across the 14 runs. (§§4.1–4.2 and Table 2.)

Two runs stopped when fixed-effects estimation on sparse subsamples failed to converge. Across the 12 completed runs, the automated reviewer’s average score rose from 4.8 to 6.3 on a 10-point scale. The reviewer and manuscript agents used the same underlying model, so the score measures how revisions changed the system’s own assessment. The authors report about 20–25 minutes and $0.80–$1.50 in language-model API charges per run. (§§4.3–4.5 and 5.4, Table 3.)

One run illustrates the decisions behind the output. A researcher specified rural women’s labor outcomes in China and selected an education and occupation question from eight candidates. The system built a panel and estimated a fixed-effects model on 19,466 observations after restrictions. Its reviewer flagged reverse causality and the credibility of the design, prompting further analysis and three rounds of revision. The example documents what the workflow produced and what the automated reviewer flagged. Establishing a causal relationship would require separate scrutiny of the design and data. (§4.6.)

## Scope and limits

The assessment of question feasibility addresses whether a study can be carried out with the data and methods available. Novelty and causal identification require separate evaluation. The study covers three datasets and uses automated manuscript scores. The authors also flag the risk of selective reporting when agents generate many candidates. Recording the candidates and intermediate outputs gives researchers an audit trail, while the statistical treatment of multiple testing remains their responsibility. (§§5.3–5.4.)

**Task, role and mode** · Study design · Research assistant · Augmentation for question selection. Analysis and drafting · Research assistant · Automation within the supported methods. Draft review · Evaluator · Automation with human publication approval.

**Reading coverage** · Full arXiv v1 main text, including the workflow, feasibility and revision tables, case study and limitations. The evaluation comes from the paper’s reported runs.
