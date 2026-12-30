# 机器学习与深度学习题库

每道题都可以采用“先口述，再 NumPy 手写，最后追问边界”的方式。权重用于抽题，不代表题目价值。权重 5 的题会更常出现，权重 1 的题通过覆盖补偿仍会进入完整流程。

| ID | 题目 | 权重 | 面试官必须听到的点 | 常见追问 |
| --- | --- | ---: | --- | --- |
| `ml-kmeans` | 实现 KMeans | 5 | 分配、更新、收敛、空簇、初始化 | k-means++、局部最优、距离尺度 |
| `ml-knn` | 实现 KNN | 3 | 距离、投票、k、特征缩放 | 高维、类别不均衡、加权投票 |
| `ml-linear-regression` | 线性回归 | 4 | 目标函数、梯度、正规方程、正则化 | 奇异矩阵、学习率、标准化 |
| `ml-logistic-regression` | 逻辑回归 | 3 | sigmoid、交叉熵梯度、阈值 | 类别不平衡、校准、正则化 |
| `ml-stable-sigmoid` | 数值稳定 Sigmoid | 5 | 按正负分支避免 `exp` 溢出 | 梯度饱和、float16 |
| `ml-softmax` | 数值稳定 Softmax | 5 | 减最大值、批量维度、log-sum-exp | 交叉熵合并、mask、溢出 |
| `ml-auc` | ROC-AUC | 4 | 排序、正负样本对、tie | PR-AUC、排序不变性、采样 |
| `ml-precision-recall` | Precision / Recall / F1 | 3 | 混淆矩阵、阈值、代价 | 业务阈值、macro/micro |
| `ml-pca` | PCA | 2 | 中心化、协方差或 SVD、方差 | 数据泄漏、白化、维度选择 |
| `ml-regularization` | L1 / L2 | 2 | 目标函数和梯度、稀疏性 | Elastic Net、weight decay |
| `ml-batchnorm` | BatchNorm | 2 | 训练统计量、running statistics、推理 | 小 batch、分布式同步 |
| `ml-layernorm` | LayerNorm | 3 | 归一化维度、逐样本统计 | Transformer、Pre-LN / Post-LN |
| `ml-dropout` | Dropout | 1 | inverted dropout、训练和推理 | 与 ensemble 的关系 |
| `ml-backprop` | 两层网络反传 | 3 | shape、链式法则、ReLU、交叉熵 | 梯度检查、广播 |
| `ml-adam` | Adam | 3 | 一阶二阶矩、偏置修正、epsilon | AdamW、学习率、weight decay |
| `ml-self-attention` | Self-Attention | 5 | QKᵀ、缩放、mask、Softmax、V | O(L²)、causal mask、KV cache |
| `ml-multi-head-attention` | Multi-Head Attention | 5 | head 拆分、并行、拼接、投影 | MQA / GQA、维度、计算量 |
| `ml-position-encoding` | 正弦位置编码 | 2 | 不同频率正余弦、维度 | 长度外推、绝对位置 |
| `ml-rope` | RoPE | 2 | 偶奇维旋转、位置角度 | 相对位置、NTK scaling |
| `ml-transformer-block` | Transformer Block | 3 | 残差、归一化、Attention、MLP | Pre-LN、激活、训练稳定性 |
| `ml-contrastive-loss` | InfoNCE | 2 | 温度、正负样本、归一化 | false negative、batch 大小 |
| `ml-calibration` | 概率校准 | 1 | reliability、ECE、温度缩放 | 排序指标与概率含义 |
| `ml-data-leakage` | 数据泄漏识别 | 4 | 时间切分、用户切分、特征生成时点 | 线上离线差异 |
| `ml-class-imbalance` | 类别不均衡 | 2 | 重采样、权重、阈值、PR-AUC | 业务代价、概率校准 |
| `ml-gradient-check` | 梯度检查 | 1 | 中心差分、epsilon、非光滑点 | 相对误差、浮点精度 |
| `ml-lora` | LoRA | 2 | 冻结主矩阵、低秩增量、缩放 | rank、合并、推理开销 |
| `ml-kv-cache` | KV Cache 显存估算 | 3 | K/V 两份、层数、KV head、序列长度、dtype | MQA/GQA、prefill/decode |

## 参考回答统一要求

候选人回答每道手写题时，应先说明输入输出和 shape，再给核心公式或不变量，最后说明复杂度和边界。Python 参考实现位于 `ml_solutions.py`，C++ 参考实现位于 `ml_solutions.cpp`。

### 高频题的答案核对点

**KMeans** 要说明每轮把样本分到最近中心，再用簇内均值更新中心。空簇要重新初始化或保留旧中心。停止条件可以是标签不变、中心移动小于阈值或达到最大轮数。标准实现的单轮复杂度约为 `O(nkd)`。

**Softmax** 必须先减去每行最大值，再指数化和归一化。交叉熵可以直接使用 `logsumexp(logits) - target_logit`，避免先生成极小概率。面试官应追问 batch 维度和 padding mask。

**稳定 Sigmoid** 对非负数使用 `1 / (1 + exp(-x))`，对负数先计算 `exp(x)` 再除以 `1 + exp(x)`。这样避免对大负数计算 `exp(-x)` 溢出。极端输入仍可能梯度饱和，这是优化问题，不是实现错误。

**Self-Attention** 要说明 `Attention(Q,K,V) = softmax(QKᵀ / sqrt(d_k) + mask)V`。缩放用于控制点积方差，mask 需要在 Softmax 前加负无穷。序列长度为 L 时注意力矩阵带来 `O(L²)` 的时间或显存压力。

**Multi-Head Attention** 先把模型维度拆成多个 head，在每个 head 上独立计算注意力，再拼接并经过输出投影。候选人需要检查 `d_model = num_heads × head_dim`，并解释不同 head 可以学习不同关系。

**AUC** 可以解释为随机抽取一个正样本和一个负样本时，正样本得分更高的概率。实现时应处理 ties，且只有一类样本时不能定义 ROC-AUC。类别极不平衡时需要讨论 PR-AUC。

**KV Cache** 的字节数约为 `2 × layers × batch × sequence_length × kv_heads × head_dim × bytes_per_value`。其中 2 表示 K 和 V。GQA 或 MQA 通过减少 KV head 降低缓存占用，decode 阶段受缓存读写和带宽影响明显。
