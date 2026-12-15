class Solution:
    def isValid(self, s: str) -> bool:
        bracketMap = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        stack = []
        for c in s:
            if c in bracketMap:
                if not stack or stack.pop() != bracketMap[c]:
                    return False
            else:
                stack.append(c)
        return not stack