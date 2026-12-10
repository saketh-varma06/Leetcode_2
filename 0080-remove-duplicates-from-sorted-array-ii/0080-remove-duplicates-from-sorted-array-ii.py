class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        d={}
        for num in nums:
            d[num]=d.get(num,0)+1
        i=0
        while i<len(nums):
            if d[nums[i]]>2:
                d[nums[i]]-=1
                nums.pop(i)
            else:
                i+=1
        return len(nums)