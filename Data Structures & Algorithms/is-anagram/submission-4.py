class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dicts = {}
        for ch in s:
            if ch in dicts:
                dicts[ch] += 1
            else:
                dicts[ch] = 1
        for ch in t:
            if ch in dicts:
                dicts[ch] -= 1
            else:
                dicts[ch] = -1
        for v in dicts.values():
            if v != 0:
                return False
        return True

        
        