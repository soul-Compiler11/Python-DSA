class Solution(object):
    def secondHighest(self, s):
        count_s = -1
        count_t = -1
        for char in s:
            if char.isdigit():
                digit = int(char)
                if digit > count_s:
                    count_t = count_s
                    count_s = digit
                elif digit > count_t and digit < count_s:
                    count_t = digit
        if count_t == -1:
            return -1
        else:
            return count_t