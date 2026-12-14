# Count Fertile Pyramids in a Land
# Date: 2026-12-14
# Difficulty: Hard
# Topics: Array, Dynamic Programming, Matrix
# LeetCode: https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
#
# Problem statement (trimmed):
# A farmer has a rectangular grid of land with m rows and n columns. Each
# cell is either fertile (1) or barren (0). All cells outside the grid are
# considered barren.
# A pyramidal plot has more than 1 cell, all fertile. With apex (r, c) and
# height h, it comprises cells (i, j) where r <= i <= r + h - 1 and
# c - (i - r) <= j <= c + (i - r).
# An inverse pyramidal plot is defined similarly with the apex as the
# bottommost cell: r - h + 1 <= i <= r and c - (r - i) <= j <= c + (r - i).
# Given a 0-indexed m x n binary matrix grid, return the total number of
# pyramidal and inverse pyramidal plots that can be found in grid.
#
# Examples:
# Example 1:
# Input: grid = [[0,1,1,0],[1,1,1,1]]
# Output: 2
# Example 2:
# Input: grid = [[1,1,1],[1,1,1]]
# Output: 2
# Example 3:
# Input: grid = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
# Output: 13
#
# Constraints:
# m == grid.length
# n == grid[i].length
# 1 <= m, n <= 1000
# 1 <= m * n <= 10^5
# grid[i][j] is either 0 or 1.
#
# Approach:
# For each cell, compute the tallest pyramid with that cell as apex.
# A pyramid of height h with apex (r, c) exists exactly when grid[r][c] is
# fertile and the three cells below (r + 1, c - 1), (r + 1, c) and
# (r + 1, c + 1) are each apexes of pyramids of height at least h - 1,
# because the union of those three smaller pyramids covers every row of
# the larger one. So, scanning bottom up:
#   height(r, c) = 0 if barren, else
#                  1 + min(height(r + 1, c - 1), height(r + 1, c),
#                          height(r + 1, c + 1))
# A cell whose tallest pyramid has height H contributes H - 1 plots
# (heights 2..H; height 1 is excluded since a plot needs more than 1 cell).
# Inverse pyramids use the same recurrence scanning top down, looking at
# the row above. Only one row of heights is kept at a time, padded with
# zeros so out of bounds cells count as barren.
#
# Time complexity: O(m * n)
# Space complexity: O(n)


class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        total = 0

        # Pyramidal plots: scan bottom up, heights of the row below.
        below = [0] * (n + 2)
        for r in range(m - 1, -1, -1):
            cur = [0] * (n + 2)
            row = grid[r]
            for c in range(n):
                if row[c]:
                    h = 1 + min(below[c], below[c + 1], below[c + 2])
                    cur[c + 1] = h
                    if h > 1:
                        total += h - 1
            below = cur

        # Inverse pyramidal plots: scan top down, heights of the row above.
        above = [0] * (n + 2)
        for r in range(m):
            cur = [0] * (n + 2)
            row = grid[r]
            for c in range(n):
                if row[c]:
                    h = 1 + min(above[c], above[c + 1], above[c + 2])
                    cur[c + 1] = h
                    if h > 1:
                        total += h - 1
            above = cur

        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.countPyramids([[0, 1, 1, 0], [1, 1, 1, 1]]) == 2
    assert sol.countPyramids([[1, 1, 1], [1, 1, 1]]) == 2
    assert sol.countPyramids(
        [[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]]
    ) == 13
    assert sol.countPyramids([[1]]) == 0
    assert sol.countPyramids([[0, 0], [0, 0]]) == 0
    print("All sample tests passed.")
