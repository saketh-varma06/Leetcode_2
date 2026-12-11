class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        ans=[]
        for i in range(len(intervals)):
            if(not ans or ans[-1][1]<intervals[i][0]):
                ans.append(intervals[i])
            else:
                ans[-1][1]=max(ans[-1][1],intervals[i][1])
        return ans