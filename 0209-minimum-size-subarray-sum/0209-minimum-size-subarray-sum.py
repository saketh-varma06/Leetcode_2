class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l,r=0,0
        sumi,cnt=0,float('inf')
        while r<len(nums):
            sumi+=nums[r]
            while sumi>=target:
                cnt=min(cnt,(r-l+1))
                sumi-=nums[l]
                l+=1
            r+=1
        return 0 if cnt==float('inf') else cnt