class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d,r=[-1]*101,[]
        for i in bulbs:
            d[i]=1-d[i]
        for i in range(101):
            if d[i]!=-1:
                r.append(i)
        return r
