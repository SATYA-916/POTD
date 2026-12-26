class Solution:
    def findWinners(self, matches: list[list[int]]) -> list[list[int]]:
        d,w={},{}
        #count no of loses each
        for i in matches:
            if i[1] in d:
                d[i[1]]+=1
            else:
                d[i[1]]=1
        #count no of person with same loss
        for i in d:
            if d[i] in w:
                w[d[i]].append(i)
            else:
                w[d[i]]=[i]
        x=[]
        s=set()
        #non unique person with no lose
        for i in matches:
            if i[0] not in d:
                s.add(i[0])
        for i in s:
            x.append(i)
        x.sort()
        if 1 in w:
            w[1].sort()
        else:
            w[1]=[]
        l=[]
        l.append(x)
        l.append(w[1])
        return l

