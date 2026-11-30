class Solution:
    def numDecodings(self, s: str) -> int:
        cache = {}

        def dfs(i):
            if i >= len(s):
                return 1
            if s[i] == '0':
                cache[i] = 0
                return cache[i] 
            if i in cache:
                return cache[i]

            res = dfs(i + 1)
            if (i + 2 <= len(s)) and int(s[i:i+2]) <= 26:
                res += dfs(i + 2)
            cache[i] = res
            return res
            
        return dfs(0)
        