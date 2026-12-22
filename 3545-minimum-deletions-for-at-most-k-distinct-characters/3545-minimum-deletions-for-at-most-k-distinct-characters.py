class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        l=[]
        for i in range(len(s)):
            d[s[i]]=d.get(s[i],0)+1
        for i in d:
            l.append(d[i])
        l.sort()
        a=len(d)-k
        if(a<=0):
            return 0       
        ans=0 
        for i in range(a):
            ans+=l[i]
        return ans