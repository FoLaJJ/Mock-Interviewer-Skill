# Mock Interviewer Skill

**把简历上的一句话，练到经得起下一问。**

面向 AI、机器学习、算法和软件工程岗位的高压模拟面试 Skill。它会从你的简历、项目经历和目标岗位出发，结合行业真实约束设计问题，再根据你的回答动态追问证据、个人贡献、技术细节和工程边界。题库用于面试官校准，不会把具体项目面试变成固定题单。

![Mock Interviewer 技能流程图](mock-interviewer-workflow.optimized.png)

## 中文

### 安装

把下面这句话直接发给支持 Skill 的 Agent：

> 请从 https://github.com/FoLaJJ/Mock-Interviewer-Skill 安装 Mock Interviewer Skill。

### 两种输入方式

**方式 A：提供简历文件**

你可以提供 PDF、TXT、Markdown 简历的文件路径，或者直接上传文件内容。面试官会先阅读材料，再根据你的经历开始提问。

**方式 B：直接粘贴信息**

你也可以直接粘贴个人背景、教育经历、项目经历、实习经历、技能栈、岗位描述或想练习的主题，不需要先整理成完整简历。

两种方式都支持直接指定目标岗位、面试语言、练习方式、面试时长和重点主题。没有简历时，也可以直接说“练一道 Self-Attention 口述题”或“考我 RAG 系统设计”。

### 面试语言

默认使用你最近一条消息的语言。你可以直接说“用中文面试”“用英文面试”或“English interviewer”。面试过程中也可以切换语言，当前阶段、已问问题、回答证据和评分记录都会保留。

### 五种练习方式

> **先选你要做什么，再选答案展示到什么程度。**“练习方式”和“输出格式”是两个独立维度：例如，你可以做“答题训练 + 问题与回答大纲”，也可以做“真实模拟面试 + 仅列问题”。

| 练习方式 | 适合场景 |
| --- | --- |
| **简历体检** | 找出最容易被追问的经历，指出需要准备的证据、边界和高信号问题。 |
| **问题清单** | 围绕项目、技能、岗位或指定主题生成定制问题，不主动展开答案。 |
| **答题训练** | 一次回答一道题，得到具体反馈，重答后再查看参考思路。 |
| **参考答案包** | 查看回答大纲或完整参考答案，理解假设、推理、权衡和常见错误。 |
| **真实模拟面试** | 面试官每轮只问一个问题，根据回答质量动态追问，最后进行复盘。 |

### 四种输出格式

| 输出格式 | 你会看到什么 |
| --- | --- |
| **仅列问题** | 只给面试问题，适合自己独立作答。 |
| **问题 + 回答大纲** | 每道题附核心要点，不直接展开完整答案。 |
| **问题 + 完整参考回答** | 给出结构化参考回答、边界、权衡和面试官关注点。 |
| **模拟真实面试** | 面试官逐轮提问，等待你的回答后再继续。 |

练习方式决定你要怎样训练，输出格式决定答案展示到什么程度。你可以直接用自然语言表达需求，不需要先选择编号。

### 面试会怎样进行

面试官会先理解你的材料和目标岗位；如果缺少关键背景，只会补问必要信息。问题会结合简历里的具体项目、指标、技术链路和行业约束生成，题库只提供专业校准，不作为固定问题清单。之后会优先从你的真实经历出发，追问：

- 你本人具体负责了什么，和团队其他人的边界在哪里；
- 指标的基线、测量方法、实验条件和线上验证；
- 技术方案为什么这样选，替代方案为什么没有采用；
- 系统、模型或算法在异常输入、流量变化和资源受限时如何工作；
- 你是否能区分事实、假设和暂时不知道的部分。

默认以口述和思路表达为主，不要求现场编译、运行或提交代码。只有你明确要求实现，或者面试形式确实需要时，才进入代码细节。项目题和工程题会围绕你的经历与岗位重写；固定参考答案只帮助面试官核对技术深度，不会照着模板逐题问。

你可以随时说“给我一个提示”“跳过这题”“换一个方向”“降低追问强度”“只继续提问”“不点评”“切换英文”“暂停”或“提前复盘”。

### 覆盖的练习内容

- **LeetCode Hot 100**：数据结构、算法、不变量、复杂度和边界分析。
- **机器学习与深度学习**：KMeans、KNN、线性回归、AUC、稳定 Sigmoid、Softmax、Self-Attention、多头注意力、LayerNorm、Adam、RoPE、KV Cache 等。
- **AI 工程改编题**：RAG、Agent、工具调用、推理服务、动态批处理、评测、限流、缓存和生产故障。
- **简历驱动追问**：项目深挖、春秋笔法识别、交叉面问题、系统设计和工程判断。

题库共 142 道，包含算法、机器学习/深度学习和 AI 工程题。Python 参考答案覆盖 142 道，C++ 参考答案覆盖 43 道，其余题目没有维护 C++ 参考实现；这些代码只作为可选参考，面试默认口述，不要求任何语言的代码实现。

### 面试结束会得到什么

复盘时可以选择只听建议、简短反馈或完整评分。完整复盘会给出每个已覆盖维度的分数、具体证据、覆盖率和置信度，并指出最强信号、最大风险和下一步训练建议。主要维度包括：技术正确性与原理、推理结构与表达、复杂度与边界意识、个人贡献与证据、方案权衡、工程判断、诚实性与学习能力。

没有被考察的维度会标记为“未覆盖”，不会被猜测成零分。口述题不会因为没有写代码而扣分。

### 现在就可以开始

- “我上传了简历，先做一次中文简历体检，找出最容易被追问的 5 条经历。”
- “下面是我的项目经历，请生成一套问题清单，只列问题，不要答案。”
- “用英文面试我，目标是推理工程师，进行 30 分钟真实模拟。”
- “做答题训练，一次问我一道 Self-Attention 口述题，听完后指出缺口并让我重答。”
- “我没有简历，直接考我一道 KMeans 题，先只问问题。”

## English

**Practice the follow-up your resume could invite.**

Mock Interviewer is a high-pressure interview Skill for AI, machine learning, algorithms, and software engineering roles. It uses your resume, project history, target role, and answers to ask focused questions about evidence, ownership, technical depth, trade-offs, and engineering boundaries.

### Installation

Send this message to an Agent that supports Skills:

> Please install the Mock Interviewer Skill from https://github.com/FoLaJJ/Mock-Interviewer-Skill.

### Two ways to provide input

**Option A: Provide a resume file**

Provide a PDF, TXT, or Markdown resume path, or upload the file content. The interviewer reads it first and then starts from your actual experience.

**Option B: Paste the information directly**

Paste your background, education, projects, internships, skills, job description, or a topic you want to practice. You do not need to prepare a complete resume first.

Both options support a target role, interview language, practice mode, duration, and focus topic. You can also start without a resume by saying, “Ask me an oral Self-Attention question” or “Interview me on RAG system design.”

### Interview language

The default language follows your latest message. Say “用中文面试”, “用英文面试”, or “English interviewer” to choose explicitly. You can switch languages during the same interview without losing the current phase, questions, evidence, or scoring record.

### Five practice modes

| Practice mode | Best for |
| --- | --- |
| **Resume review** | Find the claims most likely to be challenged and prepare evidence, boundaries, and high-signal questions. |
| **Question set** | Generate tailored questions by project, skill, role, or topic without expanding the answers. |
| **Answer coaching** | Answer one question, receive focused feedback, retry, and then see the reference approach. |
| **Reference answer pack** | Study outlines or complete answers with assumptions, reasoning, trade-offs, and common mistakes. |
| **Live interview** | Take one question per turn with adaptive follow-ups and a final debrief. |

### Four output formats

> **Practice mode and output format are independent choices.** The mode defines the activity; the format defines how much answer guidance is shown. For example, you can combine answer coaching with an outline, or run a live interview with questions only.

| Output format | What you receive |
| --- | --- |
| **Questions only** | Interview questions for independent practice. |
| **Questions + outline** | Core answer points without revealing the complete answer. |
| **Questions + full reference answers** | Structured answers, boundaries, trade-offs, and interviewer focus points. |
| **Live interview** | One question at a time, with the next turn based on your answer. |

The practice mode controls how you train; the output format controls how much answer guidance is shown. You can describe your goal naturally without choosing a number first.

### How the interview works

The interviewer first understands your material and target role, asking only for missing context when necessary. Questions are derived from your specific projects, metrics, technical decisions, and real industry constraints. Reference questions calibrate technical depth; they are not a fixed script. It then starts from your actual experience and probes:

- what you personally owned and where the team boundary was;
- the baseline, measurement method, experimental conditions, and online validation behind a metric;
- why a design was chosen and what alternatives were rejected;
- how a model, system, or algorithm behaves under bad inputs, changing traffic, and resource limits;
- whether you can separate facts, assumptions, and unknowns.

The default interview is oral and reasoning-first. You are not required to compile, run, or submit code. Coding details appear only when you request implementation or the interview format requires them. Project and engineering questions are rewritten around your experience and role; reference answers calibrate the interviewer rather than dictate a script.

You can say “give me a hint”, “skip this question”, “change the topic”, “reduce the follow-up pressure”, “only ask the next question”, “no commentary”, “switch to Chinese”, “pause”, or “debrief now” at any time.

### Practice coverage

- **LeetCode Hot 100**: data structures, algorithms, invariants, complexity, and edge cases.
- **Machine learning and deep learning**: KMeans, KNN, linear regression, AUC, numerically stable Sigmoid, Softmax, Self-Attention, multi-head attention, LayerNorm, Adam, RoPE, and KV Cache.
- **AI engineering adaptations**: RAG, agents, tool calling, inference services, dynamic batching, evaluation, rate limiting, caching, and production failures.
- **Resume-driven follow-ups**: project deep dives, inflated wording checks, cross-functional interviews, system design, and engineering judgment.

The bank contains 142 algorithm, machine-learning/deep-learning, and AI-engineering questions. Python references cover all 142 questions; C++ references cover 43, while the remaining questions have no maintained C++ implementation. Code is optional reference material, and interviews are oral by default.

### What the debrief includes

You can ask for suggestions only, brief feedback, or a full scored debrief. A full debrief gives a score for each assessed dimension, the evidence behind it, coverage, and confidence. It highlights your strongest signal, largest risk, and next practice steps. Dimensions include technical correctness and principles, reasoning and communication, complexity and boundaries, ownership and evidence, trade-offs, engineering judgment, and honesty or learning ability.

Untested dimensions are marked as not assessed rather than guessed as zero. Oral answers are not penalized for missing code.

### Start now

- “I uploaded my resume. Review it in Chinese and identify the five claims most likely to be challenged.”
- “Here is my project history. Generate a question set, questions only.”
- “Interview me in English for an inference engineering role in a 30-minute live interview.”
- “Coach me on Self-Attention one question at a time, point out the gaps, and ask me to retry.”
- “I do not have a resume. Ask me one KMeans question, questions only for now.”
