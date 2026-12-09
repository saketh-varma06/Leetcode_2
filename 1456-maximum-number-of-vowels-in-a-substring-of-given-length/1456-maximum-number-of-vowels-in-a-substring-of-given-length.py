class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        l=0
        r=0
        cnt=0
        max_cnt=float('-inf')
        while(r<len(s)):
            if s[r] in 'aeiou':
                cnt+=1
            if (r-l+1)>k:
                if s[l] in 'aeiou':
                    cnt-=1
                l+=1
            max_cnt=max(max_cnt,cnt)
            r+=1
        return max_cnt