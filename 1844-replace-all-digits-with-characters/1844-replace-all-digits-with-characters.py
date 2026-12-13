class Solution:
    def replaceDigits(self, s: str) -> str:
        l=list(s)
        for i in range(len(l)):
            if ord('0')<=ord(l[i])<=ord('9'):
                l[i]=chr(ord(l[i-1])+int(l[i]))
        return "".join(l)

