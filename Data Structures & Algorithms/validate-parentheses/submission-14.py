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
                if not stack:
                    return False
                opener = stack.pop()
                if opener != closers[c]:
                    return False
        return True if len(stack) == 0 else False