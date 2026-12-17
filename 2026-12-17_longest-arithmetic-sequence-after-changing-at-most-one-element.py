# Longest Arithmetic Sequence After Changing At Most One Element
# Date: 2026-12-17
# Difficulty: Medium
# Topics: Array, Enumeration
# LeetCode: https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
#
# Problem:
# You are given an integer array nums. A subarray is arithmetic if the
# difference between consecutive elements in the subarray is constant.
# You can replace at most one element in nums with any integer. Then, you
# select an arithmetic subarray from nums. Return an integer denoting the
# maximum length of the arithmetic subarray you can select.
#
# Example 1:
# Input: nums = [9,7,5,10,1]
# Output: 5
# Explanation: Replace nums[3] = 10 with 3. The array becomes [9, 7, 5, 3, 1].
#
# Example 2:
# Input: nums = [1,2,6,7]
# Output: 3
# Explanation: Replace nums[0] = 1 with -2. The array becomes [-2, 2, 6, 7].
# Select the subarray [-2, 2, 6], which is arithmetic with difference 4.
#
# Constraints:
# 4 <= nums.length <= 10^5
# 1 <= nums[i] <= 10^5
#
# Approach:
# Precompute, for every index, the length of the longest arithmetic run
# ending there and the length of the longest arithmetic run starting there.
# With no replacement, the answer is the longest such run. If the replaced
# element sits at an end of the chosen subarray, it extends a run by one.
# If it sits in the middle at index k, the parts on both sides must share
# one common difference d and satisfy nums[k + 1] - nums[k - 1] == 2 * d,
# so the maximal runs on both sides can be joined through k. When the two
# maximal runs have different differences, one side can be shortened to a
# single element, which drops its difference constraint; those cases are
# checked too. Any three elements can be made arithmetic by replacing an
# end element, giving a floor of min(n, 3).
#
# Time complexity: O(n)
# Space complexity: O(n)

from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        # left[i]: length of the longest arithmetic run ending at i.
        left = [1] * n
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # right[i]: length of the longest arithmetic run starting at i.
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if i + 2 < n and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        # No replacement, or the replaced element extends a run at its end.
        ans = min(n, max(left) + 1)
        ans = max(ans, 3)

        # Replaced element in the middle, at index k.
        for k in range(1, n - 1):
            a = left[k - 1]
            b = right[k + 1]
            gap = nums[k + 1] - nums[k - 1]
            d_left = nums[k - 1] - nums[k - 2] if a >= 2 else None
            d_right = nums[k + 2] - nums[k + 1] if b >= 2 else None

            if a >= 2 and b >= 2:
                if d_left == d_right and gap == 2 * d_left:
                    ans = max(ans, a + 1 + b)
                # Shorten one side to a single element to drop its
                # difference constraint.
                if gap == 2 * d_right:
                    ans = max(ans, 1 + 1 + b)
                if gap == 2 * d_left:
                    ans = max(ans, a + 1 + 1)
            elif a >= 2:
                if gap == 2 * d_left:
                    ans = max(ans, a + 1 + 1)
            elif b >= 2:
                if gap == 2 * d_right:
                    ans = max(ans, 1 + 1 + b)
            else:
                if gap % 2 == 0:
                    ans = max(ans, 3)

        return min(ans, n)


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestArithmetic([9, 7, 5, 10, 1]) == 5
    assert sol.longestArithmetic([1, 2, 6, 7]) == 3
    assert sol.longestArithmetic([1, 2, 3, 4]) == 4
    assert sol.longestArithmetic([1, 3, 5, 100, 9, 11, 13]) == 7
    assert sol.longestArithmetic([5, 5, 5, 5]) == 4
    print("All tests passed.")
