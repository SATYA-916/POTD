class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        d1=set()
        for i in d:
            if d[i]==1:
                d1.add(i)
        for i in arr:
            if i in d1:
                k-=1
            if k==0:
                return i
        return ""
