#include <algorithm>
#include <climits>
#include <deque>
#include <functional>
#include <list>
#include <queue>
#include <stack>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* next_node = nullptr) : val(value), next(next_node) {}
};

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    explicit TreeNode(int value = 0) : val(value), left(nullptr), right(nullptr) {}
};

class Hot100 {
public:
    vector<int> two_sum(const vector<int>& nums, int target) {
        unordered_map<int, int> seen;
        for (int i = 0; i < static_cast<int>(nums.size()); ++i) {
            auto it = seen.find(target - nums[i]);
            if (it != seen.end()) return {it->second, i};
            seen[nums[i]] = i;
        }
        return {};
    }

    int longest_substring(const string& s) {
        vector<int> last(256, -1);
        int left = 0, answer = 0;
        for (int right = 0; right < static_cast<int>(s.size()); ++right) {
            unsigned char c = static_cast<unsigned char>(s[right]);
            left = max(left, last[c] + 1);
            last[c] = right;
            answer = max(answer, right - left + 1);
        }
        return answer;
    }

    double median_two_arrays(const vector<int>& first, const vector<int>& second) {
        const vector<int>* a = &first;
        const vector<int>* b = &second;
        if (a->size() > b->size()) swap(a, b);
        int m = static_cast<int>(a->size()), n = static_cast<int>(b->size());
        int low = 0, high = m;
        while (low <= high) {
            int cut_a = (low + high) / 2;
            int cut_b = (m + n + 1) / 2 - cut_a;
            int left_a = cut_a == 0 ? INT_MIN : (*a)[cut_a - 1];
            int right_a = cut_a == m ? INT_MAX : (*a)[cut_a];
            int left_b = cut_b == 0 ? INT_MIN : (*b)[cut_b - 1];
            int right_b = cut_b == n ? INT_MAX : (*b)[cut_b];
            if (left_a <= right_b && left_b <= right_a) {
                if ((m + n) % 2) return max(left_a, left_b);
                return (max(left_a, left_b) + min(right_a, right_b)) / 2.0;
            }
            if (left_a > right_b) high = cut_a - 1;
            else low = cut_a + 1;
        }
        return 0.0;
    }

    int container_water(const vector<int>& height) {
        int left = 0, right = static_cast<int>(height.size()) - 1, answer = 0;
        while (left < right) {
            answer = max(answer, min(height[left], height[right]) * (right - left));
            if (height[left] < height[right]) ++left;
            else --right;
        }
        return answer;
    }

    vector<vector<int>> three_sum(vector<int> nums) {
        sort(nums.begin(), nums.end());
        vector<vector<int>> answer;
        for (int i = 0; i + 2 < static_cast<int>(nums.size()); ++i) {
            if (i && nums[i] == nums[i - 1]) continue;
            int left = i + 1, right = static_cast<int>(nums.size()) - 1;
            while (left < right) {
                long long sum = static_cast<long long>(nums[i]) + nums[left] + nums[right];
                if (sum == 0) {
                    answer.push_back({nums[i], nums[left], nums[right]});
                    while (left < right && nums[left] == nums[left + 1]) ++left;
                    while (left < right && nums[right] == nums[right - 1]) --right;
                    ++left;
                    --right;
                } else if (sum < 0) ++left;
                else --right;
            }
        }
        return answer;
    }

    bool valid_parentheses(const string& s) {
        unordered_map<char, char> pairs{{')', '('}, {']', '['}, {'}', '{'}};
        vector<char> open;
        for (char c : s) {
            if (!pairs.count(c)) open.push_back(c);
            else {
                if (open.empty() || open.back() != pairs[c]) return false;
                open.pop_back();
            }
        }
        return open.empty();
    }

    ListNode* add_two_numbers(ListNode* left, ListNode* right) {
        ListNode dummy;
        ListNode* tail = &dummy;
        int carry = 0;
        while (left || right || carry) {
            int sum = carry + (left ? left->val : 0) + (right ? right->val : 0);
            carry = sum / 10;
            tail->next = new ListNode(sum % 10);
            tail = tail->next;
            if (left) left = left->next;
            if (right) right = right->next;
        }
        return dummy.next;
    }

    ListNode* reverse_list(ListNode* head) {
        ListNode* previous = nullptr;
        while (head) {
            ListNode* next = head->next;
            head->next = previous;
            previous = head;
            head = next;
        }
        return previous;
    }

    ListNode* merge_two_lists(ListNode* first, ListNode* second) {
        ListNode dummy;
        ListNode* tail = &dummy;
        while (first && second) {
            if (first->val <= second->val) {
                tail->next = first;
                first = first->next;
            } else {
                tail->next = second;
                second = second->next;
            }
            tail = tail->next;
        }
        tail->next = first ? first : second;
        return dummy.next;
    }

    int max_subarray(const vector<int>& nums) {
        int current = nums[0], answer = nums[0];
        for (int i = 1; i < static_cast<int>(nums.size()); ++i) {
            current = max(nums[i], current + nums[i]);
            answer = max(answer, current);
        }
        return answer;
    }

    bool jump_game(const vector<int>& nums) {
        int farthest = 0;
        for (int i = 0; i < static_cast<int>(nums.size()); ++i) {
            if (i > farthest) return false;
            farthest = max(farthest, i + nums[i]);
        }
        return true;
    }

    vector<vector<int>> merge_intervals(vector<vector<int>> intervals) {
        sort(intervals.begin(), intervals.end());
        vector<vector<int>> answer;
        for (const auto& interval : intervals) {
            if (answer.empty() || interval[0] > answer.back()[1]) answer.push_back(interval);
            else answer.back()[1] = max(answer.back()[1], interval[1]);
        }
        return answer;
    }

    int max_profit(const vector<int>& prices) {
        int lowest = INT_MAX, answer = 0;
        for (int price : prices) {
            lowest = min(lowest, price);
            answer = max(answer, price - lowest);
        }
        return answer;
    }

    int climb_stairs(int n) {
        int previous = 1, current = 1;
        for (int i = 0; i < n; ++i) {
            int next = previous + current;
            previous = current;
            current = next;
        }
        return previous;
    }

    int coin_change(const vector<int>& coins, int amount) {
        vector<int> dp(amount + 1, amount + 1);
        dp[0] = 0;
        for (int value = 1; value <= amount; ++value) {
            for (int coin : coins) if (coin <= value) dp[value] = min(dp[value], dp[value - coin] + 1);
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }

    int number_of_islands(vector<vector<char>> grid) {
        if (grid.empty()) return 0;
        int rows = static_cast<int>(grid.size());
        int columns = static_cast<int>(grid[0].size());
        int answer = 0;
        for (int row = 0; row < rows; ++row) for (int column = 0; column < columns; ++column) {
            if (grid[row][column] != '1') continue;
            ++answer;
            queue<pair<int, int>> pending;
            pending.push({row, column});
            grid[row][column] = '0';
            while (!pending.empty()) {
                auto [r, c] = pending.front();
                pending.pop();
                for (auto [dr, dc] : vector<pair<int, int>>{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                    int nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < rows && nc >= 0 && nc < columns && grid[nr][nc] == '1') {
                        grid[nr][nc] = '0';
                        pending.push({nr, nc});
                    }
                }
            }
        }
        return answer;
    }

    bool course_schedule(int num_courses, const vector<vector<int>>& prerequisites) {
        vector<vector<int>> graph(num_courses);
        vector<int> indegree(num_courses);
        for (const auto& edge : prerequisites) {
            graph[edge[1]].push_back(edge[0]);
            ++indegree[edge[0]];
        }
        queue<int> pending;
        for (int i = 0; i < num_courses; ++i) if (indegree[i] == 0) pending.push(i);
        int completed = 0;
        while (!pending.empty()) {
            int course = pending.front();
            pending.pop();
            ++completed;
            for (int next : graph[course]) if (--indegree[next] == 0) pending.push(next);
        }
        return completed == num_courses;
    }

    int kth_largest(vector<int> nums, int k) {
        nth_element(nums.begin(), nums.end() - k, nums.end());
        return nums[nums.size() - k];
    }

    vector<int> product_except_self(const vector<int>& nums) {
        vector<int> answer(nums.size(), 1);
        int prefix = 1;
        for (int i = 0; i < static_cast<int>(nums.size()); ++i) {
            answer[i] = prefix;
            prefix *= nums[i];
        }
        int suffix = 1;
        for (int i = static_cast<int>(nums.size()) - 1; i >= 0; --i) {
            answer[i] *= suffix;
            suffix *= nums[i];
        }
        return answer;
    }

    vector<int> sliding_window_max(const vector<int>& nums, int k) {
        deque<int> pending;
        vector<int> answer;
        for (int i = 0; i < static_cast<int>(nums.size()); ++i) {
            while (!pending.empty() && pending.front() <= i - k) pending.pop_front();
            while (!pending.empty() && nums[pending.back()] <= nums[i]) pending.pop_back();
            pending.push_back(i);
            if (i >= k - 1) answer.push_back(nums[pending.front()]);
        }
        return answer;
    }

    bool search_matrix_ii(const vector<vector<int>>& matrix, int target) {
        if (matrix.empty() || matrix[0].empty()) return false;
        int row = 0, column = static_cast<int>(matrix[0].size()) - 1;
        while (row < static_cast<int>(matrix.size()) && column >= 0) {
            if (matrix[row][column] == target) return true;
            if (matrix[row][column] > target) --column;
            else ++row;
        }
        return false;
    }

    int meeting_rooms_ii(vector<vector<int>> intervals) {
        vector<int> starts, ends;
        for (const auto& interval : intervals) starts.push_back(interval[0]), ends.push_back(interval[1]);
        sort(starts.begin(), starts.end());
        sort(ends.begin(), ends.end());
        int rooms = 0, end_index = 0;
        for (int start : starts) {
            if (start < ends[end_index]) ++rooms;
            else ++end_index;
        }
        return rooms;
    }

    int lis(const vector<int>& nums) {
        vector<int> tails;
        for (int value : nums) {
            auto it = lower_bound(tails.begin(), tails.end(), value);
            if (it == tails.end()) tails.push_back(value);
            else *it = value;
        }
        return static_cast<int>(tails.size());
    }

    int subarray_sum_k(const vector<int>& nums, int k) {
        unordered_map<int, int> seen{{0, 1}};
        int prefix = 0, answer = 0;
        for (int value : nums) {
            prefix += value;
            answer += seen[prefix - k];
            ++seen[prefix];
        }
        return answer;
    }

    vector<int> daily_temperatures(const vector<int>& temperatures) {
        vector<int> answer(temperatures.size()), pending;
        for (int i = 0; i < static_cast<int>(temperatures.size()); ++i) {
            while (!pending.empty() && temperatures[i] > temperatures[pending.back()]) {
                int previous = pending.back();
                pending.pop_back();
                answer[previous] = i - previous;
            }
            pending.push_back(i);
        }
        return answer;
    }
};

class LRUCache {
    int capacity_;
    list<pair<int, int>> order_;
    unordered_map<int, list<pair<int, int>>::iterator> index_;
public:
    explicit LRUCache(int capacity) : capacity_(capacity) {}
    int get(int key) {
        auto it = index_.find(key);
        if (it == index_.end()) return -1;
        order_.splice(order_.begin(), order_, it->second);
        return it->second->second;
    }
    void put(int key, int value) {
        auto it = index_.find(key);
        if (it != index_.end()) {
            it->second->second = value;
            order_.splice(order_.begin(), order_, it->second);
            return;
        }
        order_.emplace_front(key, value);
        index_[key] = order_.begin();
        if (static_cast<int>(order_.size()) > capacity_) {
            index_.erase(order_.back().first);
            order_.pop_back();
        }
    }
};

class MinStack {
    vector<int> values_;
    vector<int> minimum_;
public:
    void push(int value) {
        values_.push_back(value);
        minimum_.push_back(minimum_.empty() ? value : min(value, minimum_.back()));
    }
    void pop() { values_.pop_back(); minimum_.pop_back(); }
    int top() const { return values_.back(); }
    int getMin() const { return minimum_.back(); }
};
