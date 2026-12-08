# InterFlow: Designing Unobtrusive AI to Empower Interviewers in Semi-Structured Interviews

Yi Wen, Yu Zhang, Sriram Suresh, Zhicong Lu, Can Liu, and Meng Xia

[arXiv v2, 1 March 2026](https://arxiv.org/abs/2602.06396v2) · [CHI 2026 proceedings](https://doi.org/10.1145/3772318.3790866)

InterFlow gives human interviewers a live view of their script, summarizes passages on request, and flags possible follow-ups. In a study of 12 interviewer–interviewee pairs, interviewers reported lower mental demand than with another AI-assisted interface. They preferred InterFlow’s concise follow-up cues, although experts rated the baseline’s suggestions higher and interviewers acted on few suggestions in either condition.

## What the study compared

Each pair completed two semi-structured interviews using different scripts. Six pairs started with InterFlow and six with the baseline. Each condition included a five-minute tutorial and a 25-minute allotted interview. The baseline used the same `gpt-realtime` model to suggest follow-ups and gave interviewers a text editor and on-screen clock. InterFlow added a script display that tracked questions, a visual timer, focused summaries on demand, and short cues linked to excerpts. Interviewers decided whether and when to ask follow-ups, how to phrase them, and which notes to keep. (§§5–7, Figs. 1 and 6.)

## What happened in the interviews

Interviewers’ average mental-demand rating fell from 4.83 with the baseline to 2.75 with InterFlow (*p* = .002). They also reported less time pressure, effort and frustration. Script navigation received higher ratings, although automatic detection correctly identified an average of 58% of the scripted questions that interviewers asked and took an average of 8.9 seconds when successful. Manual highlighting counted as a detection failure, including when interviewers highlighted the question before the system could respond. (§§7.6, 8.1–8.3, Table 1 and Figs. 7–9.)

InterFlow surfaced an average of 6.5 follow-up cues per interview, and 10.2% led to a follow-up. The baseline generated 4.83 suggestions per interview, of which 15.5% were adopted. Two experts scored the suggestions on a three-point scale and gave the baseline a higher average score, 2.66 versus 2.21. Interviewers reported that the baseline’s longer suggestions took more time to read during the conversation. Interviewees’ ratings of comfort and conversational smoothness showed no statistically significant differences, though some described brief pauses while interviewers consulted the interface. (§§7.6, 8.4.2 and 8.5.4, Table 1 and Fig. 10.)

## Scope and limits

The short, controlled sessions used prepared scripts on low-sensitivity topics. The study measured workload, interaction and judgments about suggestions. Its design leaves open whether the interface improves the depth or quality of data collected in real research interviews. The authors flag limited question-detection accuracy and privacy concerns with a remotely hosted transcription and inference service. (§§7.3–7.6 and 9.3.)

**Task, role and mode** · Interviewing · Research assistant · Augmentation

**Reading coverage** · Full arXiv v2 main text, with the experimental procedure, outcome definitions, result exhibits and study limitations checked against the cited sections and figures.
