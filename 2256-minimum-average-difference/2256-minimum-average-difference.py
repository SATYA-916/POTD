class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        p,n,s,m=[nums[0]],len(nums),[nums[-1]],float('inf')
        for i in range(1,n):
            p.append(p[-1]+nums[i])
        for i in range(n-2,-1,-1):
            s.append(s[-1]+nums[i])
        s=s[::-1]
        s.append(0)
        ans=0
        for i in range(n):
            if n-i-1>0:
                x=abs(p[i]//(i+1)-s[i+1]//(n-i-1))
            else:
                x=abs(p[i]//(i+1))
            if x<m:
                m=x
                ans=i
        return ans