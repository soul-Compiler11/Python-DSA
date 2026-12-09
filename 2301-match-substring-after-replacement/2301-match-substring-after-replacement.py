class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        from collections import defaultdict
        n, m = len(s), len(sub)
        unique = set()
        for i in range(m - 1, n): unique.add(s[i - m + 1:i + 1])
        mp = defaultdict(set)
        for old, new in mappings: mp[new].add(old)
        for u in unique:
            if sub == u: return True
            valid = True
            for i in range(m):
                if sub[i] == u[i] or (u[i] in mp and sub[i] in mp[u[i]]):
                    continue
                else:
                    valid = False
                    break
            if not valid: continue
            return True
        return False  