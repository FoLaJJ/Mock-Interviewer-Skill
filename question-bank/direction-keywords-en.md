# Resume and Role Signal Index

These terms route questions. They are triggers, not proof of experience. After a match, return to the exact resume sentence and ask for ownership, mechanism, evidence, and limits.

## Role directions

| Tag | Common signals | Priorities |
| --- | --- | --- |
| `ai_application` | Agent, RAG, vector database, Prompt, tool calling, workflow, multi-model | retrieval, context, tool failure, evaluation, security, cost |
| `inference_system` | serving, vLLM, TensorRT, quantization, CUDA, Triton, KV Cache, batching | latency, throughput, memory, scheduling, tail behavior, fallback |
| `training_research` | pretraining, SFT, RLHF, DPO, LoRA, DeepSpeed, ablation, scaling | data, loss, optimization, experiment design, reproducibility, metric limits |
| `ml_engineering` | features, training pipeline, model service, A/B, labels, monitoring, drift | data quality, leakage, metrics, deployment, monitoring, rollback |
| `software_engineering` | microservices, cache, database, concurrency, queue, distributed systems | correctness, capacity, failure handling, transactions, observability |
| `algorithm` | algorithms, contests, ACM, LeetCode, data structures, complexity | invariants, proof, complexity, boundaries, implementation |

## Technical signals

| Resume signal | Route |
| --- | --- |
| KMeans, clustering, unsupervised | `ml:kmeans` |
| KNN, nearest neighbor, similarity | `ml:knn` |
| regression, prediction, fitting | `ml:linear_regression`, `ml:logistic_regression` |
| AUC, ROC, ranking, binary classification | `ml:auc` |
| Softmax, cross-entropy, multiclass | `ml:softmax` |
| Sigmoid, overflow, numerical stability | `ml:stable_sigmoid` |
| Attention, Self-Attention, Transformer | `ml:self_attention` |
| Multi-Head, MHA | `ml:multi_head_attention` |
| RoPE, positional encoding, long context | `ml:position_encoding`, `ml:rope` |
| LoRA, fine-tuning, parameter efficient tuning | `ml:lora` |
| RAG, retrieval, reranking, vector search | `ai:rag` |
| Agent, tool, workflow, function calling | `ai:agent_tool` |
| quantization, inference, memory, throughput | `ai:inference` |
| evaluation, benchmark, accuracy, improvement | `ai:evaluation` |
| cache, concurrency, queue, service | `software:production`, `leetcode:design` |

## Vague resume claims to verify

| Wording | Ask for |
| --- | --- |
| contributed, assisted, owned a part | team size, deliverable, interface, decisions, reproducible scope |
| led, designed, built | constraints, rejected alternative, acceptance or launch condition |
| optimized, improved, accelerated | baseline, workload, hardware, measurement method, tail metrics, production result |
| accuracy reached, significant effect | task definition, split, leakage risk, class balance, repeated runs, business metric |
| high concurrency, large scale | QPS, peak, data volume, machine size, bottleneck, load test, capacity limit |
| from zero to one, production ready | first working version, failed approach, rollout, monitoring, rollback, cost, recovery |
| familiar with, proficient in, expert in | a short constrained problem, then decide whether deeper probing is justified |

Do not label a candidate dishonest from a keyword. Turn the wording into a testable question. If the answer stays at team-level achievements or polished metrics, narrow the follow-up to personal ownership and the measurement method.
