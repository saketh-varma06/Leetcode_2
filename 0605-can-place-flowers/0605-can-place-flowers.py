class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """
        n1=len(flowerbed)
        cnt=0
        if n==0:
            return True
        for i in range(n1):
            if flowerbed[i]==0:
                if n1==1:
                    cnt+=1
                    return cnt>=n
                if i==0:
                    if flowerbed[i+1]!=1:
                        cnt+=1
                        flowerbed[i]=1
                if i==n1-1:
                    if flowerbed[i-1]!=1:
                        cnt+=1
                        flowerbed[i]=1
                if i>0 and i<n1-1:
                    if flowerbed[i-1]!=1 and flowerbed[i+1]!=1:
                        cnt+=1
                        flowerbed[i]=1
                if cnt>=n:
                    return True
        return False