# First Bad Version
# Date: 2027-01-01
# Difficulty: Easy
# Topics: Binary Search, Interactive
# LeetCode: https://leetcode.com/problems/first-bad-version/
#
# Problem statement:
# You are a product manager leading a team to develop a new product.
# Unfortunately, the latest version of your product fails the quality check.
# Since each version is developed based on the previous version, all the
# versions after a bad version are also bad.
#
# Suppose you have n versions [1, 2, ..., n] and you want to find out the
# first bad one, which causes all the following ones to be bad.
#
# You are given an API bool isBadVersion(version) which returns whether
# version is bad. Implement a function to find the first bad version.
# You should minimize the number of calls to the API.
#
# Example 1:
# Input: n = 5, bad = 4
# Output: 4
# Explanation:
# call isBadVersion(3) -> false
# call isBadVersion(5) -> true
# call isBadVersion(4) -> true
# Then 4 is the first bad version.
#
# Example 2:
# Input: n = 1, bad = 1
# Output: 1
#
# Constraints:
# 1 <= bad <= n <= 2^31 - 1
#
# Approach:
# The versions form a monotone sequence: good versions first, then bad
# versions from the first bad one onward. Binary search for the leftmost
# bad version. If the middle version is bad, the answer is at or before
# it, so keep searching the left half including mid. Otherwise the first
# bad version is strictly after mid, so search the right half.
# Time complexity: O(log n) API calls.
# Space complexity: O(1).


# The isBadVersion API is already defined for you on LeetCode.
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    # Local stand in for the LeetCode API so the samples can run here.
    _bad = None

    def isBadVersion(version: int) -> bool:
        return version >= _bad

    sol = Solution()

    _bad = 4
    assert sol.firstBadVersion(5) == 4

    _bad = 1
    assert sol.firstBadVersion(1) == 1

    # Extra checks: first version bad, last version bad, large n.
    _bad = 1
    assert sol.firstBadVersion(10) == 1

    _bad = 10
    assert sol.firstBadVersion(10) == 10

    _bad = 123456789
    assert sol.firstBadVersion(2**31 - 1) == 123456789

    print("All tests passed.")
