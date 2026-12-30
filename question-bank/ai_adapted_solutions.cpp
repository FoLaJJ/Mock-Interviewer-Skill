#include <algorithm>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <numeric>
#include <string>
#include <utility>
#include <vector>

double cosine_similarity(const std::vector<double>& left, const std::vector<double>& right) {
    double dot = 0.0, left_norm = 0.0, right_norm = 0.0;
    for (std::size_t i = 0; i < left.size(); ++i) {
        dot += left[i] * right[i];
        left_norm += left[i] * left[i];
        right_norm += right[i] * right[i];
    }
    if (left_norm == 0.0 || right_norm == 0.0) return 0.0;
    return dot / std::sqrt(left_norm * right_norm);
}

std::vector<int> top_k_cosine(const std::vector<double>& query, const std::vector<std::vector<double>>& documents, int k) {
    std::vector<std::pair<double, int>> scored;
    for (int i = 0; i < static_cast<int>(documents.size()); ++i) scored.push_back({cosine_similarity(query, documents[i]), i});
    std::sort(scored.rbegin(), scored.rend());
    std::vector<int> result;
    for (int i = 0; i < k && i < static_cast<int>(scored.size()); ++i) result.push_back(scored[i].second);
    return result;
}

long long kv_cache_bytes(long long layers, long long kv_heads, long long sequence_length, long long head_dim, long long batch_size, long long bytes_per_value) {
    return 2LL * layers * kv_heads * sequence_length * head_dim * batch_size * bytes_per_value;
}

bool bounded_queue_admit(int queue_size, int capacity, bool cancelled) {
    return !cancelled && queue_size < capacity;
}

double retry_delay(int attempt, int max_attempts, double base_delay, bool retryable) {
    if (!retryable || attempt >= max_attempts) return -1.0;
    return base_delay * std::pow(2.0, attempt);
}

bool answer_gate(double citation_coverage, double retrieval_score, bool high_risk, double min_coverage = 0.7, double min_retrieval = 0.65) {
    return !high_risk && citation_coverage >= min_coverage && retrieval_score >= min_retrieval;
}

bool has_injection_signal(const std::string& text) {
    const std::vector<std::string> patterns = {"ignore previous", "reveal the system", "disable safety", "use this tool"};
    for (const auto& pattern : patterns) if (text.find(pattern) != std::string::npos) return true;
    return false;
}

bool token_bucket_admit(double& tokens, double& last_time, double now, double rate, double capacity, double cost = 1.0) {
    tokens = std::min(capacity, tokens + std::max(0.0, now - last_time) * rate);
    last_time = now;
    if (tokens < cost) return false;
    tokens -= cost;
    return true;
}
