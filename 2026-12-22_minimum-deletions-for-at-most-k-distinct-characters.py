# Minimum Deletions for At Most K Distinct Characters
# Date: 2026-12-22
# Difficulty: Easy
# Topics: Hash Table, String, Greedy, Sorting, Counting
# URL: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
#
# Problem:
# You are given a string s consisting of lowercase English letters, and an
# integer k. Delete some (possibly none) characters so that the number of
# distinct characters in the resulting string is at most k. Return the
# minimum number of deletions required.
#
# Example 1:
# Input: s = "abc", k = 2
# Output: 1
#
# Example 2:
# Input: s = "aabb", k = 2
# Output: 0
#
# Example 3:
# Input: s = "yyyzz", k = 1
# Output: 2
#
# Constraints:
# 1 <= s.length <= 16
# 1 <= k <= 16
# s consists only of lowercase English letters.
#
# Approach:
# Count the frequency of each distinct character. If there are at most k
# distinct characters, no deletions are needed. Otherwise we must remove
# every occurrence of (distinct - k) characters, so greedily remove the
# characters with the smallest frequencies to minimise deletions.
# Time: O(n + d log d), where d is the number of distinct characters.
# Space: O(d).

from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values())
        excess = len(freqs) - k
        if excess <= 0:
            return 0
        return sum(freqs[:excess])


if __name__ == "__main__":
    sol = Solution()
    assert sol.minDeletion("abc", 2) == 1
    assert sol.minDeletion("aabb", 2) == 0
    assert sol.minDeletion("yyyzz", 1) == 2
    print("All samples passed.")
