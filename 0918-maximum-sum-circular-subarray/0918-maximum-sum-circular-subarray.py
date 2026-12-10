class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        sumi,max_sum=0,nums[0]
        total=0
        for i in range(len(nums)):
            sumi+=nums[i]
            total+=nums[i]
            max_sum=max(max_sum,sumi)
            if sumi<0:
                sumi=0
        sumi=0
        min_sum=nums[0]
        for i in range(len(nums)):
            sumi+=nums[i]
            min_sum=min(min_sum,sumi)
            if sumi>0:
                sumi=0
        if max_sum<0:
            return max_sum
        return max(total-min_sum,max_sum)