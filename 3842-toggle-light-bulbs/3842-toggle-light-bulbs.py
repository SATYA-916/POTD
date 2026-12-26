class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d,r={},[]
        for i in bulbs:
            if i in d :
                d[i]=1-d[i]
            else:
                d[i]=0
        for i in d:
            if d[i]==0:
                r.append(i)
        r.sort()
        return r
