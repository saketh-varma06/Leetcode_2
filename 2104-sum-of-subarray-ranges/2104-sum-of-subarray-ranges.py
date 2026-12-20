class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def nge(nums):
            n=len(nums)
            nge=[0]*n
            st=[]
            for i in range(n-1,-1,-1):
                while st and nums[st[-1]]<nums[i]:
                    st.pop()
                nge[i]=st[-1] if st else n
                st.append(i)
            return nge
        def pge(nums):
            n=len(nums)
            pge=[0]*n
            st=[]
            for i in range(n):
                while st and nums[st[-1]]<=nums[i]:
                    st.pop()
                pge[i]=st[-1] if st else -1
                st.append(i)
            return pge
        def maxs(nums):
            prev=pge(nums)
            nex=nge(nums)
            total=0
            for i in range(len(nums)):
                left=i-prev[i]
                right=nex[i]-i
                total+=(left*right*nums[i])
            return total
        def nse(nums):
            n=len(nums)
            nse=[0]*n
            st=[]
            for i in range(n-1,-1,-1):
                while st and nums[st[-1]]>nums[i]:
                    st.pop()
                nse[i]=st[-1] if st else n
                st.append(i)
            return nse
        def pse(nums):
            n=len(nums)
            pse=[0]*n
            st=[]
            for i in range(n):
                while st and nums[st[-1]]>=nums[i]:
                    st.pop()
                pse[i]=st[-1] if st else -1
                st.append(i)
            return pse
        def mins(nums):
            prev=pse(nums)
            nex=nse(nums)
            total=0
            for i in range(len(nums)):
                left=i-prev[i]
                right=nex[i]-i
                total+=(left*right*nums[i])
            return total
        return maxs(nums)-mins(nums)