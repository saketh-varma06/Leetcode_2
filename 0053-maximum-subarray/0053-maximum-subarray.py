class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum,sumi=0,0
        for i in range(len(nums)):
            sumi+=nums[i]
            if sumi<0:
                sumi=0
            max_sum=max(max_sum,sumi)
        return max_sum