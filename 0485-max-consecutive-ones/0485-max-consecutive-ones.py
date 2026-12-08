class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        cnt=0
        max_cnt=0
        for i in range(len(nums)):
            if nums[i]==1:
                cnt+=1
                max_cnt=max(max_cnt,cnt)
            else:
                cnt=0
        return max_cnt