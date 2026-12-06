class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(path):
            # base case: path == len(nums)
            if len(path) == len(nums):
                res.append(path[:])
                return
            
            for n in nums:
                if n not in path:
                    path.append(n)
                    backtrack(path)
                    path.pop()
            return res
        return backtrack([])