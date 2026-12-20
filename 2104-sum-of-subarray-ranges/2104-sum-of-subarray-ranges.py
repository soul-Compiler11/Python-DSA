class Solution(object):
    def subArrayRanges(self, nums):
        ans = cur = 0  
        highs, lows = [], []  
        for x in nums:
            cnt = 1
            while highs and highs[-1][0] <= x:
                v, c = highs.pop()
                cur += (x - v) * c  
                cnt += c
            highs.append((x, cnt))
            cnt = 1
            while lows and lows[-1][0] >= x:
                v, c = lows.pop()
                cur += (v - x) * c  
                cnt += c
            lows.append((x, cnt))
            ans += cur
        return ans