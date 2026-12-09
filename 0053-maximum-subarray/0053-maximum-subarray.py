class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum,sumi=nums[0],0
        for i in range(len(nums)):
            sumi+=nums[i]
            max_sum=max(max_sum,sumi)
            if sumi<0:
                sumi=0
        return max_sum