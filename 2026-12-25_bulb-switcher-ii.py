# Bulb Switcher II
# Date: 2026-12-25
# Difficulty: Medium
# Topics: Math, Bit Manipulation, Depth-First Search, Breadth-First Search
# LeetCode: https://leetcode.com/problems/bulb-switcher-ii/
#
# Problem statement:
# There is a room with n bulbs labeled from 1 to n that all are turned on
# initially, and four buttons on the wall. Each of the four buttons has a
# different functionality where:
#   Button 1: Flips the status of all the bulbs.
#   Button 2: Flips the status of all the bulbs with even labels (2, 4, ...).
#   Button 3: Flips the status of all the bulbs with odd labels (1, 3, ...).
#   Button 4: Flips the status of all the bulbs with a label j = 3k + 1
#             where k = 0, 1, 2, ... (1, 4, 7, 10, ...).
# You must make exactly presses button presses in total. For each press,
# you may pick any of the four buttons to press.
# Given the two integers n and presses, return the number of different
# possible statuses after performing all presses button presses.
#
# Example 1:
# Input: n = 1, presses = 1
# Output: 2
# Explanation: Status can be [off] by pressing button 1, or [on] by
# pressing button 2.
#
# Example 2:
# Input: n = 2, presses = 1
# Output: 3
# Explanation: Status can be [off, off], [on, off], or [off, on].
#
# Example 3:
# Input: n = 3, presses = 1
# Output: 4
# Explanation: Status can be [off, off, off], [on, off, on],
# [off, on, off], or [off, on, on].
#
# Constraints:
# 1 <= n <= 1000
# 0 <= presses <= 1000
#
# Approach:
# Only the parity (odd or even) of how many times each button is pressed
# affects the final status, so there are just 2^4 = 16 parity combinations
# to consider. A combination with k odd buttons is reachable in exactly
# presses presses iff k <= presses and k and presses have the same parity:
# press each odd button once, then waste the remaining even number of
# presses by pressing any single button twice at a time.
# The button patterns repeat with period lcm(2, 3) = 6, so the first
# min(n, 6) bulbs determine the whole status. Enumerate every reachable
# parity combination, build the resulting bitmask for those bulbs starting
# from all on, and count the distinct masks.
#
# Time complexity: O(1) -- 16 combinations, each over at most 6 bulbs.
# Space complexity: O(1) -- at most 16 masks stored.


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        m = min(n, 6)
        # affects[button][i] is True if pressing button flips bulb i + 1.
        affects = [
            [True for _ in range(m)],
            [(i + 1) % 2 == 0 for i in range(m)],
            [(i + 1) % 2 == 1 for i in range(m)],
            [(i + 1) % 3 == 1 for i in range(m)],
        ]

        statuses = set()
        for mask in range(16):
            odd_buttons = bin(mask).count("1")
            if odd_buttons > presses or (presses - odd_buttons) % 2 != 0:
                continue
            status = (1 << m) - 1  # all bulbs on
            for button in range(4):
                if mask & (1 << button):
                    for i in range(m):
                        if affects[button][i]:
                            status ^= 1 << i
            statuses.add(status)
        return len(statuses)


if __name__ == "__main__":
    solution = Solution()
    assert solution.flipLights(1, 1) == 2
    assert solution.flipLights(2, 1) == 3
    assert solution.flipLights(3, 1) == 4
    assert solution.flipLights(1, 0) == 1
    assert solution.flipLights(3, 0) == 1
    assert solution.flipLights(2, 2) == 4
    assert solution.flipLights(3, 2) == 7
    assert solution.flipLights(3, 3) == 8
    print("All tests passed.")
