class Solution(object):
    def integerBreak(self, n):
        if n <= 3:
            return n - 1
        if n % 3 == 0:
            return pow(3, n//3)
        if n % 3 == 1:
            return 2*2*pow(3, (n - 4)//3)
        if n % 3 == 2:
            return 2*3*pow(3, (n- 5)//3)