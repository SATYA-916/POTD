# Minimum Cost to Divide Array Into Subarrays
# Date: 2026-12-18
# Difficulty: Hard
# Topics: Array, Dynamic Programming, Prefix Sum, Li Chao Tree
# LeetCode: https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
#
# Problem statement:
# Given integer arrays nums and cost of the same size and an integer k,
# divide nums into subarrays. The cost of the i-th subarray nums[l..r] is
# (nums[0] + nums[1] + ... + nums[r] + k * i) multiplied by
# (cost[l] + cost[l + 1] + ... + cost[r]), where i is the order of the
# subarray starting from 1. Return the minimum possible total cost.
#
# Example 1:
# Input: nums = [3,1,4], cost = [4,6,6], k = 1
# Output: 110
# Explanation: Divide into [3,1] and [4]. Their costs are
# (3 + 1 + 1 * 1) * (4 + 6) = 50 and (3 + 1 + 4 + 1 * 2) * 6 = 60.
#
# Example 2:
# Input: nums = [4,8,5,1,14,2,2,12,1], cost = [7,2,8,4,2,2,1,1,2], k = 7
# Output: 985
# Explanation: Divide into [4,8,5,1], [14,2,2], and [12,1], with costs
# 525, 250, and 210.
#
# Constraints:
# 1 <= nums.length <= 1000
# cost.length == nums.length
# 1 <= nums[i], cost[i] <= 1000
# 1 <= k <= 1000
#
# Approach:
# Let P and C be prefix sums of nums and cost. A segment ending at r and
# starting after j, when it is the t-th segment, costs
# (P[r] + k * t) * (C[r] - C[j]).
# The k part over all segments equals k times the sum, over each segment,
# of the cost of that segment and every later segment, because the cost of
# the t-th segment is counted once for each of the first t suffixes. So the
# same total is obtained by charging a segment
# P[r] * (C[r] - C[j]) + k * (C[n] - C[j]), which no longer depends on t.
# With dp[r] as the best total for the first r elements:
# dp[r] = P[r] * C[r] + k * C[n] + min over j < r of (dp[j] - (P[r] + k) * C[j]).
# Each j gives a line with slope -C[j] and intercept dp[j], queried at
# x = P[r] + k. Slopes are added in decreasing order and queries increase,
# so a monotone convex hull trick deque gives each step in amortized O(1).
#
# Time complexity: O(n)
# Space complexity: O(n)

from collections import deque
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        # Lines are (slope, intercept); slope = -pref_cost[j], intercept = dp[j].
        hull = deque()
        hull.append((0, 0))

        def value(line, x):
            return line[0] * x + line[1]

        def is_redundant(first, second, third):
            # True when second is never better than both neighbours.
            # Intersection(first, second) >= intersection(second, third),
            # compared with integer cross multiplication. Both denominators
            # below are positive because slopes strictly decrease.
            return (second[1] - first[1]) * (second[0] - third[0]) >= (
                third[1] - second[1]
            ) * (first[0] - second[0])

        dp = 0
        for r in range(1, n + 1):
            x = pref_num[r] + k
            while len(hull) >= 2 and value(hull[0], x) >= value(hull[1], x):
                hull.popleft()
            dp = pref_num[r] * pref_cost[r] + k * pref_cost[n] + value(hull[0], x)

            if r < n:
                new_line = (-pref_cost[r], dp)
                while len(hull) >= 2 and is_redundant(hull[-2], hull[-1], new_line):
                    hull.pop()
                hull.append(new_line)

        return dp


if __name__ == "__main__":
    solution = Solution()
    assert solution.minimumCost([3, 1, 4], [4, 6, 6], 1) == 110
    assert (
        solution.minimumCost(
            [4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7
        )
        == 985
    )
    assert solution.minimumCost([5], [3], 2) == (5 + 2) * 3
    print("All sample tests passed.")
