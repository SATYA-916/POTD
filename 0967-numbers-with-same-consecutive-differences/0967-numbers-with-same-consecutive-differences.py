class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> list[int]:
        l=[i for i in range(1,10) if i-k>=0 or i+k<=9]
        if n==0:
            return []
        if n==1:
            return l
        for _ in range(n-1):
            a=[]
            for i in l:
                for j in range(10):
                    if abs(i%10-j)==k:
                        a.append(i*10+j)
            l=a
        return l            
