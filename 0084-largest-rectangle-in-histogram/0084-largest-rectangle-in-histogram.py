class Solution(object):
    def largestRectangleArea(self, heights):
        n = len(heights)
        st = []
        max_area = 0
        for i in range(n + 1):
            h = 0 if i == n else heights[i]
            while st and h < heights[st[-1]]:
                height = heights[st.pop()]
                width = i if not st else i - st[-1] -1
                max_area = max(max_area, height * width)
            st.append(i)
        return max_area