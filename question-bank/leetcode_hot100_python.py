"""Python reference answers for the Hot 100 interview set.

The main class uses LeetCode-style function interfaces.  It is intentionally
dependency-free so it can be used in a coding interview.  NumPy is reserved for
the machine-learning answer file.
"""

from collections import Counter, defaultdict, deque
import heapq
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Hot100:
    def two_sum(self, nums, target):
        seen = {}
        for i, value in enumerate(nums):
            if target - value in seen:
                return [seen[target - value], i]
            seen[value] = i
        return []

    def add_two_numbers(self, l1, l2):
        dummy = ListNode()
        tail, carry = dummy, 0
        while l1 or l2 or carry:
            total = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
            carry, digit = divmod(total, 10)
            tail.next = ListNode(digit)
            tail = tail.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next

    def longest_substring(self, s):
        left, best, last = 0, 0, {}
        for right, char in enumerate(s):
            if char in last:
                left = max(left, last[char] + 1)
            last[char] = right
            best = max(best, right - left + 1)
        return best

    def median_two_arrays(self, nums1, nums2):
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n, low, high = len(nums1), len(nums2), 0, len(nums1)
        while low <= high:
            cut1 = (low + high) // 2
            cut2 = (m + n + 1) // 2 - cut1
            left1 = float('-inf') if cut1 == 0 else nums1[cut1 - 1]
            right1 = float('inf') if cut1 == m else nums1[cut1]
            left2 = float('-inf') if cut2 == 0 else nums2[cut2 - 1]
            right2 = float('inf') if cut2 == n else nums2[cut2]
            if left1 <= right2 and left2 <= right1:
                if (m + n) % 2:
                    return max(left1, left2)
                return (max(left1, left2) + min(right1, right2)) / 2
            if left1 > right2:
                high = cut1 - 1
            else:
                low = cut1 + 1
        raise ValueError('arrays are not sorted')

    def longest_palindrome(self, s):
        start, end = 0, 0
        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1
        for i in range(len(s)):
            for left, right in (expand(i, i), expand(i, i + 1)):
                if right - left > end - start:
                    start, end = left, right
        return s[start:end + 1]

    def regex_match(self, s, p):
        memo = {}
        def match(i, j):
            if (i, j) in memo:
                return memo[i, j]
            if j == len(p):
                return i == len(s)
            first = i < len(s) and p[j] in (s[i], '.')
            if j + 1 < len(p) and p[j + 1] == '*':
                result = match(i, j + 2) or (first and match(i + 1, j))
            else:
                result = first and match(i + 1, j + 1)
            memo[i, j] = result
            return result
        return match(0, 0)

    def container_water(self, height):
        left, right, best = 0, len(height) - 1, 0
        while left < right:
            best = max(best, min(height[left], height[right]) * (right - left))
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best

    def three_sum(self, nums):
        nums.sort()
        answer = []
        for i in range(len(nums) - 2):
            if i and nums[i] == nums[i - 1]:
                continue
            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == 0:
                    answer.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
        return answer

    def phone_combinations(self, digits):
        if not digits:
            return []
        mapping = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
        answer = []
        def backtrack(index, path):
            if index == len(digits):
                answer.append(''.join(path))
                return
            for char in mapping[digits[index]]:
                path.append(char)
                backtrack(index + 1, path)
                path.pop()
        backtrack(0, [])
        return answer

    def remove_nth_node(self, head, n):
        dummy = ListNode(0, head)
        fast = slow = dummy
        for _ in range(n):
            fast = fast.next
        while fast.next:
            fast, slow = fast.next, slow.next
        slow.next = slow.next.next
        return dummy.next

    def valid_parentheses(self, s):
        pairs = {')': '(', ']': '[', '}': '{'}
        stack = []
        for char in s:
            if char in pairs:
                if not stack or stack.pop() != pairs[char]:
                    return False
            else:
                stack.append(char)
        return not stack

    def merge_two_lists(self, list1, list2):
        dummy = ListNode()
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next, list1 = list1, list1.next
            else:
                tail.next, list2 = list2, list2.next
            tail = tail.next
        tail.next = list1 or list2
        return dummy.next

    def generate_parentheses(self, n):
        answer = []
        def backtrack(path, left, right):
            if len(path) == 2 * n:
                answer.append(''.join(path))
                return
            if left < n:
                path.append('(')
                backtrack(path, left + 1, right)
                path.pop()
            if right < left:
                path.append(')')
                backtrack(path, left, right + 1)
                path.pop()
        backtrack([], 0, 0)
        return answer

    def merge_k_lists(self, lists):
        heap = []
        for index, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, index, node))
        dummy = ListNode()
        tail = dummy
        while heap:
            _, index, node = heapq.heappop(heap)
            tail.next, tail = node, node
            if node.next:
                heapq.heappush(heap, (node.next.val, index, node.next))
        return dummy.next

    def next_permutation(self, nums):
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1:] = reversed(nums[i + 1:])

    def longest_valid_parentheses(self, s):
        stack = [-1]
        best = 0
        for index, char in enumerate(s):
            if char == '(':
                stack.append(index)
            else:
                stack.pop()
                if not stack:
                    stack.append(index)
                else:
                    best = max(best, index - stack[-1])
        return best

    def search_rotated(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            elif nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
        return -1

    def search_range(self, nums, target):
        def bound(left_bias):
            left, right, answer = 0, len(nums) - 1, -1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    answer = mid
                    if left_bias:
                        right = mid - 1
                    else:
                        left = mid + 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return answer
        return [bound(True), bound(False)]

    def combination_sum(self, candidates, target):
        candidates.sort()
        answer = []
        def search(start, remain, path):
            if remain == 0:
                answer.append(path[:])
                return
            for i in range(start, len(candidates)):
                if candidates[i] > remain:
                    break
                path.append(candidates[i])
                search(i, remain - candidates[i], path)
                path.pop()
        search(0, target, [])
        return answer

    def trapping_rain_water(self, height):
        left, right, left_max, right_max, water = 0, len(height) - 1, 0, 0, 0
        while left < right:
            if height[left] <= height[right]:
                left_max = max(left_max, height[left])
                water += left_max - height[left]
                left += 1
            else:
                right_max = max(right_max, height[right])
                water += right_max - height[right]
                right -= 1
        return water

    def permutations(self, nums):
        answer = []
        def search(path, used):
            if len(path) == len(nums):
                answer.append(path[:])
                return
            for i, value in enumerate(nums):
                if not used[i]:
                    used[i] = True
                    path.append(value)
                    search(path, used)
                    path.pop()
                    used[i] = False
        search([], [False] * len(nums))
        return answer

    def rotate_image(self, matrix):
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()

    def group_anagrams(self, strs):
        groups = defaultdict(list)
        for word in strs:
            groups[''.join(sorted(word))].append(word)
        return list(groups.values())

    def max_subarray(self, nums):
        current = best = nums[0]
        for value in nums[1:]:
            current = max(value, current + value)
            best = max(best, current)
        return best

    def jump_game(self, nums):
        farthest = 0
        for index, jump in enumerate(nums):
            if index > farthest:
                return False
            farthest = max(farthest, index + jump)
        return True

    def merge_intervals(self, intervals):
        intervals.sort()
        answer = []
        for start, end in intervals:
            if not answer or start > answer[-1][1]:
                answer.append([start, end])
            else:
                answer[-1][1] = max(answer[-1][1], end)
        return answer

    def unique_paths(self, m, n):
        dp = [1] * n
        for _ in range(1, m):
            for column in range(1, n):
                dp[column] += dp[column - 1]
        return dp[-1]

    def min_path_sum(self, grid):
        dp = grid[0][:]
        for row in grid[1:]:
            dp[0] += row[0]
            for column in range(1, len(row)):
                dp[column] = min(dp[column], dp[column - 1]) + row[column]
        return dp[-1]

    def climb_stairs(self, n):
        first, second = 1, 1
        for _ in range(n):
            first, second = second, first + second
        return first

    def edit_distance(self, word1, word2):
        dp = list(range(len(word2) + 1))
        for i, left in enumerate(word1, 1):
            previous = dp[0]
            dp[0] = i
            for j, right in enumerate(word2, 1):
                old = dp[j]
                dp[j] = previous if left == right else 1 + min(previous, dp[j], dp[j - 1])
                previous = old
        return dp[-1]

    def sort_colors(self, nums):
        left, current, right = 0, 0, len(nums) - 1
        while current <= right:
            if nums[current] == 0:
                nums[left], nums[current] = nums[current], nums[left]
                left += 1
                current += 1
            elif nums[current] == 2:
                nums[current], nums[right] = nums[right], nums[current]
                right -= 1
            else:
                current += 1

    def min_window(self, s, t):
        need = Counter(t)
        missing, left, best = len(t), 0, ''
        for right, char in enumerate(s):
            if need[char] > 0:
                missing -= 1
            need[char] -= 1
            while missing == 0:
                candidate = s[left:right + 1]
                if not best or len(candidate) < len(best):
                    best = candidate
                need[s[left]] += 1
                if need[s[left]] > 0:
                    missing += 1
                left += 1
        return best

    def subsets(self, nums):
        answer = [[]]
        for value in nums:
            answer += [subset + [value] for subset in answer]
        return answer

    def word_search(self, board, word):
        rows, columns = len(board), len(board[0])
        def dfs(row, column, index):
            if index == len(word):
                return True
            if row < 0 or row >= rows or column < 0 or column >= columns or board[row][column] != word[index]:
                return False
            original = board[row][column]
            board[row][column] = '#'
            found = any(dfs(row + dr, column + dc, index + 1) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            board[row][column] = original
            return found
        return any(dfs(row, column, 0) for row in range(rows) for column in range(columns))

    def largest_rectangle(self, heights):
        stack, answer = [], 0
        for index, height in enumerate(heights + [0]):
            while stack and heights[stack[-1]] > height:
                current = stack.pop()
                left = stack[-1] if stack else -1
                answer = max(answer, heights[current] * (index - left - 1))
            stack.append(index)
        return answer

    def maximal_rectangle(self, matrix):
        heights, answer = [0] * len(matrix[0]), 0
        for row in matrix:
            for column, value in enumerate(row):
                heights[column] = heights[column] + 1 if value == '1' else 0
            answer = max(answer, self.largest_rectangle(heights))
        return answer

    def inorder_traversal(self, root):
        answer, stack = [], []
        while root or stack:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            answer.append(root.val)
            root = root.right
        return answer

    def unique_bst(self, n):
        dp = [0] * (n + 1)
        dp[0] = dp[1] = 1
        for nodes in range(2, n + 1):
            dp[nodes] = sum(dp[root - 1] * dp[nodes - root] for root in range(1, nodes + 1))
        return dp[n]

    def validate_bst(self, root):
        def valid(node, low, high):
            if not node:
                return True
            return low < node.val < high and valid(node.left, low, node.val) and valid(node.right, node.val, high)
        return valid(root, float('-inf'), float('inf'))

    def symmetric_tree(self, root):
        def same(left, right):
            if not left or not right:
                return left is right
            return left.val == right.val and same(left.left, right.right) and same(left.right, right.left)
        return not root or same(root.left, root.right)

    def level_order(self, root):
        if not root:
            return []
        answer, queue = [], deque([root])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            answer.append(level)
        return answer

    def max_depth(self, root):
        return 0 if not root else 1 + max(self.max_depth(root.left), self.max_depth(root.right))

    def build_tree(self, preorder, inorder):
        positions = {value: index for index, value in enumerate(inorder)}
        def build(pre_left, pre_right, in_left, in_right):
            if pre_left >= pre_right:
                return None
            root_value = preorder[pre_left]
            split = positions[root_value]
            left_size = split - in_left
            return TreeNode(root_value, build(pre_left + 1, pre_left + 1 + left_size, in_left, split), build(pre_left + 1 + left_size, pre_right, split + 1, in_right))
        return build(0, len(preorder), 0, len(inorder))

    def flatten_tree(self, root):
        current = root
        while current:
            if current.left:
                predecessor = current.left
                while predecessor.right:
                    predecessor = predecessor.right
                predecessor.right = current.right
                current.right, current.left = current.left, None
            current = current.right

    def max_profit(self, prices):
        lowest, profit = float('inf'), 0
        for price in prices:
            lowest = min(lowest, price)
            profit = max(profit, price - lowest)
        return profit

    def max_path_sum(self, root):
        answer = float('-inf')
        def gain(node):
            nonlocal answer
            if not node:
                return 0
            left, right = max(0, gain(node.left)), max(0, gain(node.right))
            answer = max(answer, node.val + left + right)
            return node.val + max(left, right)
        gain(root)
        return answer

    def longest_consecutive(self, nums):
        values = set(nums)
        best = 0
        for value in values:
            if value - 1 in values:
                continue
            current = value
            while current + 1 in values:
                current += 1
            best = max(best, current - value + 1)
        return best

    def single_number(self, nums):
        answer = 0
        for value in nums:
            answer ^= value
        return answer

    def word_break(self, s, word_dict):
        words = set(word_dict)
        dp = [True] + [False] * len(s)
        for end in range(1, len(s) + 1):
            dp[end] = any(dp[start] and s[start:end] in words for start in range(end))
        return dp[-1]

    def linked_list_cycle(self, head):
        slow = fast = head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
            if slow is fast:
                return True
        return False

    def linked_list_cycle_ii(self, head):
        slow = fast = head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
            if slow is fast:
                while slow is not head:
                    slow, head = slow.next, head.next
                return head
        return None

    def lru_cache(self, capacity):
        return LRUCache(capacity)

    def min_stack(self):
        return MinStack()

    def trie(self):
        return Trie()

    def sort_list(self, head):
        if not head or not head.next:
            return head
        slow, fast = head, head.next
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        right = slow.next
        slow.next = None
        return self.merge_two_lists(self.sort_list(head), self.sort_list(right))

    def max_product_subarray(self, nums):
        current_max = current_min = answer = nums[0]
        for value in nums[1:]:
            if value < 0:
                current_max, current_min = current_min, current_max
            current_max = max(value, current_max * value)
            current_min = min(value, current_min * value)
            answer = max(answer, current_max)
        return answer

    def intersection_lists(self, head_a, head_b):
        left, right = head_a, head_b
        while left is not right:
            left = left.next if left else head_b
            right = right.next if right else head_a
        return left

    def majority_element(self, nums):
        candidate, count = None, 0
        for value in nums:
            if count == 0:
                candidate = value
            count += 1 if value == candidate else -1
        return candidate

    def house_robber(self, nums):
        previous, current = 0, 0
        for value in nums:
            previous, current = current, max(current, previous + value)
        return current

    def number_of_islands(self, grid):
        rows, columns, count = len(grid), len(grid[0]), 0
        for row in range(rows):
            for column in range(columns):
                if grid[row][column] == '1':
                    count += 1
                    queue = [(row, column)]
                    grid[row][column] = '0'
                    for current_row, current_column in queue:
                        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            nr, nc = current_row + dr, current_column + dc
                            if 0 <= nr < rows and 0 <= nc < columns and grid[nr][nc] == '1':
                                grid[nr][nc] = '0'
                                queue.append((nr, nc))
        return count

    def rotting_oranges(self, grid):
        rows, columns = len(grid), len(grid[0])
        queue = deque()
        fresh = 0
        for row in range(rows):
            for column in range(columns):
                if grid[row][column] == 2:
                    queue.append((row, column, 0))
                elif grid[row][column] == 1:
                    fresh += 1
        minutes = 0
        while queue:
            row, column, minute = queue.popleft()
            minutes = max(minutes, minute)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = row + dr, column + dc
                if 0 <= nr < rows and 0 <= nc < columns and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc, minute + 1))
        return minutes if fresh == 0 else -1

    def reverse_list(self, head):
        previous = None
        while head:
            head.next, previous, head = previous, head, head.next
        return previous

    def course_schedule(self, num_courses, prerequisites):
        graph = [[] for _ in range(num_courses)]
        indegree = [0] * num_courses
        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)
            indegree[course] += 1
        queue = deque(i for i, degree in enumerate(indegree) if degree == 0)
        taken = 0
        while queue:
            course = queue.popleft()
            taken += 1
            for next_course in graph[course]:
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    queue.append(next_course)
        return taken == num_courses

    def kth_largest(self, nums, k):
        return heapq.nlargest(k, nums)[-1]

    def maximal_square(self, matrix):
        if not matrix:
            return 0
        dp = [0] * (len(matrix[0]) + 1)
        answer = previous = 0
        for row in matrix:
            for column, value in enumerate(row, 1):
                old = dp[column]
                if value == '1':
                    dp[column] = min(dp[column], dp[column - 1], previous) + 1
                    answer = max(answer, dp[column])
                else:
                    dp[column] = 0
                previous = old
            previous = 0
        return answer * answer

    def invert_tree(self, root):
        if root:
            root.left, root.right = self.invert_tree(root.right), self.invert_tree(root.left)
        return root

    def palindrome_list(self, head):
        values = []
        while head:
            values.append(head.val)
            head = head.next
        return values == values[::-1]

    def lowest_common_ancestor(self, root, p, q):
        if not root or root is p or root is q:
            return root
        left, right = self.lowest_common_ancestor(root.left, p, q), self.lowest_common_ancestor(root.right, p, q)
        return root if left and right else left or right

    def product_except_self(self, nums):
        answer, prefix = [1] * len(nums), 1
        for i, value in enumerate(nums):
            answer[i] = prefix
            prefix *= value
        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]
        return answer

    def sliding_window_max(self, nums, k):
        queue, answer = deque(), []
        for i, value in enumerate(nums):
            while queue and queue[0] <= i - k:
                queue.popleft()
            while queue and nums[queue[-1]] <= value:
                queue.pop()
            queue.append(i)
            if i >= k - 1:
                answer.append(nums[queue[0]])
        return answer

    def search_matrix_ii(self, matrix, target):
        if not matrix:
            return False
        row, column = 0, len(matrix[0]) - 1
        while row < len(matrix) and column >= 0:
            if matrix[row][column] == target:
                return True
            if matrix[row][column] > target:
                column -= 1
            else:
                row += 1
        return False

    def meeting_rooms_ii(self, intervals):
        starts = sorted(start for start, _ in intervals)
        ends = sorted(end for _, end in intervals)
        rooms = end_index = 0
        for start in starts:
            if start < ends[end_index]:
                rooms += 1
            else:
                end_index += 1
        return rooms

    def perfect_squares(self, n):
        dp = [0] + [float('inf')] * n
        for value in range(1, n + 1):
            square = 1
            while square * square <= value:
                dp[value] = min(dp[value], dp[value - square * square] + 1)
                square += 1
        return dp[n]

    def move_zeroes(self, nums):
        write = 0
        for value in nums:
            if value:
                nums[write] = value
                write += 1
        nums[write:] = [0] * (len(nums) - write)

    def find_duplicate(self, nums):
        slow = fast = nums[0]
        while True:
            slow, fast = nums[slow], nums[nums[fast]]
            if slow == fast:
                break
        finder = 0
        while finder != slow:
            finder, slow = nums[finder], nums[slow]
        return finder

    def lis(self, nums):
        tails = []
        for value in nums:
            left, right = 0, len(tails)
            while left < right:
                mid = (left + right) // 2
                if tails[mid] < value:
                    left = mid + 1
                else:
                    right = mid
            if left == len(tails):
                tails.append(value)
            else:
                tails[left] = value
        return len(tails)

    def remove_invalid_parentheses(self, s):
        answer, queue, visited = [], deque([s]), {s}
        found = False
        while queue and not found:
            for _ in range(len(queue)):
                current = queue.popleft()
                balance = 0
                valid = True
                for char in current:
                    balance += 1 if char == '(' else -1 if char == ')' else 0
                    if balance < 0:
                        valid = False
                        break
                if valid and balance == 0:
                    answer.append(current)
                    found = True
                if not found:
                    for i, char in enumerate(current):
                        if char in '()' and (i == 0 or current[i - 1] != char):
                            candidate = current[:i] + current[i + 1:]
                            if candidate not in visited:
                                visited.add(candidate)
                                queue.append(candidate)
        return answer

    def stock_with_cooldown(self, prices):
        hold, sold, rest = float('-inf'), 0, 0
        for price in prices:
            hold, sold, rest = max(hold, rest - price), hold + price, max(rest, sold)
        return max(sold, rest)

    def burst_balloons(self, nums):
        values = [1] + nums + [1]
        dp = [[0] * len(values) for _ in values]
        for gap in range(2, len(values)):
            for left in range(len(values) - gap):
                right = left + gap
                dp[left][right] = max(values[left] * values[mid] * values[right] + dp[left][mid] + dp[mid][right] for mid in range(left + 1, right))
        return dp[0][-1]

    def coin_change(self, coins, amount):
        dp = [0] + [amount + 1] * amount
        for value in range(1, amount + 1):
            dp[value] = min((dp[value - coin] + 1 for coin in coins if coin <= value), default=amount + 1)
        return -1 if dp[amount] > amount else dp[amount]

    def house_robber_tree(self, root):
        def solve(node):
            if not node:
                return 0, 0
            left_rob, left_skip = solve(node.left)
            right_rob, right_skip = solve(node.right)
            return node.val + left_skip + right_skip, max(left_rob, left_skip) + max(right_rob, right_skip)
        return max(solve(root))

    def count_bits(self, n):
        answer = [0] * (n + 1)
        for value in range(1, n + 1):
            answer[value] = answer[value >> 1] + (value & 1)
        return answer

    def counting_bits(self, n):
        return self.count_bits(n)

    def top_k_frequent(self, nums, k):
        return [value for value, _ in Counter(nums).most_common(k)]

    def decode_string(self, s):
        numbers, strings = [], []
        current, number = '', 0
        for char in s:
            if char.isdigit():
                number = number * 10 + int(char)
            elif char == '[':
                numbers.append(number)
                strings.append(current)
                current, number = '', 0
            elif char == ']':
                current = strings.pop() + current * numbers.pop()
            else:
                current += char
        return current

    def evaluate_division(self, equations, values, queries):
        graph = defaultdict(list)
        for (left, right), value in zip(equations, values):
            graph[left].append((right, value))
            graph[right].append((left, 1 / value))
        answer = []
        for start, end in queries:
            queue = deque([(start, 1.0)])
            visited = {start}
            result = -1.0
            while queue:
                node, product = queue.popleft()
                if node == end:
                    result = product
                    break
                for neighbor, ratio in graph[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, product * ratio))
            answer.append(result)
        return answer

    def reconstruct_queue(self, people):
        answer = []
        for height, position in sorted(people, key=lambda item: (-item[0], item[1])):
            answer.insert(position, [height, position])
        return answer

    def can_partition(self, nums):
        total = sum(nums)
        if total % 2:
            return False
        target, possible = total // 2, {0}
        for value in nums:
            possible |= {current + value for current in possible if current + value <= target}
        return target in possible

    def path_sum(self, root, target_sum):
        prefix = Counter({0: 1})
        def dfs(node, current):
            if not node:
                return 0
            current += node.val
            count = prefix[current - target_sum]
            prefix[current] += 1
            count += dfs(node.left, current) + dfs(node.right, current)
            prefix[current] -= 1
            return count
        return dfs(root, 0)

    def find_anagrams(self, s, p):
        need, window, answer = Counter(p), Counter(), []
        for right, char in enumerate(s):
            window[char] += 1
            if right >= len(p):
                left = s[right - len(p)]
                window[left] -= 1
                if not window[left]:
                    del window[left]
            if window == need:
                answer.append(right - len(p) + 1)
        return answer

    def disappeared_numbers(self, nums):
        for value in nums:
            index = abs(value) - 1
            nums[index] = -abs(nums[index])
        return [index + 1 for index, value in enumerate(nums) if value > 0]

    def hamming_distance(self, x, y):
        return (x ^ y).bit_count()

    def target_sum(self, nums, target):
        ways = {0: 1}
        for value in nums:
            next_ways = defaultdict(int)
            for total, count in ways.items():
                next_ways[total + value] += count
                next_ways[total - value] += count
            ways = next_ways
        return ways[target]

    def convert_bst(self, root):
        total = 0
        def visit(node):
            nonlocal total
            if not node:
                return
            visit(node.right)
            total += node.val
            node.val = total
            visit(node.left)
        visit(root)
        return root

    def diameter_tree(self, root):
        answer = 0
        def depth(node):
            nonlocal answer
            if not node:
                return 0
            left, right = depth(node.left), depth(node.right)
            answer = max(answer, left + right)
            return 1 + max(left, right)
        depth(root)
        return answer

    def subarray_sum_k(self, nums, k):
        prefix, answer, seen = 0, 0, Counter({0: 1})
        for value in nums:
            prefix += value
            answer += seen[prefix - k]
            seen[prefix] += 1
        return answer

    def shortest_unsorted_subarray(self, nums):
        sorted_nums = sorted(nums)
        left = next((i for i, pair in enumerate(zip(nums, sorted_nums)) if pair[0] != pair[1]), len(nums))
        right = next((i for i, pair in enumerate(zip(nums[::-1], sorted_nums[::-1])) if pair[0] != pair[1]), len(nums))
        return 0 if left == len(nums) else len(nums) - left - right

    def queue_reconstruction(self, people):
        answer = []
        for height, count in sorted(people, key=lambda person: (-person[0], person[1])):
            answer.insert(count, [height, count])
        return answer

    def partition_equal_subset(self, nums):
        total = sum(nums)
        if total % 2:
            return False
        possible = 1
        target = total // 2
        for value in nums:
            possible |= possible << value
        return bool((possible >> target) & 1)

    def path_sum_iii(self, root, target):
        prefix = Counter({0: 1})
        def visit(node, current):
            if not node:
                return 0
            current += node.val
            found = prefix[current - target]
            prefix[current] += 1
            found += visit(node.left, current) + visit(node.right, current)
            prefix[current] -= 1
            return found
        return visit(root, 0)

    def serialize_tree(self, root):
        return Codec().serialize(root)

    def merge_trees(self, root1, root2):
        if not root1:
            return root2
        if not root2:
            return root1
        root1.val += root2.val
        root1.left = self.merge_trees(root1.left, root2.left)
        root1.right = self.merge_trees(root1.right, root2.right)
        return root1

    def task_scheduler(self, tasks, n):
        counts = Counter(tasks)
        peak = max(counts.values())
        slots = (peak - 1) * (n + 1) + sum(value == peak for value in counts.values())
        return max(len(tasks), slots)

    def palindromic_substrings(self, s):
        answer = 0
        for center in range(2 * len(s) - 1):
            left, right = center // 2, (center + 1) // 2
            while left >= 0 and right < len(s) and s[left] == s[right]:
                answer += 1
                left -= 1
                right += 1
        return answer

    def daily_temperatures(self, temperatures):
        answer, stack = [0] * len(temperatures), []
        for index, temperature in enumerate(temperatures):
            while stack and temperature > temperatures[stack[-1]]:
                previous = stack.pop()
                answer[previous] = index - previous
            stack.append(index)
        return answer


class LRUCache:
    def __init__(self, capacity):
        from collections import OrderedDict
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)


class MinStack:
    def __init__(self):
        self.data = []
        self.minimum = []

    def push(self, value):
        self.data.append(value)
        self.minimum.append(min(value, self.minimum[-1] if self.minimum else value))

    def pop(self):
        self.minimum.pop()
        return self.data.pop()

    def top(self):
        return self.data[-1]

    def get_min(self):
        return self.minimum[-1]


class Trie:
    def __init__(self):
        self.children = {}
        self.terminal = False

    def insert(self, word):
        node = self
        for char in word:
            node = node.children.setdefault(char, Trie())
        node.terminal = True

    def search(self, word):
        node = self
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.terminal

    def starts_with(self, prefix):
        node = self
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


class Codec:
    def serialize(self, root):
        values = []
        def visit(node):
            if not node:
                values.append('#')
                return
            values.append(str(node.val))
            visit(node.left)
            visit(node.right)
        visit(root)
        return ','.join(values)

    def deserialize(self, data):
        values = iter(data.split(','))
        def build():
            value = next(values)
            if value == '#':
                return None
            node = TreeNode(int(value))
            node.left, node.right = build(), build()
            return node
        return build()
