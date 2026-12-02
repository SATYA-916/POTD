# Smallest String With Swaps
# LeetCode Problem of the Day: 2026-12-02
# Difficulty: Medium
# Topics: Array, Hash Table, String, Depth-First Search, Breadth-First Search,
#         Union-Find, Sorting
# Link: https://leetcode.com/problems/smallest-string-with-swaps/
#
# Problem:
# You are given a string s, and an array of pairs of indices in the string
# pairs where pairs[i] = [a, b] indicates 2 indices (0-indexed) of the string.
# You can swap the characters at any pair of indices in the given pairs
# any number of times.
# Return the lexicographically smallest string that s can be changed to
# after using the swaps.
#
# Example 1:
#   Input: s = "dcab", pairs = [[0,3],[1,2]]
#   Output: "bacd"
#   Explanation: Swap s[0] and s[3], s = "bcad". Swap s[1] and s[2], s = "bacd".
#
# Example 2:
#   Input: s = "dcab", pairs = [[0,3],[1,2],[0,2]]
#   Output: "abcd"
#
# Example 3:
#   Input: s = "cba", pairs = [[0,1],[1,2]]
#   Output: "abc"
#
# Constraints:
#   1 <= s.length <= 10^5
#   0 <= pairs.length <= 10^5
#   0 <= pairs[i][0], pairs[i][1] < s.length
#   s only contains lower case English letters.
#
# Approach:
# Indices connected (directly or transitively) by pairs form a component,
# and characters can be freely rearranged within a component but never move
# between components. Union-Find groups the indices; within each group,
# sort the characters and place the smallest ones at the smallest indices
# to get the lexicographically smallest result.
#
# Time Complexity: O(n log n) for sorting characters inside components
#                  (Union-Find is near O(alpha(n)) per operation).
# Space Complexity: O(n) for the Union-Find structure and grouped indices.

from collections import defaultdict
from typing import List


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(sorted(indices), chars):
                res[idx] = ch
        return "".join(res)


if __name__ == "__main__":
    sol = Solution()
    assert sol.smallestStringWithSwaps("dcab", [[0, 3], [1, 2]]) == "bacd"
    assert sol.smallestStringWithSwaps("dcab", [[0, 3], [1, 2], [0, 2]]) == "abcd"
    assert sol.smallestStringWithSwaps("cba", [[0, 1], [1, 2]]) == "abc"
    # Edge cases
    assert sol.smallestStringWithSwaps("a", []) == "a"
    assert sol.smallestStringWithSwaps("dcab", []) == "dcab"
    assert sol.smallestStringWithSwaps("ab", [[0, 1]]) == "ab"
    print("All sample tests passed.")
