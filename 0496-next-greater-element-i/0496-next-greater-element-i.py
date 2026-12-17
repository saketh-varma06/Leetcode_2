class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st=[]
        d={}
        for i in range(len(nums2)-1,-1,-1):
            while st and st[-1]<=nums2[i]:
                st.pop()
            if st:
                d[nums2[i]]=st[-1]
            else:
                d[nums2[i]]=-1    
            st.append(nums2[i])
        nge=[]
        for i in nums1:    
            nge.append(d[i])
        return nge