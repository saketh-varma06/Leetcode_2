class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        """
        :type arr: List[int]
        :type k: int
        :type threshold: int
        :rtype: int
        """
        cnt=0
        l=0
        r=0
        sumi=0
        while r<len(arr):
            sumi+=arr[r]
            if (r-l+1)>k:
                sumi-=arr[l]
                l+=1
            if r-l+1==k and (sumi/k)>=threshold:
                cnt+=1
            r+=1
        return cnt