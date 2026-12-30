# 题库目录

本目录只维护可复用题目、参考实现、简历信号索引和评分标准。`../SKILL.md` 负责面试过程与交互约束；不要在这里复制完整面试流程。回答题目默认口述，代码文件只在用户要求实现、需要参考答案或复盘时使用。

## 文件地图

| 文件 | 用途 | 覆盖与限制 |
| --- | --- | --- |
| `leetcode_hot100_manifest.json` | Hot 100 的 100 条题目元数据、标签、权重和实现键 | Python 100/100；C++ 覆盖情况按 `cpp_covered` 标记 |
| `leetcode_hot100_questions.md` | 中文题目目录 | 题目索引，不是逐题完整解答 |
| `leetcode_hot100_questions-en.md` | English question index | 与中文目录保持相同题目集合 |
| `leetcode_hot100_python.py` | Hot 100 Python 函数参考实现 | 标准库优先；需逐题核对 manifest |
| `leetcode_hot100_cpp.cpp` | Hot 100 C++ STL 参考实现 | 当前仅部分覆盖；以 manifest 为准 |
| `leetcode_hot100_acm.md` | ACM 输入输出约定与示例 | 当前有两数之和完整程序和会议室 II 题面；不是 100 题完整 ACM 解答集 |
| `leetcode_hot100_acm_python.py`, `leetcode_hot100_acm_cpp.cpp` | ACM 示例入口 | 当前实现两数之和示例 |
| `ml_manifest.json`, `ml_questions.md`, `ml_questions-en.md` | 27 道 ML/DL 题目、权重、重点与答案索引 | Python 27/27；C++ 覆盖状态以 `cpp_covered` 为准 |
| `ml_solutions.py`, `ml_solutions.cpp` | ML/DL 参考实现 | Python 使用 NumPy；C++ 使用 STL/标准数学函数 |
| `ai_adapted_manifest.json`, `ai_adapted_questions.md`, `ai_adapted_questions-en.md` | 15 道 AI 工程改编题 | Python 15/15；C++ 覆盖状态以 `cpp_covered` 为准 |
| `ai_adapted_solutions.py`, `ai_adapted_solutions.cpp` | AI 改编题参考实现 | 系统题接受口述设计；这些实现是局部算法辅助，不等于完整生产系统 |
| `direction-keywords.md`, `direction-keywords-en.md` | 中英文岗位/技术词和简历措辞触发规则 | 按面试语言选择对应文件；两份规则保持同一结构 |
| `scoring-rubric.md`, `scoring-rubric-en.md` | 中英文评分标准与示例 | 按面试语言选择对应文件；两份规则使用同一维度和权重 |

`solution_key` 指向 Python 可调用对象，`cpp_solution_key` 指向 C++ 可调用对象。缺少 C++ 代码时，`cpp_covered` 必须为 `false`；不得向候选人承诺不存在的实现。

## 题型与抽题

题型分为 LeetCode Hot 100 函数题、Hot 100 的 ACM 输入输出改编、AI 改编题、ML/DL 题，以及简历派生的项目深挖/场景题。面试默认先口述建模与解题思路。只有用户或明确的面试形式要求时才现场写代码；ACM 只描述完整程序的输入输出格式，不代表面试默认必须手写完整程序或运行代码。

固定答案题的 `weight` 取 1–5。先按用户指定题型、岗位和简历方向筛选，再结合题目权重、简历直接命中和未覆盖主题抽样；每场不重复同一道题。权重用于选题频率，不是评分权重。KMeans、Softmax、稳定 Sigmoid、Self-Attention 和 Multi-Head Attention 为 ML 高频题，权重 5；其他题保持被覆盖的机会。

语言约定：Hot 100 Python 用标准库；ML Python 默认 NumPy；C++ 默认 STL。manifest 记录每题的语言实现可用性。口述题不要求候选人复述参考代码。

## 参考答案怎么用

真实模拟时先提问，候选人尝试之后再按需打开答案。参考答案用来校准概念、复杂度和边界，允许其他正确方案。对无代码的答案评估推理质量；只有真实进行实现时才评价代码质量或测试覆盖。
