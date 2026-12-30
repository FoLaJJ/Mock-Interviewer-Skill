# Machine Learning and Deep Learning Question Bank

Each question can be run as an oral drill first, followed by an optional NumPy implementation and boundary follow-ups. Weights guide selection frequency. They do not determine the candidate’s score. The manifest is the source of truth for solution keys and coverage flags.

| ID | Question | Weight | What a strong oral answer covers |
| --- | --- | ---: | --- |
| `ml-kmeans` | Implement KMeans | 5 | assignment, centroid update, initialization, empty clusters, convergence, `O(nkd)` per iteration |
| `ml-knn` | Implement KNN | 3 | distance, voting, k choice, scaling, high-dimensional behavior |
| `ml-linear-regression` | Linear regression | 4 | objective, gradient or normal equation, regularization, singular matrices |
| `ml-logistic-regression` | Logistic regression | 3 | stable sigmoid, cross-entropy gradient, threshold, imbalance |
| `ml-stable-sigmoid` | Numerically stable Sigmoid | 5 | positive/negative branches, overflow, saturation, low precision |
| `ml-softmax` | Stable Softmax and cross-entropy | 5 | max subtraction, log-sum-exp, axis, masking, all-masked policy |
| `ml-auc` | ROC-AUC | 4 | ranking interpretation, ties, positive/negative pairs, PR-AUC limits |
| `ml-precision-recall` | Precision, Recall, and F1 | 3 | confusion matrix, threshold, class cost, macro vs micro |
| `ml-pca` | PCA | 2 | centering, covariance/SVD, explained variance, leakage |
| `ml-regularization` | L1 and L2 regularization | 2 | objective and gradient, sparsity, bias, optimization effect |
| `ml-batchnorm` | Batch Normalization | 2 | training statistics, running statistics, inference, small batches |
| `ml-layernorm` | Layer Normalization | 3 | per-sample axes, Transformer use, Pre-LN vs Post-LN |
| `ml-dropout` | Dropout | 1 | inverted dropout, train/eval behavior, ensemble intuition |
| `ml-backprop` | Backpropagation through a two-layer network | 3 | shapes, chain rule, activation, cross-entropy, gradient checks |
| `ml-adam` | Adam optimizer | 3 | first/second moments, bias correction, epsilon, AdamW |
| `ml-self-attention` | Self-Attention | 5 | QKᵀ, scaling, mask, Softmax, V, `O(L²)` attention cost |
| `ml-multi-head-attention` | Multi-Head Attention | 5 | head split, parallel attention, concat, output projection, MQA/GQA |
| `ml-position-encoding` | Sinusoidal positional encoding | 2 | frequency schedule, dimensions, extrapolation limits |
| `ml-rope` | RoPE | 2 | even/odd rotation, position angle, relative-position effect |
| `ml-transformer-block` | Transformer block | 3 | residual, normalization, attention, MLP, mask, stability |
| `ml-contrastive-loss` | InfoNCE | 2 | temperature, positives/negatives, normalization, false negatives |
| `ml-calibration` | Probability calibration | 1 | reliability, ECE, temperature scaling, ranking vs probability |
| `ml-data-leakage` | Detect data leakage | 4 | time/user split, feature timestamp, train/serve mismatch |
| `ml-class-imbalance` | Class imbalance | 2 | resampling, class weights, threshold, PR-AUC, business cost |
| `ml-gradient-check` | Gradient checking | 1 | central difference, step size, relative error, non-smooth points |
| `ml-lora` | LoRA fine-tuning | 2 | frozen base, low-rank update, rank, scaling, merge and inference cost |
| `ml-kv-cache` | Estimate KV Cache memory | 3 | K/V factor of two, layers, KV heads, sequence length, head dimension, dtype |

Python references use NumPy. C++ availability is recorded in `ml_manifest.json`; a missing C++ implementation must be disclosed instead of implied.
