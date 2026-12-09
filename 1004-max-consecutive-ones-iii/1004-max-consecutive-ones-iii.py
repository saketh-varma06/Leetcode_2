class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l,r=0,0
        zero,max_zero=0,float('-inf')
        while r<len(nums):
            if nums[r]==0:
                zero+=1
            if zero>k:
                if nums[l]==0:
                    zero-=1
                l+=1
            if zero<=k:
                max_zero=max(max_zero,r-l+1)
            r+=1
        return max_zero