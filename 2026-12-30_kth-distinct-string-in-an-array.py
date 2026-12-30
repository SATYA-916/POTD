# Kth Distinct String in an Array
# Date: 2026-12-30
# Difficulty: Easy
# Topics: Array, Hash Table, String, Counting
# LeetCode: https://leetcode.com/problems/kth-distinct-string-in-an-array/
#
# Problem:
# A distinct string is a string that is present only once in an array.
# Given an array of strings arr, and an integer k, return the kth distinct
# string present in arr. If there are fewer than k distinct strings, return
# an empty string "".
# Note that the strings are considered in the order in which they appear in
# the array.
#
# Example 1:
# Input: arr = ["d","b","c","b","c","a"], k = 2
# Output: "a"
# Explanation: The only distinct strings in arr are "d" and "a". "d" appears
# 1st, so it is the 1st distinct string. "a" appears 2nd, so it is the 2nd
# distinct string. Since k == 2, "a" is returned.
#
# Example 2:
# Input: arr = ["aaa","aa","a"], k = 1
# Output: "aaa"
# Explanation: All strings in arr are distinct, so the 1st string "aaa" is
# returned.
#
# Example 3:
# Input: arr = ["a","b","a"], k = 3
# Output: ""
# Explanation: The only distinct string is "b". Since there are fewer than
# 3 distinct strings, we return an empty string "".
#
# Constraints:
# 1 <= k <= arr.length <= 1000
# 1 <= arr[i].length <= 5
# arr[i] consists of lowercase English letters.
#
# Approach:
# Count occurrences of every string with a hash map. Then scan arr in its
# original order, decrementing k each time a string with count 1 is seen.
# When k reaches 0, that string is the kth distinct one. If the scan ends
# first, fewer than k distinct strings exist, so return "".
#
# Time complexity: O(n), where n is len(arr).
# Space complexity: O(n) for the frequency map.

from collections import Counter
from typing import List


class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        counts = Counter(arr)
        for s in arr:
            if counts[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""


if __name__ == "__main__":
    sol = Solution()
    assert sol.kthDistinct(["d", "b", "c", "b", "c", "a"], 2) == "a"
    assert sol.kthDistinct(["aaa", "aa", "a"], 1) == "aaa"
    assert sol.kthDistinct(["a", "b", "a"], 3) == ""
    print("All sample tests passed.")
