class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if len(num)==k:
            return "0"
        st=[]
        for i in range(len(num)):
            while k>0 and st and st[-1]>num[i]:
                st.pop()
                k-=1
            st.append(num[i])
        while k>0:
            st.pop()
            k-=1
        ans="".join(st).lstrip('0')
        return ans if ans else "0"