# Integrating Machine Behavior into Human Subject Experiments: A User-Friendly Toolkit and an Application to Framed Prisoner’s Dilemmas

Christoph Engel, Max Rainer Pascal Großmann, and Axel Ockenfels

[Experimental Economics article](https://doi.org/10.1017/eec.2025.10038)

The open-source `alter_ego` toolkit lets researchers put language models into behavioral experiments, including games with human participants. In a repeated prisoner’s dilemma, describing the game as a competition reduced cooperation among model pairs. Framing effects were weaker when 304 human participants played as second movers against GPT-4, and the common-enemy frame produced the highest cooperation in these mixed pairs.

## How the experiments worked

The toolkit offers small experiments, a setup interface that generates code, a Python library, and integration with oTree for studies involving human participants. Researchers chose the game, monetary payoffs, model settings and wording. The models made the in-game choices assigned to them. In the illustration, the authors ran a ten-round sequential prisoner’s dilemma. They varied whether players read neutral instructions, were told they faced a common enemy, or were described as competitors. Model-only pairs played with GPT-3.5 or GPT-4. In mixed pairs, GPT-4 moved first and a paid human participant moved second. (Journal article, §§2–3. Discussion paper, §§2.3–2.6, 3.3–3.4 and Table 2.)

## What changed with the partner

With model-only pairs, both model versions cooperated most often under neutral instructions and least often in the competition frame. The reduction in cooperation was larger for GPT-4. Earlier human-only results also had their lowest cooperation under competition, but those experiments used one-shot games. (Journal article, §3. Discussion paper, §3.3, Fig. 3 and Table 3.)

The Cologne lab study assigned 96 human participants to the neutral frame, 106 to the common-enemy frame and 102 to competition. The weakest cooperation in model-only games had come under competition, while mixed pairs cooperated most under the common-enemy frame. The reported framing differences in mixed pairs were driven by the model’s choices. The study did not detect a statistically significant framing effect on human choices against the model. (Journal article, §3.3. Discussion paper, §3.4, Fig. 4 and Appendix Table A4.)

## Scope and limits

The results describe a particular game, set of prompts and model versions. Human participants faced monetary incentives, while the model generated its choices from the experimental instructions and interaction history. The human sample came from a university lab, and the earlier human-only results give a historical comparison. Cooperation across these settings depends on framing and partner composition. (§§3–4.)

**Task, role and mode** · Behavioral experiment · Synthetic participant · Automation of model choices under a researcher-defined protocol.

**Reading coverage** · The journal article’s main text was consulted, and the game design and central comparisons were cross-checked against the earlier [Max Planck discussion paper](https://www.econ.mpg.de/346272/2024_01online.pdf) and its exhibits.
