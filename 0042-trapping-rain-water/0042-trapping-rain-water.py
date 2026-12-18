class Solution:
    def trap(self, height: list[int]) -> int:
        maxi1,maxi2=0,0
        maxileft=[]
        maxiright=[]

        for i in range(len(height)):   
            maxi1=max(maxi1,height[i])
            maxileft.append(maxi1)
        for i in range(len(height)-1,-1,-1):
            maxi2=max(maxi2,height[i]) 
            maxiright.append(maxi2)
        maxiright.reverse()
        sumi=0
        for i in range(len(height)):
            sumi+=abs(min(maxileft[i],maxiright[i])-height[i])
        return sumi