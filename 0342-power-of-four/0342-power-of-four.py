class Solution(object):
    def isPowerOfFour(self, n):
        if (n < 1):
            return False
        x = math.log10(n)/math.log10(4)
        return x % 1 == 0