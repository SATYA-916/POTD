# Ugly Number III
# Date: 2026-12-01
# Difficulty: Medium
# Topics: Math, Binary Search, Combinatorics, Number Theory, Least Common Multiple,
#         Euclidean Algorithm, Greatest Common Divisor, Inclusion-Exclusion Principle
# LeetCode: https://leetcode.com/problems/ugly-number-iii/
#
# Problem:
# An ugly number is a positive integer that is divisible by a, b, or c.
# Given four integers n, a, b, and c, return the nth ugly number.
#
# Example 1:
#   Input: n = 3, a = 2, b = 3, c = 5
#   Output: 4
#   Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.
#
# Example 2:
#   Input: n = 4, a = 2, b = 3, c = 4
#   Output: 6
#   Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.
#
# Example 3:
#   Input: n = 5, a = 2, b = 11, c = 13
#   Output: 10
#   Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.
#
# Constraints:
#   1 <= n, a, b, c <= 10^9
#   1 <= a * b * c <= 10^18
#   It is guaranteed that the result will be in range [1, 2 * 10^9].
#
# Approach:
# Binary search the answer x. Count how many ugly numbers are <= x using
# inclusion-exclusion:
#   count(x) = x/a + x/b + x/c
#            - x/lcm(a,b) - x/lcm(b,c) - x/lcm(a,c)
#            + x/lcm(a,b,c)
# Find the smallest x with count(x) >= n. Python's math.lcm handles the
# (potentially huge) lcm values exactly.
#
# Time Complexity: O(log(2 * 10^9)) binary search steps, each O(1).
# Space Complexity: O(1).
from math import gcd


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x // gcd(x, y) * y

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count(x: int) -> int:
            return (
                x // a + x // b + x // c
                - x // ab - x // bc - x // ac
                + x // abc
            )

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    assert sol.nthUglyNumber(3, 2, 3, 5) == 4
    assert sol.nthUglyNumber(4, 2, 3, 4) == 6
    assert sol.nthUglyNumber(5, 2, 11, 13) == 10
    assert sol.nthUglyNumber(1, 2, 3, 5) == 2
    assert sol.nthUglyNumber(10, 2, 3, 5) == 14
    print("All sample tests passed.")
