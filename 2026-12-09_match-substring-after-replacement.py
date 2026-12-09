# Match Substring After Replacement
# Date: 2026-12-09
# Difficulty: Hard
# Topics: Array, Hash Table, String, String Matching
# LeetCode URL: https://leetcode.com/problems/match-substring-after-replacement/
#
# Problem:
# You are given two strings s and sub. You are also given a 2D character
# array mappings where mappings[i] = [old_i, new_i] indicates that you may
# replace a character old_i of sub with new_i, any number of times.
# Each character in sub cannot be replaced more than once.
# Return true if it is possible to make sub a substring of s by replacing
# zero or more characters according to mappings. Otherwise, return false.
# A substring is a contiguous non-empty sequence of characters within a string.
#
# Example 1:
#   Input: s = "fool3e7bar", sub = "leet",
#          mappings = [["e","3"],["t","7"],["t","8"]]
#   Output: true
#   Explanation: Replace the first 'e' in sub with '3' and 't' in sub with '7'.
#   Now sub = "l3e7" is a substring of s, so we return true.
#
# Example 2:
#   Input: s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
#   Output: false
#   Explanation: The string "f00l" is not a substring of s and no replacements
#   can be made. Note that we cannot replace '0' with 'o'.
#
# Example 3:
#   Input: s = "Fool33tbaR", sub = "leetd",
#          mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
#   Output: true
#   Explanation: Replace the first and second 'e' in sub with '3' and 'd' in
#   sub with 'b'. Now sub = "l33tb" is a substring of s, so we return true.
#
# Constraints:
#   1 <= sub.length <= s.length <= 5000
#   0 <= mappings.length <= 1000
#   mappings[i].length == 2
#   old_i != new_i
#   s and sub consist of uppercase and lowercase English letters and digits.
#   old_i and new_i are either uppercase or lowercase English letters or digits.
#
# Approach:
# Build, for every character c, the set of characters it may turn into:
# itself, plus every new char from a mapping [c, new]. Then try every
# starting position i in s and check whether sub can be transformed into
# s[i : i + len(sub)] character by character. Each character of sub is
# examined at most once per alignment, so the "replace at most once" rule
# is satisfied automatically.
#
# Time complexity: O(|s| * |sub|) worst case (early exit on first mismatch).
# Space complexity: O(|mappings|) for the replacement sets.

from typing import List


class Solution:
    def matchReplacement(
        self, s: str, sub: str, mappings: List[List[str]]
    ) -> bool:
        # allowed[c] = set of characters c may become (including c itself).
        allowed = {}
        for old, new in mappings:
            allowed.setdefault(old, set()).add(new)

        m = len(sub)
        for start in range(len(s) - m + 1):
            ok = True
            for j in range(m):
                ch = sub[j]
                target = s[start + j]
                if target != ch and target not in allowed.get(ch, ()):
                    ok = False
                    break
            if ok:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    # Example 1
    assert sol.matchReplacement(
        "fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]]
    ) is True
    # Example 2
    assert sol.matchReplacement("fooleetbar", "f00l", [["o", "0"]]) is False
    # Example 3
    assert sol.matchReplacement(
        "Fool33tbaR",
        "leetd",
        [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]],
    ) is True
    # No replacement needed
    assert sol.matchReplacement("abc", "abc", []) is True
    # No replacement possible
    assert sol.matchReplacement("abc", "abd", []) is False
    # Single character replaced
    assert sol.matchReplacement("a", "b", [["b", "a"]]) is True
    # Mapping direction is one-way only
    assert sol.matchReplacement("a", "b", [["a", "b"]]) is False
    # Whole string replaced character by character
    assert sol.matchReplacement("ab", "ba", [["b", "a"], ["a", "b"]]) is True
    print("All self-tests passed.")
