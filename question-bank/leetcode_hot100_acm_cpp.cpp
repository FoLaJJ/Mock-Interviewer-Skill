#include <algorithm>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;

// Example ACM entry point for Two Sum.
// Input: n target, followed by n integers. Output: two zero-based indices.
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long target;
    if (!(cin >> n >> target)) return 0;
    unordered_map<long long, int> first_index;
    for (int i = 0; i < n; ++i) {
        long long value;
        cin >> value;
        auto found = first_index.find(target - value);
        if (found != first_index.end()) {
            cout << found->second << ' ' << i << '\n';
            return 0;
        }
        first_index[value] = i;
    }
    return 0;
}
