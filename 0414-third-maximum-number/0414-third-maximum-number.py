class Solution(object):
    def thirdMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums=set(nums)
        if len(nums)<3:
            return max(nums)
        n=3
        maxi=float('inf')
        while(n>0):
            temp=float('-inf')
            for i in nums:
                if i<maxi:
                    temp=max(temp,i)
            maxi=temp
            n-=1
        return maxi