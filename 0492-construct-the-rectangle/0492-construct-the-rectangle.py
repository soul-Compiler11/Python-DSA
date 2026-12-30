class Solution(object):
    def constructRectangle(self, area):
        mn = float('inf')
        a = [area, 1]
        for width in range(1, int(area**0.5) + 1):
            length = area // width
            if area % width == 0 and length >= width:
                if length - width < mn:
                    a[0] = length
                    a[1] = width
                    mn = length - width
        return a