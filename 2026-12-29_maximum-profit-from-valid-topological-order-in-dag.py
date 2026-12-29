# Title: Maximum Profit from Valid Topological Order in DAG
# Date: 2026-12-29
# Difficulty: Hard
# Topics: Array, Dynamic Programming, Bit Manipulation, Graph Theory,
#         Topological Sort, Bitmask
# LeetCode: https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
#
# Problem statement:
# You are given a Directed Acyclic Graph (DAG) with n nodes labeled from
# 0 to n - 1, represented by a 2D array edges, where edges[i] = [ui, vi]
# indicates a directed edge from node ui to vi. Each node has an associated
# score given in an array score, where score[i] represents the score of
# node i.
#
# You must process the nodes in a valid topological order. Each node is
# assigned a position in the processing order, with positions starting at 1.
# The profit is calculated by summing up the product of each node's score
# and its position in the ordering.
#
# Return the maximum possible profit achievable with an optimal topological
# order.
#
# A topological order of a DAG is a linear ordering of its nodes such that
# for every directed edge u -> v, node u comes before v in the ordering.
#
# Example 1:
# Input: n = 2, edges = [[0,1]], score = [2,3]
# Output: 8
# Explanation: Node 1 depends on node 0, so a valid order is [0, 1].
# The total profit is 2 * 1 + 3 * 2 = 8.
#
# Example 2:
# Input: n = 3, edges = [[0,1],[0,2]], score = [1,6,3]
# Output: 25
# Explanation: Nodes 1 and 2 depend on node 0, so the most optimal valid
# order is [0, 2, 1]. The total profit is 1 * 1 + 3 * 2 + 6 * 3 = 25.
#
# Constraints:
# 1 <= n == score.length <= 22
# 1 <= score[i] <= 10^5
# 0 <= edges.length <= n * (n - 1) / 2
# edges[i] == [ui, vi] denotes a directed edge from ui to vi.
# 0 <= ui, vi < n
# ui != vi
# The input graph is guaranteed to be a DAG.
# There are no duplicate edges.
#
# Approach:
# Bitmask DP over subsets. dp[mask] is the maximum profit achievable when
# exactly the nodes in mask have been placed in the first popcount(mask)
# positions. A node v can be placed next only when v is not in mask and
# every prerequisite of v is already in mask; placing v at the next
# position adds score[v] * (popcount(mask) + 1) to the profit.
#
# With n up to 22 there are about 4.2 million masks, so the transitions are
# processed one layer at a time (all masks of a given size together) and
# vectorized with numpy: for each layer and each node v, every mask in the
# layer that may legally take v next is relaxed in one vector operation.
# Unreachable masks keep a very negative sentinel value, so relaxing from
# them can never beat a genuinely reachable state.
#
# Time complexity: O(n * 2^n) vectorized operations.
# Space complexity: O(2^n).

from typing import List

import numpy as np


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        masks = np.arange(size, dtype=np.int64)

        # Popcount of every mask, via a byte lookup table.
        table = np.array([bin(i).count("1") for i in range(256)], dtype=np.int64)
        popcounts = table[
            masks.astype(np.uint32).view(np.uint8).reshape(-1, 4)
        ].sum(axis=1)

        # Group masks into layers by popcount so that every transition goes
        # from layer k to layer k + 1 and reads only finalized values.
        order = np.argsort(popcounts, kind="stable")
        sorted_masks = masks[order]
        counts = np.bincount(popcounts, minlength=n + 1)
        starts = np.concatenate(([0], np.cumsum(counts)))

        unreachable = -(10**15)
        dp = np.full(size, unreachable, dtype=np.int64)
        dp[0] = 0

        for k in range(n):
            layer = sorted_masks[starts[k] : starts[k + 1]]
            position = k + 1
            for v in range(n):
                bit = 1 << v
                need = prereq[v]
                valid = layer[((layer & bit) == 0) & ((layer & need) == need)]
                if valid.size == 0:
                    continue
                targets = valid | bit
                candidate = dp[valid] + score[v] * position
                dp[targets] = np.maximum(dp[targets], candidate)

        return int(dp[size - 1])


if __name__ == "__main__":
    solution = Solution()

    # Example 1
    assert solution.maxProfit(2, [[0, 1]], [2, 3]) == 8

    # Example 2
    assert solution.maxProfit(3, [[0, 1], [0, 2]], [1, 6, 3]) == 25

    # Single node
    assert solution.maxProfit(1, [], [7]) == 7

    # No edges: place scores in ascending order so the largest score gets
    # the largest position. Order [1, 2, 0] gives 1*1 + 2*2 + 3*3 = 14.
    assert solution.maxProfit(3, [], [3, 1, 2]) == 14

    # Full chain forces the order even though scores descend.
    # Profit is 5*1 + 4*2 + 3*3 = 22.
    assert solution.maxProfit(3, [[0, 1], [1, 2]], [5, 4, 3]) == 22

    print("All tests passed.")
