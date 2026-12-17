class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        st=[]
        idx=-1
        flag=False
        for i in word:
            idx+=1
            st.append(i)
            if st[-1]==ch:
                st=list(reversed(st))
                flag=True
                break
        if not flag:
            return word
        for i in range(idx+1,len(word)):
            st.append(word[i])
        return "".join(st)