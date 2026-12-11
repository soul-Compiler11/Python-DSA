class Solution(object):
    def canMakeSubsequence(self, s, t):
        n, m = len(s), len(t)
        a, b = 0, 0
        for c in t:
            if s[b] == c and b < n:  b += 1
            b = max(b, min(a + 1, n))
            if s[a] == c and a < n:  a += 1
            if b == n: return True
        return False