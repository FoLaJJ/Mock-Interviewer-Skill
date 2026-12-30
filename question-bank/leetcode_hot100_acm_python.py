"""Runnable ACM examples for selected Hot 100 drills."""

import sys

from leetcode_hot100_python import Hot100


def solve_two_sum(data):
    values = list(map(int, data.split()))
    if not values:
        return ""
    n, target = values[0], values[1]
    answer = Hot100().two_sum(values[2:2 + n], target)
    return f"{answer[0]} {answer[1]}\n"


def solve_meeting_rooms(data):
    values = list(map(int, data.split()))
    if not values:
        return "0\n"
    n = values[0]
    intervals = [values[i:i + 2] for i in range(1, 1 + 2 * n, 2)]
    answer = Hot100().meeting_rooms_ii(intervals)
    return f"{answer}\n"


def main():
    data = sys.stdin.read()
    print(solve_two_sum(data), end="")


if __name__ == "__main__":
    main()
