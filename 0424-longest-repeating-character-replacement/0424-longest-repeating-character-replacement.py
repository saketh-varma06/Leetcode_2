class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d={}
        l,r,ans=0,0,0
        while r<len(s):
            max_len=0
            d[s[r]]=d.get(s[r],0)+1
            max_len=max(d.values())
            while (r-l+1)-max_len>k:
                d[s[l]]-=1
                l+=1
                max_len=max(d.values())
            ans=max(ans,r-l+1)
            r+=1
        return ans