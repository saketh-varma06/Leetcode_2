class Solution:
    def trap(self, height: list[int]) -> int:
        st=[]
        ans=0
        for i in range(len(height)):
            while st and height[st[-1]]<=height[i]:
                pge=st.pop()
                if not st:
                    break
                nge=st[-1]
                width=i-nge-1
                h=min(height[nge],height[i])-height[pge]
                ans+=h*width
            st.append(i)
        return ans