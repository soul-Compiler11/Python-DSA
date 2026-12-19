class Solution(object):
    def isPrefixString(self, s, words):
        pos = 0
        for w in words:
            if s[pos:pos + len(w)] != w:
                return False
            pos += len(w)
            if pos == len(s):
                return True
        return False