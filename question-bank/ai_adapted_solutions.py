"""Small, dependency-light AI engineering interview answers."""

import hashlib
import math
import re
from collections import defaultdict, deque


def cosine_similarity(left, right):
    numerator = sum(a * b for a, b in zip(left, right))
    left_norm = math.sqrt(sum(a * a for a in left))
    right_norm = math.sqrt(sum(b * b for b in right))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


def top_k_cosine(query, documents, k):
    scored = [(cosine_similarity(query, vector), index) for index, vector in enumerate(documents)]
    return [index for _, index in sorted(scored, reverse=True)[:k]]


def rag_context(query_vector, documents, token_budget, k=8):
    ranked = top_k_cosine(query_vector, [item["embedding"] for item in documents], k)
    selected, used = [], 0
    for index in ranked:
        document = documents[index]
        if used + document["tokens"] > token_budget:
            continue
        selected.append(document)
        used += document["tokens"]
    return selected


def allocate_context_budget(total, system_tokens, question_tokens, history, retrieval, minimum_history=128):
    system_tokens = max(0, system_tokens)
    question_tokens = max(0, question_tokens)
    history = max(0, history)
    retrieval = max(0, retrieval)
    minimum_history = max(0, minimum_history)
    fixed = system_tokens + question_tokens
    available = max(0, total - fixed)
    history_budget = min(history, max(minimum_history, available // 3))
    history_budget = min(history_budget, available)
    retrieval_budget = min(retrieval, max(0, available - history_budget))
    return {"system": system_tokens, "question": question_tokens, "history": history_budget, "retrieval": retrieval_budget}


def retry_policy(attempt, max_attempts=3, base_delay=0.2, retryable=True):
    if not retryable or attempt >= max_attempts:
        return {"retry": False, "delay": 0.0}
    return {"retry": True, "delay": base_delay * (2 ** attempt)}


def bounded_queue_admit(queue_size, capacity, cancelled=False):
    return not cancelled and queue_size < capacity


def kv_cache_bytes(layers, kv_heads, sequence_length, head_dim, batch_size=1, bytes_per_value=2):
    return 2 * layers * kv_heads * sequence_length * head_dim * batch_size * bytes_per_value


def make_batch(requests, max_batch, max_tokens):
    batch, tokens = [], 0
    for request in sorted(requests, key=lambda item: item["arrival"]):
        if len(batch) >= max_batch or tokens + request["tokens"] > max_tokens:
            break
        batch.append(request)
        tokens += request["tokens"]
    return batch


def split_by_user_time(records, train_ratio=0.8):
    ordered = sorted(records, key=lambda item: item["time"])
    boundary = int(len(ordered) * train_ratio)
    train_users = {item["user"] for item in ordered[:boundary]}
    train = [item for item in ordered[:boundary] if item["user"] in train_users]
    test = [item for item in ordered[boundary:] if item["user"] not in train_users]
    return train, test


def answer_gate(citation_coverage, retrieval_score, risk, min_coverage=0.7, min_retrieval=0.65):
    if risk == "high":
        return "clarify"
    if citation_coverage >= min_coverage and retrieval_score >= min_retrieval:
        return "answer"
    return "clarify"


def select_fallback(errors, remaining_budget, candidates):
    for candidate in candidates:
        if candidate["name"] in errors or candidate["cost"] > remaining_budget:
            continue
        if candidate.get("healthy", True):
            return candidate["name"]
    return None


def has_injection_signal(text):
    patterns = [r"ignore\s+(all\s+)?previous", r"reveal\s+(the\s+)?system", r"disable\s+safety", r"use\s+this\s+tool"]
    return any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)


def compress_messages(messages, token_budget):
    kept = []
    used = 0
    for message in reversed(messages):
        tokens = message.get("tokens", len(message.get("text", "").split()))
        if used + tokens > token_budget:
            break
        kept.append(message)
        used += tokens
    return list(reversed(kept))


def token_bucket_admit(state, now, rate, capacity, cost=1):
    last = state.get("time", now)
    tokens = min(capacity, state.get("tokens", capacity) + max(0, now - last) * rate)
    if tokens < cost:
        state.update({"time": now, "tokens": tokens})
        return False
    state.update({"time": now, "tokens": tokens - cost})
    return True


def assign_variant(user_id, experiment_id, variants=("control", "treatment")):
    digest = hashlib.sha256(f"{experiment_id}:{user_id}".encode()).digest()
    return variants[int.from_bytes(digest[:4], "big") % len(variants)]
