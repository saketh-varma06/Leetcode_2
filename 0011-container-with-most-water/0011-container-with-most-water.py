class Solution:
    def maxArea(self, nums: list[int]) -> int:
        l,r=0,len(nums)-1
        area,max_area=0,0
        while l<=r:
            area=(r-l)*min(nums[l],nums[r])
            max_area=max(max_area,area)
            if nums[l]<nums[r]:
                l+=1
            else:
                r-=1
        return max_area   