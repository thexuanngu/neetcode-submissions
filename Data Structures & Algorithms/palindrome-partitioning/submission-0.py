class Solution:

    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            
            l += 1
            r -= 1
        return True

    def partition(self, s: str) -> List[List[str]]:
        res = []

        def backtrack(idx, path):
            # base case
            if idx == len(s):
                res.append(path[:])
                return

            # case 1: just adding the letters
            for end in range(idx+1, len(s) + 1):
                piece = s[idx:end]
                if self.isPalindrome(piece):
                    print(piece)
                    path.append(piece)
                    backtrack(end, path)
                    path.pop()
            return res

        return backtrack(0, [])