class Solution(object):
    def buildArray(self, target, n):
        result = []
        current = 1
        for n in target:
            while current < n:
                result.append("Push")
                result.append("Pop")
                current += 1
            result.append("Push")
            current += 1
        return result