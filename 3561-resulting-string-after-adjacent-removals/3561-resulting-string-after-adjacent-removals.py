class Solution:
    def resultingString(self, s: str) -> str:
        st=[]
        for i in s:
            if st and (ord(st[-1])+1==ord(i) or ord(st[-1])-1==ord(i) or (st[-1]=='z' and i=='a') or (st[-1]=='a' and i=='z')):
                st.pop()
            else:
                st.append(i)
        return "".join(st)