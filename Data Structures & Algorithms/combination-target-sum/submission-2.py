class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(i, path, curSum):
            if curSum == target:
                # return a copy
                return res.append(path[:])

            if curSum >= target or i >= len(nums):
                # no bueno
                return

            if curSum + nums[i] <= target:
                path.append(nums[i])
                backtrack(i, path, curSum + nums[i])
                path.pop()
            backtrack(i + 1, path, curSum)
            return res
        return backtrack(0, [], 0)
