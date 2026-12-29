class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictA = {}
        for c in s:
            if c in dictA:
                dictA[c] += 1
            else:
                dictA[c] = 1
        for c in t:
            if c in dictA:
                dictA[c] -= 1
            else:
                dictA[c] = -1
        
        for v in dictA:
            if dictA[v] != 0:
                return False
        return True

        