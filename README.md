# Mock Interviewer Skill

## 中文

**把简历上的一句话，练到经得起下一问。**

这是一个面向 AI、机器学习和软件工程岗位的简历驱动模拟面试 Skill。你可以粘贴简历、项目经历、岗位描述，或者直接说想练的技能；面试官会根据你的材料生成问题、连续追问，并在结束后按证据复盘。

![Mock Interviewer 技能流程图](mock-interviewer-workflow.optimized.png)

### 安装

把下面这句话直接发给支持技能安装的 Agent：

> 请从 https://github.com/FoLaJJ/Mock-Interviewer-Skill 安装 mock-interviewer 技能。

### 五种练习方式

| 方式 | 适合做什么 |
| --- | --- |
| **简历体检** | 找出 3–5 条最容易被追问的陈述，准备证据和回答边界。 |
| **问题清单** | 按项目、技能或岗位生成定制问题，不提前给答案。 |
| **答题训练** | 一次问一题，回答后反馈，重答后再看参考示例。 |
| **参考答案包** | 查看回答大纲或完整参考回答，理解假设、权衡和边界。 |
| **实战模拟** | 每轮一个问题，根据回答动态追问，最后完整复盘。 |

面试可以选择约 10 分钟冲刺、约 30 分钟面试或完整流程。你可以随时要求提示、跳题、暂停、切换语言或提前复盘。

### 题库

题库位于 `question-bank/`，统一收纳在一个 JSON 主文件中，并提供轻量检索脚本：

- **LeetCode Hot 100**：100 道题。
- **AI 改编题**：15 道，把算法放进 RAG、Agent、推理服务、评测和生产故障约束中。
- **机器学习与深度学习题**：27 道，覆盖 KMeans、KNN、线性回归、AUC、稳定 Sigmoid、Softmax、Self-Attention、多头注意力、LayerNorm、Adam、RoPE、KV Cache 等。
- **方向关键词与评分规则**：帮助模型根据简历方向提问，并在结束时给出分维度评分。

题目、权重、方向标签、口述参考答案和 Python/C++ 参考答案都放在 `question-bank/question_bank.json` 中。模型结合简历、岗位和当前会话已覆盖主题抽题；`query_question.py` 只用于缩小上下文范围，不替代模型判断。Python/C++ 内容只是参考答案附件，面试默认口述，不要求运行、编译或提交代码。

检索示例：

`python question-bank/query_question.py "Self-Attention"`

`python question-bank/query_question.py --id 1`

`python question-bank/query_question.py --type machine_learning --tag attention`

### 现在就试

- “给我做一次中文简历体检，找出最容易被追问的 5 条经历。”
- “用英文面我一轮推理工程师，重点问 batching 和 KV Cache。”
- “做答题训练，每次问我一道 Self-Attention 口述题，听完再让我重答。”
- “从我的 RAG 项目开始，给我一套 AI 改编题，只出问题不要答案。”

### 面试结束会得到什么

复盘会评价技术正确性与原理、推理结构与表达、复杂度与边界意识、个人贡献与证据、方案权衡、工程判断、诚实性与学习能力，并给出总分、覆盖率、置信度、最强信号、最大风险和下一步训练题。未覆盖的维度会明确标记，不会因没有写代码而扣分。

## English

**Practice the follow-up your resume could invite.**

Mock Interviewer is a resume-led interview Skill for AI, machine learning, and software engineering roles. Paste a resume, project, job description, or skill target. The interviewer derives high-signal questions from your material, follows up on evidence, and gives an evidence-based debrief.

### Installation

Send this message to an agent that can install skills:

> Please install the mock-interviewer skill from https://github.com/FoLaJJ/Mock-Interviewer-Skill.

### Five practice modes

| Mode | Use it for |
| --- | --- |
| **Resume review** | Find 3–5 resume claims likely to draw scrutiny and prepare the evidence. |
| **Question set** | Generate tailored questions by project, skill, or role without answers. |
| **Answer coaching** | Answer one question, receive focused feedback, retry, then see an example. |
| **Reference answers** | Study outlines or worked answers with assumptions, trade-offs, and boundaries. |
| **Live interview** | Take one question per turn with adaptive follow-ups and a final debrief. |

Choose a 10-minute sprint, a 30-minute interview, or a full loop. Ask for a hint, skip, pause, switch languages, or end with a partial debrief at any time.

### Question bank

`question-bank/` contains 100 LeetCode Hot 100 questions, 15 AI adaptations, and 27 machine-learning/deep-learning questions. The single JSON bank stores weights, direction tags, oral answer points, and optional Python/C++ references. The model selects questions using the resume, target role, requested topic, and topics already covered in the session.

Python and C++ files are reference-answer attachments. They support explanations of interfaces, complexity, edge cases, and alternative implementations. The default interview is oral; compilation and execution are optional.

### Try it

- “Review my resume in English and identify the five claims most likely to be challenged.”
- “Interview me in English for an inference engineering role. Focus on batching and KV Cache.”
- “Coach me on Self-Attention one question at a time, then ask me to retry.”
- “Generate an AI-adapted question set from my RAG project, questions only.”

The debrief covers technical correctness, reasoning, complexity and boundaries, ownership and evidence, trade-offs, engineering judgment, and honesty or learning ability. It reports evidence, coverage, confidence, risks, and next practice steps. Untested dimensions are marked as not assessed, and an oral interview is never penalized for missing code.
