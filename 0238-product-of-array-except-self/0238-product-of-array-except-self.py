class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        prepro=[1]*n
        if nums.count(0)>1:
            return [0]*n
        elif nums.count(0)==1:
            idx=nums.index(0)
            nums[idx]=1
            for i in range(1,len(nums)):
                nums[i]*=nums[i-1]
            val=nums[n-1]
            prepro=[0]*n
            prepro[idx]=val
            return prepro
        else:
            arr=nums[:]
            for i in range(1,n):
                nums[i]*=nums[i-1]
            for i in range(n):
                prepro[i]=nums[n-1]//arr[i]
            return prepro