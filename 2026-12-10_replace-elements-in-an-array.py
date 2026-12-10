# Replace Elements in an Array
# Date: 2026-12-10
# Difficulty: Medium
# Topics: Array, Hash Table, Simulation
# Link: https://leetcode.com/problems/replace-elements-in-an-array/
#
# Problem statement:
# You are given a 0-indexed array nums that consists of n distinct positive
# integers. Apply m operations to this array, where in the i-th operation you
# replace the number operations[i][0] with operations[i][1].
# It is guaranteed that in the i-th operation operations[i][0] exists in nums
# and operations[i][1] does not exist in nums.
# Return the array obtained after applying all the operations.
#
# Example 1:
# Input: nums = [1,2,4,6], operations = [[1,3],[4,7],[6,1]]
# Output: [3,2,7,1]
#
# Example 2:
# Input: nums = [1,2], operations = [[1,3],[2,1],[3,2]]
# Output: [2,1]
#
# Constraints:
# n == nums.length, m == operations.length
# 1 <= n, m <= 10^5
# All the values of nums are distinct.
# 1 <= nums[i], operations[i][0], operations[i][1] <= 10^6
#
# Approach:
# Keep a hash map from value to its index in nums. For each operation
# [old, new], look up the index of old in O(1), write new there, and move
# the map entry from old to new. A naive scan per operation would be O(n*m).
# Time: O(n + m), Space: O(n).
from typing import List


class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        index = {value: i for i, value in enumerate(nums)}
        for old, new in operations:
            i = index.pop(old)
            nums[i] = new
            index[new] = i
        return nums


if __name__ == "__main__":
    sol = Solution()
    assert sol.arrayChange([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]]) == [3, 2, 7, 1]
    assert sol.arrayChange([1, 2], [[1, 3], [2, 1], [3, 2]]) == [2, 1]
    assert sol.arrayChange([5], [[5, 9]]) == [9]
    assert sol.arrayChange([1, 2, 3], []) == [1, 2, 3]
    print("All samples passed.")
