# Traffic Signal Color
# Date: 2026-12-27
# Difficulty: Easy
# Topics: Math, String, Simulation
# LeetCode: https://leetcode.com/problems/traffic-signal-color/
#
# Problem statement:
# You are given an integer timer representing the remaining time (in seconds)
# on a traffic signal.
# The signal follows these rules:
# - If timer == 0, the signal is "Green"
# - If timer == 30, the signal is "Orange"
# - If 30 < timer <= 90, the signal is "Red"
# Return the current state of the signal. If none of the above conditions
# are met, return "Invalid".
#
# Example 1:
# Input: timer = 60
# Output: "Red"
# Explanation: Since timer = 60, and 30 < timer <= 90, the answer is "Red".
#
# Example 2:
# Input: timer = 5
# Output: "Invalid"
# Explanation: Since timer = 5, it does not satisfy any of the given
# conditions, the answer is "Invalid".
#
# Constraints:
# 0 <= timer <= 1000
#
# Approach:
# Check each rule directly in order and fall through to "Invalid" when no
# rule matches.
# Time complexity: O(1)
# Space complexity: O(1)


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"


if __name__ == "__main__":
    solution = Solution()
    assert solution.trafficSignal(60) == "Red"
    assert solution.trafficSignal(5) == "Invalid"
    assert solution.trafficSignal(0) == "Green"
    assert solution.trafficSignal(30) == "Orange"
    assert solution.trafficSignal(90) == "Red"
    assert solution.trafficSignal(91) == "Invalid"
    print("All sample tests passed.")
