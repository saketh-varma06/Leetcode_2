class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans=[]

        def solve(arr,index,curr):
            if len(arr)==index:
                ans.append(curr)
                return
            solve(arr,index+1,curr+[arr[index]])
            solve(arr,index+1,curr)
        solve(nums,0,[])
        return ans