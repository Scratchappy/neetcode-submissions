class Solution:
    def isValid(self, s: str) -> bool:
        dictA = {')' : '(', '}' : '{', ']' : '['}
        stack = []
        for ch in s:
            if ch in dictA and stack:
                if stack[-1] == dictA[ch]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(ch)
        if stack:
            return False
        else:
            return True


        