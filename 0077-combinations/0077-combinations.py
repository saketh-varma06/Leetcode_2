class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        arr=list(range(1,n+1))
        ans=[]
        def solve(arr,index,current):
            if len(current)==k:
                ans.append(current)
                return 
            if index==len(arr):
                return
            solve(arr,index+1,current+[arr[index]])
            solve(arr,index+1,current)
        solve(arr,0,[])
        return ans