class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        keyboardMap = {'2': "abc",
                        '3': "def",
                        '4': "ghi",
                        '5': "jkl",
                        '6': "mno",
                        '7': "pqrs",
                        '8': "tuv",
                        '9': "wxyz",
                        }

        def backtrack(idx, curPath):
            if idx >= len(digits):
                res.append(curPath[:])
                return

            curNumber = digits[idx]

            for c in keyboardMap[curNumber]:
                temp = curPath + c
                backtrack(idx + 1, temp)
            return
        backtrack(0, "")
        return res if len(digits) != 0 else []

        