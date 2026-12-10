class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def backtrack(l, r, curString):
            # base case
            # if r > l: return
            if r == n:
                if r <= l:
                    res.append(curString[:])
                return
                    

            # constraint: if l already == n -> cannot consider that path
            if l != n:
                backtrack(l + 1, r, curString + '(')
            if r < n and r < l:
                backtrack(l, r + 1, curString + ')')
            return res 
        return backtrack(1, 0, '(')
        




            