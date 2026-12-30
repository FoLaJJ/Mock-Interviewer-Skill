# 题库目录

题库已经合并为一个主数据文件，避免模型在多个索引、题目 Markdown 和代码文件之间来回跳转。

## 文件

| 文件 | 用途 |
| --- | --- |
| question_bank.json | 唯一题库文件，包含 142 道题目的题面、类型、标签、权重、口述参考答案、Python 参考答案和 C++ 参考答案 |
| query_question.py | 按 ID、标题、关键词、标签或题型检索题目；默认只返回题面和答案摘要，使用 --include-code 才展开代码 |
| direction-keywords.md | 岗位方向、技术关键词和简历措辞核查规则 |
| scoring-rubric.md | 面试评分维度、权重、计算方式和示例 |

## 题目数量

- LeetCode Hot 100：100 道
- 机器学习与深度学习：27 道
- AI 工程改编题：15 道
- 总计：142 道

## 检索示例

`python question-bank/query_question.py --id 1`

`python question-bank/query_question.py "self attention"`

`python question-bank/query_question.py --type machine_learning --tag attention`

`python question-bank/query_question.py "RAG" --include-code`

检索脚本只负责缩小上下文范围，不负责替大模型决定最终题目。抽题仍由模型结合题目 weight、tags、focus、简历、岗位和本场已覆盖主题决定，并避免同一会话重复。

## 参考答案定位

每道题都包含 oral_answer，用于口述面试时校准核心思路、复杂度、边界和追问方向。python_reference 与 cpp_reference 是可选参考答案附件，用于需要展示实现时辅助讲解；默认不要求编译、运行、提交或逐字复现。

题库统一使用中文维护。用户要求英文面试时，模型直接将题面、追问和参考答案自然翻译成英文，不再维护一套重复英文题库。
