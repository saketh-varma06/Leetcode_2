class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        l=0
        r=0
        sumi=0
        ans=float('-inf')
        while(r<len(nums)):
            sumi+=nums[r]
            if (r-l+1)>k:
                sumi-=nums[l]
                l+=1
            if (r-l+1)==k:
                ans=max(ans,sumi)
            r+=1
        return ans/float(k)