# 题库目录

题库使用一个 JSON 文件作为唯一数据源，检索脚本只负责按条件缩小上下文范围，最终题目仍由模型结合简历、岗位和当前会话选择。

## 文件

| 文件 | 用途 |
| --- | --- |
| `question_bank.json` | 142 道题目的统一数据文件。 |
| `query_question.py` | 按题号、标题、关键词、标签或题型检索题目；默认只返回题面和口述参考答案。 |
| `direction-keywords.md` | 岗位方向、技术关键词和简历措辞核查规则。 |
| `scoring-rubric.md` | 面试评分维度、权重、计算方式和示例。 |

## 题目数量

- LeetCode Hot 100：100 道
- 机器学习与深度学习：27 道
- AI 工程改编题：15 道
- 总计：142 道

## 统一字段约束

每个题目都必须包含以下字段：

| 字段 | 类型 | 约束 |
| --- | --- | --- |
| `id` | 字符串或整数 | 题目唯一标识。 |
| `type` | 字符串 | 只能是 `leetcode_hot100`、`machine_learning` 或 `ai_adapted`。 |
| `title` | 字符串 | 中文题目名称。 |
| `slug` | 字符串 | 稳定的英文或 ASCII 标识，供消费者检索和展示。 |
| `difficulty` | 字符串 | 只能是 `Easy`、`Medium` 或 `Hard`。 |
| `category` | 字符串 | 题目所属的算法、机器学习或工程类别。 |
| `tags` | 字符串数组 | 用于方向匹配和标签检索。 |
| `weight` | 正整数 | 只表示出题倾向，不表示评分。 |
| `prompt` | 字符串 | 面试官可以直接使用的题面和作答要求。 |
| `oral_answer` | 字符串 | 口述参考答案，包含核心思路、正确性或公式、复杂度、边界、常见错误和追问方向。 |
| `python_reference` | 字符串 | Python 参考实现，所有题目都有该字段。 |
| `cpp_reference` | 字符串或 `null` | C++ 参考实现；`null` 表示当前没有维护该题的 C++ 参考答案，消费者必须允许该值为空。 |

JSON 顶层的 `schema` 字段记录机器可读的字段约束。新增题目时应同时满足 `schema.item_required_fields` 和允许值限制，不能依赖某一类题目字段缺失来判断题型。

## 检索

    python question-bank/query_question.py --id 1
    python question-bank/query_question.py "self attention"
    python question-bank/query_question.py --type machine_learning --tag Attention
    python question-bank/query_question.py "RAG" --include-code

`--limit` 必须是正整数。标签检索不区分大小写，也会忽略空格和标点差异，例如 `attention` 和 `Attention` 等价。

检索脚本不负责随机抽题、不替模型判断简历匹配度，也不把 `weight` 机械地当成评分。模型应优先使用简历和岗位相关题目，再用权重补充覆盖，并避免同一会话重复。

## 参考答案定位

`oral_answer` 是口述面试的校准依据，面试官应先听候选人解释，再根据缺口追问。Python 和 C++ 字段只用于候选人明确要求实现、讨论接口或比较写法时辅助说明；默认面试不要求编译、运行、提交或逐字复现代码。

题库统一使用中文维护。英文面试时，模型将题面、追问和参考答案自然翻译为英文，不额外维护重复题库。
