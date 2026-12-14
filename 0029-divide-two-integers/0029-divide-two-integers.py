class Solution(object):
    def divide(self, dividend, divisor):
        neg = (dividend < 0) != (divisor < 0)
        a, b = abs(dividend), abs(divisor)
        q = 0
        while a >= b:
            chunk, power = b, 1
            while (chunk << 1) <= a:
                chunk <<= 1
                power <<= 1
            a -= chunk
            q += power
        if neg:
            return -q
        return min(q, 2147483647)