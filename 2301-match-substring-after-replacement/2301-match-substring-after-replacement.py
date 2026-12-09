class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d={}
        for i in mappings:
            if i[0] in d:
                d[i[0]].add(i[1])
            else:
                d[i[0]]=set(i[1])
        i,j=0,0
        while(i-j+len(sub)<=len(s)):
            if j==len(sub):
                return True
            if s[i]==sub[j] or (sub[j] in d and s[i] in d[sub[j]]):
                j+=1
            else:
                i=i-j
                j=0
            i+=1
        return False
        
           
            