# Simulating Classroom Education with LLM-Empowered Agents

Zheyuan Zhang, Daniel Zhang-Li, Jifan Yu, Linlu Gong, Jinchang Zhou, Zhanxin Hao, Jianxiao Jiang, Jie Cao, Huiqin Liu, Zhiyuan Liu, Lei Hou, and Juanzi Li

[arXiv v2, 27 November 2024](https://arxiv.org/abs/2406.19226v2) · [NAACL 2025 proceedings](https://doi.org/10.18653/v1/2025.naacl-long.520)

SimClass puts university learners in a virtual classroom with a scripted AI teacher, an assistant, and AI classmates. Of more than 400 students recruited for two online courses, 118 completed every chapter of their course. In a separate first-chapter study, students wrote longer messages with AI classmates present, and survey ratings favored an interactive classroom over uninterrupted lectures.

## How the classroom worked

Human educators supplied slide decks and scripts. A language-model manager coordinated turns and course progression, and an agent playing the teacher delivered the material. Other agents played an assistant and classmates. Human learners could ask questions and join discussions. The main deployment used GLM-4 for six chapters on artificial general intelligence and seven on studying at university. Of the 118 completers, 77 finished the AI course and 41 finished the study-skills course. (§§3 and 4.1, Fig. 1.)

## What the studies measured

In the AI course, the mean final exam score was 0.65 out of 1, compared with 0.68 across the chapter quizzes. The exam drew on earlier quiz questions. Average quiz scores correlated with both the length and the number of messages students posted (Pearson *r* ≈ .33 for each). The association could reflect differences in engagement or prior ability. The study-skills course collected learners’ written self-assessments. (§4.2.2, Table 3, Fig. 3 and Appendix C.2.)

The first-chapter study enrolled 48 additional students and used GPT-4V in three versions. The full classroom included AI classmates. A second version removed them while retaining the teacher, assistant and user interaction. The lecture-only version also disabled user input. The researchers excluded data from students scoring below 50% on a post-session check. Removing AI classmates shortened average user messages in both courses. Learners also gave the full version higher ratings for cognitive and social presence than the interactive version without classmates. These ratings capture how learners experienced discussion and participation. (§§4.1 and 4.3, Table 4, Fig. 4 and Appendix B.)

## Scope and limits

The two courses cover a limited range of subjects and use instructor-authored material. The engagement–quiz correlation describes learners in the deployment, while the first-chapter comparison examines participation and perceived classroom presence. A learning advantage over conventional instruction remains an open question. The authors also report response delays when multiple agents take part. (§§4.1–4.3 and Limitations.)

**Task, role and mode** · Classroom interaction simulation · Environment controller and synthetic classmates · Automation. Instructional delivery · Intervention provider · Automation within human-authored teaching scripts.

**Reading coverage** · Full arXiv v2 main text, with the design, quiz and message-length tables, and relevant questionnaire and outcome appendices checked against the cited locators.
