class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        if n == 0:
            return True
        cnt = 0
        max_cnt = 0
        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                cnt += 1
            else:
                if i == cnt:
                    max_cnt += cnt // 2
                else:
                    max_cnt += max(0, (cnt - 1) // 2)
                cnt = 0
        if cnt == len(flowerbed):
            max_cnt += (cnt + 1) // 2
        else:
            max_cnt += cnt // 2
        return max_cnt >= n