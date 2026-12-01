import heapq
class Solution:
    def nthUglyNumber(self, n: int) -> int:
        h=[]
        a=[1]*(n)
        for i in range(1,n):
            heapq.heappush(h,a[i-1]*2)
            heapq.heappush(h,a[i-1]*3)
            heapq.heappush(h,a[i-1]*5)
            a[i]=heapq.heappop(h)
            while(h[0]==a[i]):
                heapq.heappop(h)
        return a[-1]