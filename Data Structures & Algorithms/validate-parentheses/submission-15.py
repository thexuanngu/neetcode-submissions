class Solution:
    def isValid(self, s: str) -> bool:
        closers = {")": "(",
                   "}": "{",
                   "]": "["}

        stack = []

        for c in s:
            if c not in closers:
                stack.append(c)
            else:
                if not stack or stack.pop() != closers[c]:
                    return False
        return True if not stack else False