#include <algorithm>
#include <cmath>
#include <cstddef>
#include <numeric>
#include <random>
#include <stdexcept>
#include <utility>
#include <vector>

// C++ reference implementations for ML interview drills.
// They use STL containers and keep tensor shapes explicit.

using Matrix = std::vector<std::vector<double>>;

double stable_sigmoid(double x) {
    if (x >= 0.0) return 1.0 / (1.0 + std::exp(-x));
    const double e = std::exp(x);
    return e / (1.0 + e);
}

std::vector<double> stable_softmax(const std::vector<double>& x) {
    if (x.empty()) throw std::invalid_argument("softmax requires at least one value");
    const double maximum = *std::max_element(x.begin(), x.end());
    std::vector<double> result(x.size());
    if (std::isinf(maximum) && maximum < 0.0) return result;
    if (std::isinf(maximum) && maximum > 0.0) {
        int positive_infinities = 0;
        for (double value : x) positive_infinities += std::isinf(value) && value > 0.0;
        for (std::size_t i = 0; i < x.size(); ++i)
            result[i] = std::isinf(x[i]) && x[i] > 0.0 ? 1.0 / positive_infinities : 0.0;
        return result;
    }
    double total = 0.0;
    for (std::size_t i = 0; i < x.size(); ++i) {
        result[i] = std::exp(x[i] - maximum);
        total += result[i];
    }
    for (double& value : result) value /= total;
    return result;
}

std::pair<std::vector<int>, Matrix> kmeans(const Matrix& points, int k, int iterations = 100, unsigned seed = 0) {
    if (points.empty() || k <= 0 || k > static_cast<int>(points.size())) throw std::invalid_argument("invalid k");
    std::mt19937 generator(seed);
    std::vector<int> indices(points.size());
    std::iota(indices.begin(), indices.end(), 0);
    std::shuffle(indices.begin(), indices.end(), generator);
    Matrix centers;
    for (int i = 0; i < k; ++i) centers.push_back(points[indices[i]]);
    std::vector<int> labels(points.size(), -1);
    for (int step = 0; step < iterations; ++step) {
        bool changed = false;
        for (std::size_t i = 0; i < points.size(); ++i) {
            double best = 0.0;
            int label = 0;
            for (int cluster = 0; cluster < k; ++cluster) {
                double distance = 0.0;
                for (std::size_t d = 0; d < points[i].size(); ++d) {
                    const double delta = points[i][d] - centers[cluster][d];
                    distance += delta * delta;
                }
                if (cluster == 0 || distance < best) best = distance, label = cluster;
            }
            changed |= labels[i] != label;
            labels[i] = label;
        }
        Matrix next(k, std::vector<double>(points[0].size(), 0.0));
        std::vector<int> count(k, 0);
        for (std::size_t i = 0; i < points.size(); ++i) {
            ++count[labels[i]];
            for (std::size_t d = 0; d < points[i].size(); ++d) next[labels[i]][d] += points[i][d];
        }
        for (int cluster = 0; cluster < k; ++cluster) {
            if (count[cluster] == 0) next[cluster] = points[generator() % points.size()];
            else for (double& value : next[cluster]) value /= count[cluster];
        }
        centers = std::move(next);
        if (!changed) break;
    }
    return {labels, centers};
}

std::vector<int> knn_predict(const Matrix& train_x, const std::vector<int>& train_y, const Matrix& queries, int k) {
    std::vector<int> answer;
    for (const auto& query : queries) {
        std::vector<std::pair<double, int>> distances;
        for (std::size_t i = 0; i < train_x.size(); ++i) {
            double distance = 0.0;
            for (std::size_t d = 0; d < query.size(); ++d) {
                const double delta = query[d] - train_x[i][d];
                distance += delta * delta;
            }
            distances.push_back({distance, train_y[i]});
        }
        std::sort(distances.begin(), distances.end());
        std::vector<int> counts(2, 0);
        for (int i = 0; i < k && i < static_cast<int>(distances.size()); ++i) {
            if (distances[i].second >= static_cast<int>(counts.size())) counts.resize(distances[i].second + 1);
            ++counts[distances[i].second];
        }
        answer.push_back(static_cast<int>(std::max_element(counts.begin(), counts.end()) - counts.begin()));
    }
    return answer;
}

std::vector<double> linear_regression_gd(const Matrix& x, const std::vector<double>& y, double learning_rate, int steps, double l2) {
    const std::size_t dimension = x[0].size() + 1;
    std::vector<double> weights(dimension, 0.0);
    for (int step = 0; step < steps; ++step) {
        std::vector<double> gradient(dimension, 0.0);
        for (std::size_t i = 0; i < x.size(); ++i) {
            double prediction = weights[0];
            for (std::size_t d = 0; d < x[i].size(); ++d) prediction += weights[d + 1] * x[i][d];
            const double error = prediction - y[i];
            gradient[0] += error;
            for (std::size_t d = 0; d < x[i].size(); ++d) gradient[d + 1] += error * x[i][d];
        }
        for (std::size_t d = 0; d < dimension; ++d) {
            gradient[d] /= x.size();
            if (d > 0) gradient[d] += l2 * weights[d];
            weights[d] -= learning_rate * gradient[d];
        }
    }
    return weights;
}

double roc_auc(const std::vector<int>& labels, const std::vector<double>& scores) {
    std::vector<double> positive, negative;
    for (std::size_t i = 0; i < labels.size(); ++i) (labels[i] ? positive : negative).push_back(scores[i]);
    if (positive.empty() || negative.empty()) throw std::invalid_argument("AUC needs both classes");
    double wins = 0.0;
    for (double p : positive) for (double n : negative) wins += p > n ? 1.0 : (p == n ? 0.5 : 0.0);
    return wins / (positive.size() * negative.size());
}

std::vector<double> self_attention(const Matrix& q, const Matrix& k, const Matrix& v) {
    const double scale = std::sqrt(static_cast<double>(q[0].size()));
    Matrix result(q.size(), std::vector<double>(v[0].size(), 0.0));
    for (std::size_t i = 0; i < q.size(); ++i) {
        std::vector<double> logits(k.size());
        for (std::size_t j = 0; j < k.size(); ++j) {
            logits[j] = std::inner_product(q[i].begin(), q[i].end(), k[j].begin(), 0.0) / scale;
        }
        const auto probability = stable_softmax(logits);
        for (std::size_t j = 0; j < v.size(); ++j) for (std::size_t d = 0; d < v[j].size(); ++d) result[i][d] += probability[j] * v[j][d];
    }
    std::vector<double> flattened;
    for (const auto& row : result) flattened.insert(flattened.end(), row.begin(), row.end());
    return flattened;
}

std::vector<double> layer_norm(const std::vector<double>& x, const std::vector<double>& gamma, const std::vector<double>& beta, double eps = 1e-5) {
    const double mean = std::accumulate(x.begin(), x.end(), 0.0) / x.size();
    double variance = 0.0;
    for (double value : x) variance += (value - mean) * (value - mean);
    variance /= x.size();
    std::vector<double> result(x.size());
    for (std::size_t i = 0; i < x.size(); ++i) result[i] = gamma[i] * (x[i] - mean) / std::sqrt(variance + eps) + beta[i];
    return result;
}

double kv_cache_bytes(long long layers, long long kv_heads, long long sequence_length, long long head_dim, long long batch_size, long long bytes_per_value) {
    return static_cast<double>(2LL * layers * batch_size * sequence_length * kv_heads * head_dim * bytes_per_value);
}

// For the remaining drills, the interview answer should first specify tensor
// shapes and invariants. The following compact helpers make those contracts
// executable without introducing a tensor framework dependency.
std::vector<double> sinusoidal_position_encoding(int position, int dimension) {
    std::vector<double> result(dimension);
    for (int i = 0; i < dimension; i += 2) {
        double angle = position / std::pow(10000.0, static_cast<double>(i) / dimension);
        result[i] = std::sin(angle);
        if (i + 1 < dimension) result[i + 1] = std::cos(angle);
    }
    return result;
}

std::vector<double> adam_step(const std::vector<double>& parameter, const std::vector<double>& gradient, std::vector<double>& first, std::vector<double>& second, int step, double learning_rate = 1e-3) {
    const double beta1 = 0.9, beta2 = 0.999, eps = 1e-8;
    std::vector<double> result(parameter.size());
    for (std::size_t i = 0; i < parameter.size(); ++i) {
        first[i] = beta1 * first[i] + (1 - beta1) * gradient[i];
        second[i] = beta2 * second[i] + (1 - beta2) * gradient[i] * gradient[i];
        const double m = first[i] / (1 - std::pow(beta1, step));
        const double v = second[i] / (1 - std::pow(beta2, step));
        result[i] = parameter[i] - learning_rate * m / (std::sqrt(v) + eps);
    }
    return result;
}
