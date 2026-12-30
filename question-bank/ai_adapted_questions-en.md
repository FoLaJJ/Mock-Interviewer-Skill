# AI-Adapted Question Bank

These questions place algorithms inside RAG, Agent, inference, evaluation, and production constraints. Start with the decision and failure modes; implementation is optional.

| ID | Weight | Question | Main signal |
| --- | ---: | --- | --- |
| `ai-rag-retrieval` | 5 | Select context under a token budget | retrieval, ranking, budget |
| `ai-context-budget` | 4 | Allocate a context budget | priorities, long context, state loss |
| `ai-tool-retry` | 4 | Design tool retries and idempotency | reliability, timeout, duplicate side effects |
| `ai-semantic-cache` | 3 | Design a thresholded semantic cache | similarity, TTL, false reuse, tenant isolation |
| `ai-stream-backpressure` | 3 | Handle streaming output and slow clients | backpressure, cancellation, resource release |
| `ai-kv-memory` | 5 | Estimate request KV Cache memory | inference memory, MQA/GQA, long context |
| `ai-batch-scheduler` | 4 | Design dynamic batching | throughput, SLO, long/short request interference |
| `ai-eval-split` | 3 | Split a generative evaluation set | leakage, user/time/template deduplication |
| `ai-hallucination-gate` | 3 | Gate answers by evidence and risk | citations, refusal, high-risk behavior |
| `ai-model-fallback` | 4 | Design multi-model fallback | error classification, budget, quality degradation |
| `ai-prompt-injection` | 3 | Detect prompt injection and tool escalation | trust boundaries, retrieval content, parameter validation |
| `ai-token-truncation` | 4 | Compress long-session state | task state, conflicts, recoverability |
| `ai-embedding-search` | 4 | Implement cosine Top-K search | normalization, zero vectors, index choice |
| `ai-rate-limit` | 3 | Implement tenant rate limiting | token bucket, fairness, clock behavior |
| `ai-ab-evaluation` | 2 | Design online A/B evaluation | assignment, repeated exposure, significance, guardrails |

The Python and C++ files contain supporting algorithms. The full system-design judgment stays in the oral discussion, especially constraints, observability, failure handling, and metric choice.
