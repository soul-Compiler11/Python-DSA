class Solution(object):
    def kthDistinct(self, arr, k):
        dict = {}
        for s in arr:
            if s in dict:
                dict[s] += 1
            else:
                dict[s] = 1
        c = 0
        for v in arr:
            if dict[v] == 1:
                c += 1
                if c == k:
                    return v
        return ''