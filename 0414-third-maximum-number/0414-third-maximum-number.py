class Solution(object):
    def thirdMax(self, nums):
        s=set(nums)

        if len(s)<3:
            return max(s)
        else:
            for i in range(3):
                m=max(s)
                s.remove(m)
            return m
        