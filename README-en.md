# Mock Interviewer English Edition

[中文 README](README.md) · [English skill instructions](SKILL-en.md) · [中文版技能说明](SKILL.md)

**Practice the follow-up your resume could invite.** Bring a project, a job description, or a skill to practice. Run an interview in English or Chinese for an AI, machine learning, or software engineering role.

![Mock Interviewer skill workflow](mock-interviewer-workflow.optimized.png)

## Install

Send this message to an agent that can install skills.

> Please install the mock-interviewer skill from https://github.com/FoLaJJ/Mock-Interviewer-Skill.

## Follow-ups use your answers

Suppose your resume says, “Improved RAG answer accuracy by 12 percentage points after changing retrieval.”

> **Interviewer** What comparison separated the effect of the retrieval change from the effect of the prompt change?
> **You** We shipped both changes together. I only have the overall before-and-after results.
> **Interviewer** If you had time for one follow-up experiment, which variable would you hold fixed?
> **You** I’d fix the prompt and compare old and new retrieval on the same questions.
> **Interviewer** How would you rewrite the resume claim if the gains showed up only on frequent queries?

Project questions probe what you owned, how you implemented it, and what you measured. Scenario questions reveal new evidence as you investigate. The debrief points to the answer that best showed your ability and gives you a question to retry.

## Choose a practice mode

| Mode | What you get |
| --- | --- |
| **Live interview** | One question per turn, adaptive follow-ups, and a debrief based on your answers. |
| **Resume review** | Three to five claims likely to draw follow-ups, with a question to help you prepare each one. |
| **Question set** | Role-specific practice questions grouped by project or skill. |
| **Answer coaching** | Answer, get specific feedback, retry, and compare with an example. |
| **Reference answers** | Choose outlines or worked examples with assumptions, trade-offs, and failure cases. |

Choose roughly a 10-minute sprint, a 30-minute interview, or a full loop. Ask for a hint, skip a question, switch languages, or end with a debrief at any time.

## Try it now

- “Here are my resume and the job description. Run a 10-minute interview in English and start with the metric most likely to draw follow-ups.”
- “Interview me in English for an inference engineering role. Focus on batching and GPU memory, then give me a Chinese debrief.”
- “I don’t have a resume handy. Coach me on cache consistency, one question at a time.”

Paste a relevant resume excerpt or share a file your agent can read. Questions use the experience you provide. Sample answers use explicit assumptions or placeholders for details you have not supplied.

## Question bank

The reusable banks live in `question-bank/`.

The package has two clear layers: `SKILL.md` / `SKILL-en.md` own the interview workflow, oral-first interaction, and resource routing; `question-bank/` owns questions, references, resume signals, and scoring details. In the current snapshot the content is about **2.79 MiB**: 24 question-bank files are about 217.5 KiB, the four documentation files are about 38.9 KiB, and the workflow image used by the READMEs is about 2.75 MiB, excluding `.git` and caches. Reference coverage is recorded in the manifests: Hot 100 Python 100/100 and C++ 25/100; ML Python 27/27 and C++ 11/27; AI adaptations Python 15/15 and C++ 7/15.

- LeetCode Hot 100 with Python function references for all 100 entries and C++ references for 25. The ACM files include a complete Two Sum program example and a Meeting Rooms II prompt; they are not a full set of 100 ACM programs.
- AI adaptations that place algorithmic tasks inside RAG, Agent, inference serving, evaluation, and production constraints.
- Machine-learning implementation drills covering KMeans, KNN, linear regression, AUC, stable Sigmoid, Softmax, Self-Attention, Multi-Head Attention, LayerNorm, Adam, RoPE, KV Cache, and more.
- Python references use the standard library or NumPy. C++ references use STL. Fixed-answer questions carry weights, and selection uses resume signals plus coverage of topics not yet assessed.

Chinese and English question indexes, resume-signal guides, and scoring rubrics are maintained separately. Try “Start with my RAG project and draw one weighted AI adaptation” or “Ask me to explain Self-Attention orally, then score my answer.”

## Debrief

The final debrief scores **technical correctness and fundamentals, reasoning structure and communication, complexity and edge-case awareness, ownership and evidence, trade-offs, engineering judgment, and honesty or learning ability**. It reports the dimension weights, a total, assessed coverage, confidence, evidence, the largest risk, and next practice steps. Untested dimensions are marked as not assessed rather than guessed as zero.

For example, an oral Softmax answer is scored for explaining max-shifting, complexity, and the all-masked boundary even without code. Implementation quality is assessed only when the candidate actually codes. A one-question result is labeled provisional with its coverage and low confidence. See question-bank/scoring-rubric-en.md for dimensions, calculation, and the worked example.
