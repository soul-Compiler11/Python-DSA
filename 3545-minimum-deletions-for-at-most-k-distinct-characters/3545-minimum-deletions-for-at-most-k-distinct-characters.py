class Solution(object):
    def minDeletion(self, s, k):
        counts = sorted(map(s.count, set(s)))
        extra = max(0, len(counts) - k)
        return sum(counts[:extra])