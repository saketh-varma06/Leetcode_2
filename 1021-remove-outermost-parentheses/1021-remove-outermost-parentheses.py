class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        st=[]
        l=[]
        for ch in s:
            if ch=="(":
                if len(st)>0:
                    l.append(ch)
                st.append(ch)
            else:
                st.pop()
                if len(st)>0:
                    l.append(ch)
        return "".join(l)