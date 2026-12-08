# Prompt changes that raise individual-level agreement in language model survey simulations can worsen distributional fit

Yi-Wei Huang and Hsuan-Wei Lee · [arXiv v1, November 2026](https://arxiv.org/html/2611.38418v1)

**Scope: validation methods.** Huang and Lee test whether language models can reproduce individual survey answers and the distribution of answers under alternative prompts. Their study is a useful validation companion for simulation work: it shows why matching individual responses, matching population distributions, and beating a simple statistical benchmark are distinct checks. It studies standalone prompted predictions, not a multi-agent workflow.

## Evidence and comparison levels

- **Individual:** Three models predicted two vaccine attitudes for 340 respondents in the 2022 General Social Survey from six sociodemographic variables. Under the base prompt, weighted agreement was below a same-input, cross-validated ordered logit benchmark in four of six model–item combinations. The authors also report mean absolute error; metrics do not always rank predictors alike (Results, “Base-prompt predictions mostly had lower weighted agreement than the benchmark”; Fig. 1).
- **Distribution:** For confidence in federal vaccine oversight, formal prompts averaged over party-position variants improved Claude Sonnet 4.6’s weighted agreement while worsening Wasserstein distance; the distributional response differed across models. Thus a gain in individual agreement does not establish aggregate fidelity (Results, prompt contrasts and distributional fit; Fig. 3).
- **Stability and subgroups:** Ten repeated queries showed substantially lower consistency for GPT-5.4-mini than the other two models on vaccine safety; errors also varied along partisan and age lines. Compare runs and population subgroups as well as the overall scores (Results, “Consistency across repeated queries differed between models” and subgroup analysis).

## Limits

The evidence covers two US vaccine items, one survey sample, three models and the tested prompts; it does not establish general performance across topics or settings. Prompt contrasts were defined after descriptive evaluation, and follow-up decomposition was conducted after the main results were known. Bootstrap intervals reflect respondent sampling, not variation across repeated model runs. The authors’ recall probe cannot exclude exposure to respondent-level training data (Methods, prompt contrasts and “Recall probe”).

## Source

Yi-Wei Huang and Hsuan-Wei Lee, [*Prompt changes that raise individual-level agreement in language model survey simulations can worsen distributional fit*](https://arxiv.org/html/2611.38418v1), arXiv:2611.38418v1, submitted 28 November 2026. Coverage includes the versioned main text and its description of the recall check.
