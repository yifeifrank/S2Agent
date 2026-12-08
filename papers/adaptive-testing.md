# AgentCAT: Simulating Computerized Adaptive Testing via Multi-Agent Large Language Models

Weiyuan Zhou, Haiping Ma, Xiaoshan Yu, Changqian Wang, Shangshang Yang, and Xingyi Zhang

[arXiv v1, 20 June 2026](https://arxiv.org/abs/2606.21832v1) · [Full text](https://arxiv.org/html/2606.21832v1)

AgentCAT simulates adaptive educational testing using an AI examinee, an AI question selector, and a supervisor that updates estimated ability. It draws profiles and correction signals from historical learner records. Its experiments compare selection strategies in simulated testing, including questions with no observed learner response; they do not establish how actual students would answer those questions.

## How the simulation worked

The examinee agent receives a profile built from training records, retrieves relevant memories and generates answers. The selection agent sees the current ability estimate, recent performance, concept dependencies and summaries of candidate-question buckets; it chooses a concept and bucket, while a scoring procedure selects an exercise. The supervisor audits responses against available recorded labels and uses a robust, regularized ability update. The design combines generated responses with real-data anchors, so the agents do not operate independently of historical records. ([§§4.1–4.4, 5.1.4 and Fig. 3](https://arxiv.org/html/2606.21832v1#S4).)

The authors use XES3G5M, an online mathematics dataset with 18,066 examinees and 7,652 questions, and C_797404, a wine-knowledge course dataset with 1,221 examinees and 184 questions. They build profiles from training data and use an item-response theory (IRT) model fitted to complete records as the ability benchmark. Comparisons replace the selection agent with random, maximum Fisher information (MFI), KL information (KLI), or MAAT selection within the same architecture. The paper tests GLM and Qwen backbones; baseline examinees use GLM-4-FlashX. ([§5.1 and Table 1](https://arxiv.org/html/2606.21832v1#S5.SS1).)

## What the experiments found

For ability estimation, the authors report stratified sampling of 30 examinees across ability ranges from both datasets. Figure 4 shows declining RMSE against the full-record IRT benchmark, with AgentCAT and classical methods at similar levels late in the 20-step test. This is alignment with an estimated benchmark, not direct observation of true ability. ([§5.2 and Fig. 4](https://arxiv.org/html/2606.21832v1#S5.SS2).)

On XES3G5M, the reported knowledge-switch rate was 61.58% for AgentCAT and 52.28% for MAAT, versus roughly 80% for random, MFI and KLI. The authors interpret the intermediate rate as a balance between continuity and exploration; the metric alone does not establish that a sequence is pedagogically superior. ([§5.4 and Figs. 7–8](https://arxiv.org/html/2606.21832v1#S5.SS4).)

For a separate counterfactual test, the authors constructed a high-discrimination, moderate-difficulty question set covering 99.91% of concepts; an average 97.67% of its questions were unseen in the examinees’ histories. They generated responses to the full set to define a reference ability and sampled 50 questions for the adaptive candidate pool. AgentCAT achieved MAE 0.0961, RMSE 0.1281 and Spearman correlation 0.8689 against that simulated reference; the best baseline values were 0.2406, 0.2738 and 0.8046, respectively. This comparison tests recovery of a reference produced by the simulation itself, rather than accuracy against unseen human answers. ([§5.5, Tables 2–3 and Fig. 9](https://arxiv.org/html/2606.21832v1#S5.SS5).)

## Scope and limits

This is educational measurement research using historical learner datasets and synthetic examinees, not a live student assessment. Full-record IRT estimates and simulated full-set abilities are different reference constructs; neither directly validates counterfactual human responses. The authors acknowledge that rule-based supervisor updates may become trapped in local optima under accumulated noise or atypical responses. Claims about reduced cognitive load or human-like instructional coherence remain interpretations without a live learner outcome study. ([§§5.2–5.5 and 7](https://arxiv.org/html/2606.21832v1#S7).)

**Task, role and mode** · Adaptive test simulation · Synthetic respondent and question selector · Automation; ability monitoring · Supervisor · Automation with historical-data anchors.

**Reading coverage** · Full arXiv v1 main text, including experimental settings, reported results and limitations; figures interpreted from the authors’ text and captions.
