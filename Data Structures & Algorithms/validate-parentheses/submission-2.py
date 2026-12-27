class Solution:
    def isValid(self, s: str) -> bool:
        dictP = {')' : '(', '}' : '{', ']' : '[' }
        seen = []
        for ch in s:
            if ch in dictP:
                if not seen:
                    return False
                if dictP[ch] != seen[-1]:
                    return False
                seen.pop()
            else:
                seen.append(ch)
        if not seen:
            return True
        else:
            return False
            