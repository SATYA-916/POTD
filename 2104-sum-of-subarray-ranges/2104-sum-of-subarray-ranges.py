class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans=0
        for i in range(len(nums)):
            mi,ma=nums[i],nums[i]
            for j in range(i+1,len(nums)):
                mi,ma=min(mi,nums[j]),max(ma,nums[j])
                ans+=ma-mi
        return ans
                