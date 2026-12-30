"""Machine-learning interview reference implementations.

The functions are intentionally small and explicit. They are interview answers,
not production training code. NumPy is the only high-level dependency.
"""

import math
from typing import Iterable, Tuple

import numpy as np


def stable_sigmoid(x):
    x = np.asarray(x, dtype=float)
    positive = x >= 0
    out = np.empty_like(x)
    out[positive] = 1.0 / (1.0 + np.exp(-x[positive]))
    exp_x = np.exp(x[~positive])
    out[~positive] = exp_x / (1.0 + exp_x)
    return out


def stable_softmax(x, axis=-1):
    x = np.asarray(x, dtype=float)
    maximum = np.max(x, axis=axis, keepdims=True)
    all_masked = np.isneginf(maximum)
    has_positive_infinity = np.isposinf(maximum)
    safe_maximum = np.where(np.isfinite(maximum), maximum, 0.0)
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        exp_x = np.exp(x - safe_maximum)
        denominator = np.sum(exp_x, axis=axis, keepdims=True)
        result = np.divide(exp_x, denominator, out=np.zeros_like(exp_x), where=denominator != 0)
    positive_infinity = np.isposinf(x)
    positive_count = np.sum(positive_infinity, axis=axis, keepdims=True)
    positive_result = np.divide(positive_infinity.astype(float), positive_count, out=np.zeros_like(exp_x), where=positive_count != 0)
    result = np.where(has_positive_infinity, positive_result, result)
    return np.where(all_masked, 0.0, result)


def kmeans(x, k, iterations=100, seed=0):
    x = np.asarray(x, dtype=float)
    if k <= 0 or k > len(x):
        raise ValueError("k must be in [1, len(x)]")
    rng = np.random.default_rng(seed)
    centers = x[rng.choice(len(x), size=k, replace=False)].copy()
    labels = np.zeros(len(x), dtype=int)
    for _ in range(iterations):
        distances = ((x[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
        new_labels = distances.argmin(axis=1)
        new_centers = centers.copy()
        for cluster in range(k):
            members = x[new_labels == cluster]
            if len(members):
                new_centers[cluster] = members.mean(axis=0)
            else:
                new_centers[cluster] = x[rng.integers(len(x))]
        if np.array_equal(new_labels, labels) and np.allclose(new_centers, centers):
            labels, centers = new_labels, new_centers
            break
        labels, centers = new_labels, new_centers
    return labels, centers


def knn_predict(x_train, y_train, x_query, k=3):
    x_train = np.asarray(x_train, dtype=float)
    x_query = np.asarray(x_query, dtype=float)
    y_train = np.asarray(y_train)
    predictions = []
    for point in x_query:
        distances = np.linalg.norm(x_train - point, axis=1)
        nearest = np.argsort(distances)[:k]
        labels, counts = np.unique(y_train[nearest], return_counts=True)
        predictions.append(labels[counts.argmax()])
    return np.asarray(predictions)


def linear_regression_gd(x, y, learning_rate=1e-2, steps=1000, l2=0.0):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float).reshape(-1)
    x_bias = np.c_[np.ones(len(x)), x]
    theta = np.zeros(x_bias.shape[1])
    for _ in range(steps):
        error = x_bias @ theta - y
        gradient = x_bias.T @ error / len(x_bias)
        gradient[1:] += l2 * theta[1:]
        theta -= learning_rate * gradient
    return theta


def logistic_regression_gd(x, y, learning_rate=0.1, steps=1000, l2=0.0):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float).reshape(-1)
    x_bias = np.c_[np.ones(len(x)), x]
    theta = np.zeros(x_bias.shape[1])
    for _ in range(steps):
        probability = stable_sigmoid(x_bias @ theta)
        gradient = x_bias.T @ (probability - y) / len(x_bias)
        gradient[1:] += l2 * theta[1:]
        theta -= learning_rate * gradient
    return theta


def binary_cross_entropy_from_logits(logits, labels):
    logits = np.asarray(logits, dtype=float)
    labels = np.asarray(labels, dtype=float)
    return np.mean(np.maximum(logits, 0) - logits * labels + np.log1p(np.exp(-np.abs(logits))))


def roc_auc(y_true, scores):
    y_true = np.asarray(y_true)
    scores = np.asarray(scores)
    positives = scores[y_true == 1]
    negatives = scores[y_true == 0]
    if len(positives) == 0 or len(negatives) == 0:
        raise ValueError("AUC needs both positive and negative samples")
    wins = (positives[:, None] > negatives[None, :]).sum()
    ties = (positives[:, None] == negatives[None, :]).sum()
    return (wins + 0.5 * ties) / (len(positives) * len(negatives))


def classification_metrics(y_true, y_pred):
    y_true = np.asarray(y_true).astype(bool)
    y_pred = np.asarray(y_pred).astype(bool)
    tp = np.sum(y_true & y_pred)
    fp = np.sum(~y_true & y_pred)
    fn = np.sum(y_true & ~y_pred)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}


def pca(x, n_components):
    x = np.asarray(x, dtype=float)
    centered = x - x.mean(axis=0, keepdims=True)
    _, singular_values, vt = np.linalg.svd(centered, full_matrices=False)
    components = vt[:n_components]
    projected = centered @ components.T
    explained = singular_values[:n_components] ** 2 / np.sum(singular_values ** 2)
    return projected, components, explained


def regularized_gradient(w, x, y, l1=0.0, l2=0.0):
    w = np.asarray(w, dtype=float)
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    residual = x @ w - y
    gradient = x.T @ residual / len(x)
    gradient += l2 * w + l1 * np.sign(w)
    return gradient


def batch_norm(x, gamma, beta, running_mean=None, running_var=None, training=True, momentum=0.1, eps=1e-5):
    x = np.asarray(x, dtype=float)
    gamma, beta = np.asarray(gamma), np.asarray(beta)
    if training:
        mean = x.mean(axis=0)
        var = x.var(axis=0)
        new_mean = mean if running_mean is None else (1 - momentum) * running_mean + momentum * mean
        new_var = var if running_var is None else (1 - momentum) * running_var + momentum * var
    else:
        mean = np.zeros(x.shape[1]) if running_mean is None else running_mean
        var = np.ones(x.shape[1]) if running_var is None else running_var
        new_mean, new_var = mean, var
    return gamma * (x - mean) / np.sqrt(var + eps) + beta, new_mean, new_var


def layer_norm(x, gamma, beta, eps=1e-5):
    x = np.asarray(x, dtype=float)
    mean = x.mean(axis=-1, keepdims=True)
    var = x.var(axis=-1, keepdims=True)
    return np.asarray(gamma) * (x - mean) / np.sqrt(var + eps) + np.asarray(beta)


def dropout(x, p=0.1, training=True, seed=None):
    x = np.asarray(x, dtype=float)
    if not training or p == 0:
        return x
    if not 0 <= p < 1:
        raise ValueError("p must be in [0, 1)")
    rng = np.random.default_rng(seed)
    mask = rng.random(x.shape) >= p
    return x * mask / (1 - p)


def two_layer_backward(x, y, w1, b1, w2, b2):
    hidden_pre = x @ w1 + b1
    hidden = np.maximum(hidden_pre, 0)
    logits = hidden @ w2 + b2
    probabilities = stable_softmax(logits, axis=1)
    one_hot = np.zeros_like(probabilities)
    one_hot[np.arange(len(y)), y] = 1
    d_logits = (probabilities - one_hot) / len(x)
    gradients = {
        "w2": hidden.T @ d_logits,
        "b2": d_logits.sum(axis=0),
    }
    d_hidden = d_logits @ w2.T
    d_hidden[hidden_pre <= 0] = 0
    gradients["w1"] = x.T @ d_hidden
    gradients["b1"] = d_hidden.sum(axis=0)
    return gradients


def adam_step(parameter, gradient, first_moment, second_moment, step, learning_rate=1e-3, beta1=0.9, beta2=0.999, eps=1e-8):
    first_moment = beta1 * first_moment + (1 - beta1) * gradient
    second_moment = beta2 * second_moment + (1 - beta2) * gradient ** 2
    corrected_first = first_moment / (1 - beta1 ** step)
    corrected_second = second_moment / (1 - beta2 ** step)
    parameter = parameter - learning_rate * corrected_first / (np.sqrt(corrected_second) + eps)
    return parameter, first_moment, second_moment


def self_attention(q, k, v, mask=None):
    q, k, v = map(lambda value: np.asarray(value, dtype=float), (q, k, v))
    scores = q @ k.T / math.sqrt(q.shape[-1])
    if mask is not None:
        scores = np.where(mask, scores, -np.inf)
    return stable_softmax(scores, axis=-1) @ v


def multi_head_attention(x, wq, wk, wv, wo, num_heads, mask=None):
    x = np.asarray(x, dtype=float)
    length, model_dim = x.shape
    if model_dim % num_heads:
        raise ValueError("model dimension must be divisible by num_heads")
    head_dim = model_dim // num_heads
    q = (x @ wq).reshape(length, num_heads, head_dim).transpose(1, 0, 2)
    k = (x @ wk).reshape(length, num_heads, head_dim).transpose(1, 0, 2)
    v = (x @ wv).reshape(length, num_heads, head_dim).transpose(1, 0, 2)
    scores = q @ k.transpose(0, 2, 1) / math.sqrt(head_dim)
    if mask is not None:
        scores = np.where(mask, scores, -np.inf)
    attention = stable_softmax(scores, axis=-1) @ v
    return attention.transpose(1, 0, 2).reshape(length, model_dim) @ wo


def sinusoidal_position_encoding(length, dimension):
    positions = np.arange(length)[:, None]
    frequencies = np.exp(np.arange(0, dimension, 2) * (-math.log(10000.0) / dimension))
    encoding = np.zeros((length, dimension))
    encoding[:, 0::2] = np.sin(positions * frequencies)
    encoding[:, 1::2] = np.cos(positions * frequencies[: encoding[:, 1::2].shape[1]])
    return encoding


def rope(x, base=10000.0):
    x = np.asarray(x, dtype=float).copy()
    length, dimension = x.shape
    if dimension % 2:
        raise ValueError("RoPE dimension must be even")
    positions = np.arange(length)[:, None]
    inverse = base ** (-np.arange(0, dimension, 2) / dimension)
    angles = positions * inverse
    even, odd = x[:, 0::2].copy(), x[:, 1::2].copy()
    x[:, 0::2] = even * np.cos(angles) - odd * np.sin(angles)
    x[:, 1::2] = even * np.sin(angles) + odd * np.cos(angles)
    return x


def transformer_block(x, wq, wk, wv, wo, w1, w2, gamma, beta, num_heads):
    normalized = layer_norm(x, gamma, beta)
    attention = multi_head_attention(normalized, wq, wk, wv, wo, num_heads)
    residual = x + attention
    feedforward = np.maximum(residual @ w1, 0) @ w2
    return residual + feedforward


def infonce_loss(embeddings, temperature=0.07):
    embeddings = np.asarray(embeddings, dtype=float)
    normalized = embeddings / np.maximum(np.linalg.norm(embeddings, axis=1, keepdims=True), 1e-12)
    logits = normalized @ normalized.T / temperature
    labels = np.arange(len(logits))
    logits[np.arange(len(logits)), np.arange(len(logits))] = -np.inf
    positives = np.roll(np.arange(len(logits)), -1)
    losses = -logits[np.arange(len(logits)), positives] + np.logaddexp.reduce(logits, axis=1)
    return float(np.mean(losses)), labels


def expected_calibration_error(probabilities, labels, bins=10):
    probabilities = np.asarray(probabilities, dtype=float)
    labels = np.asarray(labels)
    confidence = probabilities.max(axis=1)
    predictions = probabilities.argmax(axis=1)
    error = 0.0
    for low, high in zip(np.linspace(0, 1, bins, endpoint=False), np.linspace(0, 1, bins + 1)[1:]):
        selected = (confidence > low) & (confidence <= high)
        if selected.any():
            error += selected.mean() * abs((predictions[selected] == labels[selected]).mean() - confidence[selected].mean())
    return float(error)


def check_temporal_leakage(feature_time, label_time, lookahead=0):
    feature_time = np.asarray(feature_time)
    label_time = np.asarray(label_time)
    return bool(np.any(feature_time > label_time - lookahead))


def weighted_log_loss(probabilities, labels, positive_weight=1.0):
    probabilities = np.clip(np.asarray(probabilities, dtype=float), 1e-12, 1 - 1e-12)
    labels = np.asarray(labels, dtype=float)
    weights = np.where(labels == 1, positive_weight, 1.0)
    return float(np.sum(weights * (-(labels * np.log(probabilities) + (1 - labels) * np.log(1 - probabilities)))) / weights.sum())


def gradient_check(function, gradient, parameter, epsilon=1e-5):
    parameter = np.asarray(parameter, dtype=float).copy()
    numerical = np.zeros_like(parameter)
    for index in np.ndindex(parameter.shape):
        original = parameter[index]
        parameter[index] = original + epsilon
        plus = function(parameter)
        parameter[index] = original - epsilon
        minus = function(parameter)
        parameter[index] = original
        numerical[index] = (plus - minus) / (2 * epsilon)
    return np.max(np.abs(numerical - gradient(parameter)))


def lora_delta(a, b, alpha=1.0, rank=None):
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    rank = b.shape[0] if rank is None else rank
    return (alpha / rank) * (a @ b)


def kv_cache_bytes(layers, kv_heads, sequence_length, head_dim, batch_size=1, bytes_per_value=2):
    return int(2 * layers * batch_size * sequence_length * kv_heads * head_dim * bytes_per_value)


if __name__ == "__main__":
    print(stable_softmax(np.array([[1000.0, 1001.0]])))
