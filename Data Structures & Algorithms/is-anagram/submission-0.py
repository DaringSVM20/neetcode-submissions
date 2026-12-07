class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ss, tt = dict(), dict()
# First check lengths
        if len(s) != len(t):
            return False
# Now check and add characters in dicts ss and tt
        for ch in s:
            ss[ch] = ss.get(ch, 0) + 1
        for ch in t:
            tt[ch] = tt.get(ch, 0) + 1
        if ss == tt:
            return True
        return False