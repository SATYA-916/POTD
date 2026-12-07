# Minimum Number of Food Buckets to Feed the Hamsters
# Date: 2026-12-07
# Difficulty: Medium
# Topics: String, Dynamic Programming, Greedy
# LeetCode: https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
#
# Problem statement:
# You are given a 0-indexed string `hamsters` where hamsters[i] is either 'H'
# (a hamster at index i) or '.' (empty). Add food buckets at empty indices to
# feed the hamsters. A hamster at index i can be fed if there is at least one
# food bucket at index i - 1 and/or at index i + 1. Return the minimum number
# of food buckets to place at empty indices to feed all the hamsters, or -1
# if it is impossible to feed all of them.
#
# Examples:
#   Input: hamsters = "H..H"
#   Output: 2
#   Explanation: Place two food buckets at indices 1 and 2.
#
#   Input: hamsters = ".H.H."
#   Output: 1
#   Explanation: Place one food bucket at index 2.
#
#   Input: hamsters = ".HHH."
#   Output: -1
#   Explanation: If we place a food bucket at every empty index, the hamster
#   at index 2 will not be able to eat.
#
# Constraints:
#   1 <= hamsters.length <= 10^5
#   hamsters[i] is either 'H' or '.'.
#
# Approach:
# Greedy, left to right. For each unfed hamster at i, prefer placing the
# bucket on its right (i + 1) when that spot is empty: a right bucket can
# also feed the next hamster, so it never hurts to place it there first.
# Otherwise place it on the left (i - 1) if empty. If neither neighbour is
# an empty spot, the hamster can never be fed and the answer is -1. A
# hamster is already fed when a bucket was placed at i - 1 while handling
# an earlier hamster.
#
# Time complexity: O(n), one pass over the string.
# Space complexity: O(n) for the mutable copy of the string.

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        n = len(s)
        buckets = 0
        for i, ch in enumerate(s):
            if ch != "H":
                continue
            # Already fed by a bucket placed to the left.
            if i > 0 and s[i - 1] == "B":
                continue
            # Prefer a bucket on the right: it may also feed the next hamster.
            if i + 1 < n and s[i + 1] == ".":
                s[i + 1] = "B"
                buckets += 1
            elif i > 0 and s[i - 1] == ".":
                s[i - 1] = "B"
                buckets += 1
            else:
                return -1
        return buckets


if __name__ == "__main__":
    sol = Solution()
    # LeetCode examples
    assert sol.minimumBuckets("H..H") == 2
    assert sol.minimumBuckets(".H.H.") == 1
    assert sol.minimumBuckets(".HHH.") == -1
    # Extra checks
    assert sol.minimumBuckets("H") == -1
    assert sol.minimumBuckets(".") == 0
    assert sol.minimumBuckets("H.") == 1
    assert sol.minimumBuckets(".H") == 1
    assert sol.minimumBuckets("HH") == -1
    assert sol.minimumBuckets("H.H") == 1
    assert sol.minimumBuckets("H..H.H") == 2
    assert sol.minimumBuckets("...H...") == 1
    assert sol.minimumBuckets("H.H.H") == 2
    print("All tests passed.")
