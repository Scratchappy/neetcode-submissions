class Solution:
    def isValid(self, s: str) -> bool:
        dictP = {')' : "(", '}' : '{', ']' : '['}
        stack = []

        for c in s:
            if c in dictP:
                if not stack:
                    return False
                else:
                    if dictP[c] == stack[-1]:
                        stack.pop()
                    else:
                        return False

            else:
                stack.append(c)
        if not stack:
            return True
        if stack:
            return False


     