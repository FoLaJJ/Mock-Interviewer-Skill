# 方向关键词与简历触发规则

这些关键词用于从简历和岗位描述中选择题库方向。关键词是触发器，不是事实证明。命中后必须回到简历原句，围绕具体项目、指标或技术链路提问。

## 岗位方向

| 方向标签 | 常见关键词 | 优先考察 |
| --- | --- | --- |
| `ai_application` | Agent、RAG、检索增强、向量库、Prompt、Function Calling、工具调用、多模型、工作流 | 检索质量、上下文、工具失败、评测、安全边界、线上成本 |
| `inference_system` | 推理、部署、vLLM、TensorRT、TensorRT-LLM、量化、INT8、INT4、CUDA、Triton、KV Cache、batch | 延迟、吞吐、显存、调度、并发、长尾、降级 |
| `training_research` | 预训练、SFT、RLHF、DPO、LoRA、DeepSpeed、Megatron、消融、Scaling Law | 数据、损失、优化器、实验设计、复现、结论边界 |
| `ml_engineering` | 特征、训练流水线、模型服务、A/B、样本、标签、监控、漂移 | 数据质量、泄漏、指标、部署、监控、回滚 |
| `software_engineering` | 微服务、缓存、数据库、并发、消息队列、分布式、接口、测试 | 正确性、容量、故障、事务、可观测性、边界 |
| `algorithm` | 算法、竞赛、ACM、LeetCode、数据结构、复杂度 | 不变量、复杂度、边界、证明、实现质量 |

## 技术触发词

| 简历词 | 题库方向 |
| --- | --- |
| KMeans、聚类、无监督 | `ml:kmeans` |
| KNN、近邻、相似度 | `ml:knn` |
| 回归、预测、拟合 | `ml:linear_regression`、`ml:logistic_regression` |
| AUC、ROC、排序、二分类 | `ml:auc` |
| Softmax、交叉熵、多分类 | `ml:softmax` |
| Sigmoid、溢出、数值稳定 | `ml:stable_sigmoid` |
| Attention、Self-Attention、Transformer | `ml:self_attention` |
| Multi-Head、MHA、头 | `ml:multi_head_attention` |
| RoPE、位置编码、长上下文 | `ml:position_encoding` |
| LoRA、微调、参数高效 | `ml:lora` |
| RAG、召回、重排、向量检索 | `ai:rag` |
| Agent、工具、工作流、函数调用 | `ai:agent_tool` |
| 量化、推理、显存、吞吐 | `ai:inference` |
| 评测、基准、准确率、提升 | `ai:evaluation` |
| 缓存、并发、队列、服务 | `software:production`、`leetcode:design` |

## 春秋笔法触发词

| 表述 | 需要核实的内容 |
| --- | --- |
| 参与、协助、负责部分 | 团队规模、本人交付物、接口、关键决策和可独立复现的部分 |
| 主导、设计、搭建 | 约束、替代方案、否决理由、上线或验收标准 |
| 优化、提升、加速 | 基线、负载、硬件、测量方式、长尾指标和线上结果 |
| 准确率达到、效果显著 | 任务定义、数据切分、泄漏风险、类别分布和重复实验 |
| 高并发、大规模、海量 | QPS、峰值、数据量、单机配置、瓶颈、压测和容量边界 |
| 从 0 到 1、落地、生产可用 | 第一个版本、失败方案、灰度、监控、回滚、成本和故障处理 |
| 熟悉、掌握、精通 | 让候选人用该知识解决一个短问题，再决定深度 |

命中春秋笔法时不直接判定候选人夸大。先要求候选人把抽象词还原成输入、输出、约束、过程、证据和边界。如果答案仍然停留在集体成果或漂亮指标，就连续追问个人贡献和验证方法。
