
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        pre = [2] * n
        suf = [2] * n

        pre[0] = 1
        suf[n - 1] = 1

        # Longest arithmetic subarray ending at i
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                pre[i] = pre[i - 1] + 1

        # Longest arithmetic subarray starting at i
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                suf[i] = suf[i + 1] + 1

        ans = max(pre)

        for i in range(n):

            # Replace nums[i] and extend left
            if i > 0:
                ans = max(ans, pre[i - 1] + 1)

            # Replace nums[i] and extend right
            if i < n - 1:
                ans = max(ans, suf[i + 1] + 1)

            # Replace nums[i] and connect both sides
            if 0 < i < n - 1:
                total = nums[i - 1] + nums[i + 1]

                if total % 2 == 0:
                    d = (nums[i + 1] - nums[i - 1]) // 2

                    left = 1
                    right = 1

                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                        left = pre[i - 1]

                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        right = suf[i + 1]

                    ans = max(ans, left + 1 + right)

        return ans
