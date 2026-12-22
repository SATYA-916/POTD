class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d,l,su={},[],0
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for i in d:
            l.append([d[i],i])
        l.sort()
        for i in range(len(l)-k):
            su+=l[i][0]
        return su