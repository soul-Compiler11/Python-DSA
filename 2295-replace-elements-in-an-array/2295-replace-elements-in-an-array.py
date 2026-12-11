class Solution(object):
    def arrayChange(self, nums, operations):
        mp =dict()
        for x, y in reversed(operations):
            mp[x] = mp.get(y, y)
        return [mp.get(x, x) for x in nums]