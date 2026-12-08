# How papers are labeled

A label describes a **research task**. A paper can contain several tasks, each with a different division of labor. For each substantial contribution, record the task, the agent's role, the human decision and the evidence used to evaluate it. Add field and publication status as bibliographic metadata.

| Dimension | Starting labels | Assignment rule |
|---|---|---|
| Division of labor | `automation`, `augmentation` | Use automation when the system completes the named task under a specified protocol. Use augmentation when a person chooses, revises or interprets the agent's contribution during that task. Split mixed workflows into rows. |
| Research task | study design, measurement, interviewing, qualitative coding, interpretation, simulation, intervention delivery, analysis, computational reproduction, computational reproducibility assessment, evaluation | Use the most specific observed activity. Add a task when the existing terms would send a reader to the wrong literature. |
| Agent role | research assistant, interviewer, synthetic participant, environment controller, intervention provider, evaluator | Identify what the system actually does. A language model scoring another agent's conversation is an evaluator. A model playing a negotiator in that conversation is a synthetic participant. |
| Evaluation evidence | demonstration, model or rule-based baseline, controlled simulation comparison, theoretical prediction, human judgment, human coder comparison, human participant comparison, observed aggregate data, published result reproduction | Record what was compared with what. Multiple labels can apply. State the unit of comparison and whether the data were used to construct the agents or independently evaluate them. |

The [task-level coding table](bibliography/task-labels.tsv) gives worked assignments from the launch issue. Each row links a paper to a particular research task. It is a calibration sample for future readers.

**Worked examples**

- **CollabCoder.** People consider and revise suggested codes. Label this task *augmentation · qualitative coding · research assistant*. Participant ratings and observations of coder discussions bear on the collaborative process. They do not independently establish that an interpretation is valid. [Paper](https://arxiv.org/abs/2304.07366)
- **CHALET.** A model applies a codebook to messages, then researchers examine disagreements and decide how to develop concepts. Record *automation* for applying the codebook and *augmentation* for interpreting disagreement. A single paper-level choice would hide one of these contributions. [Paper](https://arxiv.org/abs/2405.05758)
- **EconAgent.** The system generates simulated household decisions each month. Label this *automation · simulation · synthetic participant*. The study checks aggregate patterns and compares alternative agent models. Neither comparison measures how closely an agent matches a particular household. [Paper](https://arxiv.org/abs/2310.10436)
- **Concordia.** The simulation includes both characters and a game master that determines consequences in the simulated world. Both take part in automated simulation. Distinct roles let a reader find work on the environment as well as work on simulated people. [Paper](https://arxiv.org/abs/2312.03664)

**How to handle borderline cases.** A human-authored prompt alone gives little information about the division of labor. Identify who made the next consequential decision during the task. A simulation may qualify even when the agents are its experimental subjects. Mark that role explicitly. In an AI-led interview with a real respondent, the agent collects human data. In an interview *of* a simulated respondent, the answers are model outputs. Record whose behavior supplies the outcome.

These labels are provisional. When two readers disagree, compare the task boundaries and the passage supporting each assignment. If the paper leaves human control unspecified, record that uncertainty. Label methodological companion papers explicitly. A benchmark for standalone prompted responses can inform the evaluation of agents without receiving a division-of-labor label. Keep proposed additions with their motivating examples until a recurring distinction warrants a new label.
