from collections import Counter
class Solution(object):
    def findErrorNums(self, nums):
        rep = None
        mis = None
        n = len(nums)
        lookup = Counter(nums)
        for i in range(1, n + 1):
            if i not in lookup:
                mis = i
            if lookup[i] > 1:
                rep = i
        return [rep, mis]
