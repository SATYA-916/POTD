# Check if an Original String Exists Given Two Encoded Strings
# Date: 2026-12-21
# Difficulty: Hard
# Topics: String, Dynamic Programming
# Link: https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
#
# Problem (trimmed):
# An original string of lowercase letters is encoded by splitting it into
# non-empty substrings, optionally replacing some substrings by their lengths,
# and concatenating. Given two encoded strings s1 and s2 (lowercase letters
# and digits 1-9), return True if one original string could encode to both.
# Consecutive digits in each string do not exceed 3, and a run of digits may
# be split into several numbers in different ways.
#
# Examples:
#   s1 = "internationalization", s2 = "i18n"  -> True
#   s1 = "l123e", s2 = "44"                   -> True  ("leetcode")
#   s1 = "a5b",   s2 = "c5b"                  -> False
#
# Constraints:
#   1 <= s1.length, s2.length <= 40
#   s1 and s2 consist of digits 1-9 and lowercase English letters only.
#   The number of consecutive digits in s1 and s2 does not exceed 3.
#
# Approach:
# Memoised DFS over (i, j, diff), where diff is how many more original
# characters the consumed prefix of s1 accounts for than the consumed prefix
# of s2. A positive diff can only come from a number in s1, so those pending
# characters are wildcards: the lagging side (s2) consumes them with its next
# letter, or catches up by parsing one of its numbers. Symmetrically for a
# negative diff. When diff is 0, two letters must match exactly, and a digit
# on either side may be parsed as a number of 1 to 3 digits (every split of a
# digit run is tried). Both strings must end together with diff 0.
#
# Time:  O(n * m * D) states, D = reachable diff range, at most 3 parses each.
# Space: O(n * m * D) for the memo table.

from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0
            if diff == 0:
                if i < n and j < m and s1[i].isalpha() and s2[j].isalpha():
                    return s1[i] == s2[j] and dfs(i + 1, j + 1, 0)
                # At least one side starts with a digit (or one side ended).
                if i < n and s1[i].isdigit():
                    val = 0
                    for k in range(i, min(i + 3, n)):
                        if not s1[k].isdigit():
                            break
                        val = val * 10 + int(s1[k])
                        if dfs(k + 1, j, val):
                            return True
                if j < m and s2[j].isdigit():
                    val = 0
                    for k in range(j, min(j + 3, m)):
                        if not s2[k].isdigit():
                            break
                        val = val * 10 + int(s2[k])
                        if dfs(i, k + 1, -val):
                            return True
                return False
            if diff > 0:
                # s2 is behind; its next token must cover pending wildcards.
                if j == m:
                    return False
                if s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)
                val = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        return True
                return False
            # diff < 0: s1 is behind.
            if i == n:
                return False
            if s1[i].isalpha():
                return dfs(i + 1, j, diff + 1)
            val = 0
            for k in range(i, min(i + 3, n)):
                if not s1[k].isdigit():
                    break
                val = val * 10 + int(s1[k])
                if dfs(k + 1, j, diff + val):
                    return True
            return False

        return dfs(0, 0, 0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.possiblyEquals("internationalization", "i18n") is True
    assert sol.possiblyEquals("l123e", "44") is True
    assert sol.possiblyEquals("a5b", "c5b") is False
    assert sol.possiblyEquals("abc", "abc") is True
    assert sol.possiblyEquals("abc", "abd") is False
    assert sol.possiblyEquals("3", "3") is True
    assert sol.possiblyEquals("12", "3") is True    # 1 + 2 = 3
    assert sol.possiblyEquals("12", "12") is True
    assert sol.possiblyEquals("a2", "3") is True
    assert sol.possiblyEquals("a2", "2b") is True   # e.g. "axb"
    assert sol.possiblyEquals("a2", "b2") is False
    print("All tests passed.")
