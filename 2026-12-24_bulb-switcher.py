# Bulb Switcher
# Date: 2026-12-24
# Difficulty: Medium
# Topics: Math, Brainteaser
# LeetCode: https://leetcode.com/problems/bulb-switcher/
#
# Problem statement:
# There are n bulbs that are initially off. You first turn on all the bulbs,
# then you turn off every second bulb.
# On the third round, you toggle every third bulb (turning on if it is off or
# turning off if it is on). For the ith round, you toggle every i bulb. For
# the nth round, you only toggle the last bulb.
# Return the number of bulbs that are on after n rounds.
#
# Example 1:
# Input: n = 3
# Output: 1
# Explanation: At first, the three bulbs are [off, off, off].
# After the first round, the three bulbs are [on, on, on].
# After the second round, the three bulbs are [on, off, on].
# After the third round, the three bulbs are [on, off, off].
# So you should return 1 because there is only one bulb is on.
#
# Example 2:
# Input: n = 0
# Output: 0
#
# Example 3:
# Input: n = 1
# Output: 1
#
# Constraints:
# 0 <= n <= 10^9
#
# Approach:
# Bulb k is toggled once for each divisor of k, so it ends on exactly when k
# has an odd number of divisors. That happens exactly for perfect squares,
# because divisors pair up except for the square root of a square. So the
# answer is the count of perfect squares up to n, which is floor(sqrt(n)).
# Using integer square root avoids floating point precision issues.
#
# Time complexity: O(1)
# Space complexity: O(1)

from math import isqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return isqrt(n)


if __name__ == "__main__":
    solution = Solution()
    assert solution.bulbSwitch(3) == 1
    assert solution.bulbSwitch(0) == 0
    assert solution.bulbSwitch(1) == 1
    assert solution.bulbSwitch(4) == 2
    assert solution.bulbSwitch(10**9) == 31622
    print("All tests passed.")
