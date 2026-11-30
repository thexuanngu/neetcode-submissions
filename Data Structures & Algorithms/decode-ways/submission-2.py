class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0] == '0':
            return 0

        next1 = 1  # ways from i + 1 (base case at end of string)
        next2 = 0  # ways from i + 2

        for i in range(len(s) - 1, -1, -1):
            if s[i] == '0':
                curr = 0
            else:
                curr = next1
                if i + 1 < len(s) and int(s[i:i+2]) <= 26:
                    curr += next2

            next2 = next1
            next1 = curr

        return next1