# Minimum Lights to Illuminate a Road
# Date: 2026-12-28
# Difficulty: Medium
# Topics: Array, Prefix Sum
# LeetCode: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
#
# Problem:
# Given lights of length n, a working bulb at i with lights[i] = v > 0
# illuminates positions max(0, i - v) to min(n - 1, i + v). An additional
# bulb installed at j illuminates max(0, j - 1) to min(n - 1, j + 1).
# Return the minimum number of additional bulbs so every position is visible.
#
# Example 1:
# Input: lights = [0,0,0,0]
# Output: 2
#
# Example 2:
# Input: lights = [0,0,0,2,0]
# Output: 1
#
# Constraints:
# 1 <= n == lights.length <= 10^5
# 0 <= lights[i] <= n
#
# Approach:
# Mark coverage of existing bulbs with a difference array, then scan left
# to right. At the first uncovered position i, install a bulb at i + 1
# (or at i near the right edge), which covers i through i + 2. This greedy
# choice is optimal for covering points with length 3 intervals, since any
# solution must cover i with a bulb at i - 1, i, or i + 1, and i + 1 reaches
# furthest right.
# Time: O(n), Space: O(n) for the difference array.

from typing import List


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        covered = [False] * n
        running = 0
        for i in range(n):
            running += diff[i]
            covered[i] = running > 0

        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                ans += 1
                i += 3
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.minLights([0, 0, 0, 0]) == 2
    assert sol.minLights([0, 0, 0, 2, 0]) == 1
    assert sol.minLights([0]) == 1
    assert sol.minLights([1]) == 0
    assert sol.minLights([0, 0, 0]) == 1
    assert sol.minLights([0, 0, 0, 0, 0, 0, 0]) == 3
    print("All tests passed")
