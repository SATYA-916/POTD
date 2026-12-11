# Subsequence After One Replacement
# Date: 2026-12-11
# Difficulty: Medium
# Topics: Two Pointers, String
# LeetCode: https://leetcode.com/problems/subsequence-after-one-replacement/
#
# Problem:
# You are given two strings s and t consisting of lowercase English letters.
# You may choose at most one index in s and replace the character at that
# index with any lowercase English letter. Return true if it is possible to
# make s a subsequence of t; otherwise, return false.
#
# Example 1:
# Input: s = "cat", t = "chat"
# Output: true
# Explanation: Replace s[1] from 'a' to 'h'. The resulting string is "cht",
# which is a subsequence of "chat".
#
# Example 2:
# Input: s = "plane", t = "apple"
# Output: false
# Explanation: Even after replacing any one character in s, it is impossible
# to make s a subsequence of t.
#
# Constraints:
# 1 <= s.length, t.length <= 10^5
# s and t consist only of lowercase English letters.
#
# Approach:
# A replaced character can be any letter, so it can match any single
# character of t. So we need to embed s into t allowing at most one
# position of s to consume an arbitrary character of t.
# Precompute, for each position i of s, the earliest index in t where the
# prefix s[:i + 1] can be matched (greedy left to right), and the latest
# index in t where the suffix s[i:] can be matched (greedy right to left).
# If the whole s already matches, return True. Otherwise try each index k
# as the replaced one: it works when the prefix before k ends at some
# index p in t, the suffix after k starts at some index q in t, and there
# is at least one character of t strictly between p and q for the replaced
# character to consume.
#
# Time complexity: O(|s| + |t|)
# Space complexity: O(|s|)


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pre[i]: earliest index in t matching s[i] after s[:i] matched.
        pre = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pre[i] = j
            j += 1
        if pre[-1] < m:
            return True

        # suf[i]: latest index in t matching s[i] before s[i + 1:] matched.
        suf = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1

        for k in range(n):
            left = pre[k - 1] if k > 0 else -1
            if k > 0 and left == m:
                continue
            right = suf[k + 1] if k + 1 < n else m
            if k + 1 < n and right == -1:
                continue
            if right - left >= 2:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.canMakeSubsequence("cat", "chat") is True
    assert sol.canMakeSubsequence("plane", "apple") is False
    assert sol.canMakeSubsequence("a", "b") is True
    assert sol.canMakeSubsequence("abc", "abc") is True
    assert sol.canMakeSubsequence("abcd", "abc") is False
    assert sol.canMakeSubsequence("ba", "ab") is False
    assert sol.canMakeSubsequence("acb", "bac") is False
    assert sol.canMakeSubsequence("xyz", "axbyc") is True
    print("All tests passed.")
