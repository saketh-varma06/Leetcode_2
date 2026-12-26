class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        for i in bulbs:
            d[i]=d.get(i,0)+1
        ans=[]
        for i in d:
            if d[i]%2!=0:
                ans.append(i)
        return sorted(ans)   