# Second Largest Digit in a String
# Date: 2027-01-02
# Difficulty: Easy
# Topics: Hash Table, String
# LeetCode: https://leetcode.com/problems/second-largest-digit-in-a-string/
#
# Problem:
# Given an alphanumeric string s, return the second largest numerical digit
# that appears in s, or -1 if it does not exist.
# An alphanumeric string consists of lowercase English letters and digits.
#
# Example 1:
# Input: s = "dfa12321afd"
# Output: 2
# Explanation: The digits that appear in s are [1, 2, 3].
# The second largest digit is 2.
#
# Example 2:
# Input: s = "abc1111"
# Output: -1
# Explanation: The digits that appear in s are [1].
# There is no second largest digit.
#
# Constraints:
# 1 <= s.length <= 500
# s consists of only lowercase English letters and digits.
#
# Approach:
# Scan the string once while tracking the largest and second largest
# distinct digits seen so far. A digit equal to the largest is ignored,
# a larger digit pushes the old largest down to second place, and any
# other digit can only replace the second largest.
# Time complexity: O(n)
# Space complexity: O(1)


class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        second = -1
        for ch in s:
            if ch.isdigit():
                digit = int(ch)
                if digit > largest:
                    second = largest
                    largest = digit
                elif largest > digit > second:
                    second = digit
        return second


if __name__ == "__main__":
    solution = Solution()
    assert solution.secondHighest("dfa12321afd") == 2
    assert solution.secondHighest("abc1111") == -1
    assert solution.secondHighest("a") == -1
    assert solution.secondHighest("09") == 0
    assert solution.secondHighest("987") == 8
    print("All tests passed")
