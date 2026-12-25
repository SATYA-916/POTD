class Solution:
    def findDiagonalOrder(self, nums: list[list[int]]) -> list[int]:
        d,x={},0
        for i in range(len(nums)):
            for j in range(len(nums[i])):
                if i+j in d:
                    d[i+j].append(nums[i][j])
                else:
                    d[i+j]=[nums[i][j]]
                x=max(x,i+j)
        ans=[]
        for i in range(x+1):
            if i%2==0:
                ans.extend(d[i][::-1])
            else:
                ans.extend(d[i])
        return ans
        