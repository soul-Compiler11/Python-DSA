class Solution(object):
    def dailyTemperatures(self, temperatures):
        stack = []
        ans = [0] * len(temperatures)
        for x in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[x]:
                index = stack.pop()
                ans[index] = x - index
            stack.append(x)
        return ans
