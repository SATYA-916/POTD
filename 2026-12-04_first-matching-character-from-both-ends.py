# LeetCode Problem of the Day
# Title: First Matching Character From Both Ends
# Date: 2026-12-04
# Difficulty: Easy
# Topics: Two Pointers, String
# Link: https://leetcode.com/problems/first-matching-character-from-both-ends/
#
# Problem Statement:
# You are given a string s of length n consisting of lowercase English letters.
# Return the smallest index i such that s[i] == s[n - i - 1].
# If no such index exists, return -1.
#
# Example 1:
#   Input: s = "abcacbd"
#   Output: 1
#   Explanation: At index i = 1, s[1] and s[5] are both 'b'.
#   No smaller index satisfies the condition, so the answer is 1.
#
# Example 2:
#   Input: s = "abc"
#   Output: 1
#   Explanation: At index i = 1, the two compared positions coincide,
#   so both characters are 'b'.
#
# Example 3:
#   Input: s = "abcdab"
#   Output: -1
#   Explanation: For every index i, the characters at positions i and
#   n - i - 1 are different.
#
# Constraints:
#   1 <= n == s.length <= 100
#   s consists of lowercase English letters.
#
# Approach:
# Scan i from 0 upward and return the first index where s[i] equals the
# character mirrored from the other end, s[n - 1 - i]. The first match
# found is the smallest such index by construction. Note the middle
# character of an odd-length string always matches itself, so an answer
# always exists for odd n.
#
# Time Complexity: O(n)
# Space Complexity: O(1)


class Solution:
    def firstMatchingCharacter(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - 1 - i]:
                return i
        return -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.firstMatchingCharacter("abcacbd") == 1
    assert sol.firstMatchingCharacter("abc") == 1
    assert sol.firstMatchingCharacter("abcdab") == -1
    assert sol.firstMatchingCharacter("a") == 0
    assert sol.firstMatchingCharacter("ab") == -1
    assert sol.firstMatchingCharacter("aa") == 0
    print("All sample tests passed.")
